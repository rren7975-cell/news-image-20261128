#!/usr/bin/env python3
"""Validate entry.png and deliver it unchanged.

Checks, all offline and stdlib-only:
  * the file starts with the PNG magic bytes
  * every chunk's CRC is correct
  * IHDR is the first chunk, appears exactly once, and says 1024 x 1024
  * IEND is the last chunk and nothing follows it
  * the joined IDAT stream decompresses, proving the image data is intact
  * the file is at most 1 MiB (1,048,576 bytes)

Then the file is copied byte-for-byte to $MAKEFUN_OUTPUT_DIR/entry.png
(default /output), the copy is re-inspected, its SHA-256 is compared with
the source, and the whole delivery runs twice so the result is
deterministic: identical bytes on every run.
"""

import hashlib
import os
import struct
import sys
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
MAX_BYTES = 1048576
WANT_W, WANT_H = 1024, 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def fail(message):
    print("FAIL:", message, file=sys.stderr)
    raise SystemExit(1)


def inspect(path):
    """Read a PNG, verify its structure, return (size, sha256)."""
    with open(path, "rb") as handle:
        data = handle.read()
    size = len(data)
    if size > MAX_BYTES:
        fail("%s is %d bytes, over the 1 MiB limit" % (path, size))
    if data[:8] != PNG_MAGIC:
        fail("%s does not start with PNG magic bytes" % path)

    pos = 8
    seen_ihdr = 0
    idat_parts = []
    width = height = None
    channels = None
    bit_depth = None
    while True:
        if pos + 8 > len(data):
            fail("chunk header runs past end of %s" % path)
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        ctype = data[pos + 4:pos + 8]
        body_start = pos + 8
        body_end = body_start + length
        if body_end + 4 > len(data):
            fail("chunk %r overruns end of %s" % (ctype, path))
        body = data[body_start:body_end]
        stored_crc = struct.unpack(">I", data[body_end:body_end + 4])[0]
        real_crc = zlib.crc32(ctype + body) & 0xFFFFFFFF
        if stored_crc != real_crc:
            fail("chunk %r has a bad CRC in %s" % (ctype, path))
        if ctype == b"IHDR":
            seen_ihdr += 1
            if pos != 8:
                fail("IHDR is not the first chunk in %s" % path)
            width, height = struct.unpack(">II", body[:8])
            bit_depth = body[8]
            color_type = body[9]
            channels = {0: 1, 2: 3, 3: 1, 4: 2, 6: 4}.get(color_type)
            if channels is None:
                fail("unknown PNG color type %d in %s" % (color_type, path))
        elif ctype == b"IDAT":
            idat_parts.append(body)
        elif ctype == b"IEND":
            if body_end + 4 != len(data):
                fail("bytes trail IEND in %s" % path)
            break
        pos = body_end + 4

    if seen_ihdr != 1:
        fail("IHDR appears %d times in %s, expected exactly once"
             % (seen_ihdr, path))
    if (width, height) != (WANT_W, WANT_H):
        fail("dimensions are %dx%d in %s, expected %dx%d"
             % (width, height, path, WANT_W, WANT_H))
    if not idat_parts:
        fail("no IDAT chunks in %s" % path)
    try:
        raw = zlib.decompress(b"".join(idat_parts))
    except zlib.error as exc:
        fail("IDAT stream does not decompress in %s: %s" % (path, exc))
    expected_raw = WANT_H * (1 + WANT_W * channels * bit_depth // 8)
    if len(raw) != expected_raw:
        fail("decoded image is %d bytes in %s, expected %d"
             % (len(raw), path, expected_raw))
    digest = hashlib.sha256(data).hexdigest()
    print("OK: %s  %dx%d  %d bytes  sha256=%s" % (path, width, height, size, digest))
    return size, digest


def deliver_once(out_dir):
    """Copy entry.png to out_dir/entry.png and verify the copy."""
    size, digest = inspect(SOURCE)
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    with open(SOURCE, "rb") as src, open(dest, "wb") as dst:
        dst.write(src.read())
    copy_size, copy_digest = inspect(dest)
    if (copy_size, copy_digest) != (size, digest):
        fail("delivered copy differs from source")
    print("DELIVERED: %s (%d bytes, sha256 matches)" % (dest, copy_size))
    return copy_size, copy_digest


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    first = deliver_once(out_dir)
    second = deliver_once(out_dir)
    if first != second:
        fail("two delivery runs produced different bytes")
    print("DETERMINISTIC: two runs, identical bytes (%d bytes)" % first[0])
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()

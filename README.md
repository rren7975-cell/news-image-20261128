# news-image-20261128

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/rren7975-cell/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/rren7975-cell/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

## What this is

A single 1024×1024 newspaper front page — **"THE WORLD IN ONE DAY"** — that sums up
Saturday 28 November 2026 in one image. Everything on the page was researched from
same-day reporting and drawn with Pillow; there are no photo assets.

The page carries, all dated 28 November 2026:

- **3 lead stories** — the blast beside a school in Kunar, Afghanistan (7 pupils killed,
  about 97 injured); Taiwan's local elections and nuclear referendum under Chinese
  military pressure; Labor losing Victoria after 12 years in government.
- **A schematic world map with 10 numbered pins** — Kunar, Riyadh, Gaza City, Kyiv,
  Taipei, Melbourne, Madrid, Tirana, Kampala and Lima.
- **THE DAY IN BRIEF — 30 stories** across 10 regions: South Asia, East Asia,
  South-East Asia, the Middle East, Europe, Africa, Oceania, North America,
  South America, and Russia & Central Asia.
- **ALSO ON 28 NOVEMBER — 17 short items** in three columns.
- **THE DAY AS REPORTED — a 6-item UTC timeline** of when the day's news landed.
- **A date-check strip** naming the earlier events that were deliberately left out.

Sources used for the day's news include AP, Reuters, The Hindu, Al Jazeera, NDTV,
OneTurn, UzDaily, the Manila Times and Times Now, all reporting on 28 November 2026.

## Date discipline

Only events that happened, or were first reported, on Saturday 28 November 2026
are on the page. Excluded on purpose:

- Argentina's central-bank money-printing ban — voted on Thursday 26 November.
- Britain's Davis Cup quarter-final win over Germany — Friday 27 November.
- Italy's Davis Cup semi-final win over the Czech Republic — Friday 27 November.
- The US-Iran Gulf ship incident is covered as reported on 28 November (IST).
- Uganda's mRNA Ebola vaccine trial was announced on Friday 27 November and first
  reported on 28 November; it is included as a 28 November report.

## Run it

```sh
python3 render.py   # draws entry.png (1024x1024, under 1 MiB)
python3 main.py     # validates the PNG and delivers it to $MAKEFUN_OUTPUT_DIR
```

`main.py` is stdlib-only and checks the PNG magic bytes, every chunk CRC, IHDR
(1024×1024, first and only), IEND last with no trailing bytes, that the IDAT
stream decompresses, and the 1 MiB size limit. It then copies `entry.png`
unchanged to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`), re-inspects
the copy, verifies the SHA-256 matches, and runs the whole delivery twice to
prove it is deterministic.

## License

MIT — see [LICENSE](LICENSE).

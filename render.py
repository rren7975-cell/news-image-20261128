#!/usr/bin/env python3
"""Draw the 28 November 2026 world-news front page, 1024 x 1024.

Everything on the page is drawn with Pillow primitives from story tables
defined below. No image assets, no network, no copied layout code.
"""

import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

PAPER = (247, 242, 230)
INK = (26, 26, 26)
RED = (163, 22, 33)
NAVY = (30, 58, 95)
BLUE = (58, 96, 140)
GOLD = (176, 124, 30)
GREY = (110, 104, 92)
LIGHT_BLUE = (205, 226, 238)
LAND = (232, 214, 178)
GREEN = (46, 110, 64)
ORANGE = (214, 106, 24)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    path = os.path.join(FONT_DIR, name)
    return ImageFont.truetype(path, size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


def wrap(draw, text, fnt, width):
    """Split text into lines that fit inside width pixels."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, lines, fnt, fill=INK, leading=None):
    """Draw stacked lines; return the y just below the last line."""
    step = leading if leading is not None else int(fnt.size * 1.25)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += step
    return y


def rule(draw, x0, y, x1, weight=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=weight)


# ---------------------------------------------------------------- stories

LEADS = [
    {
        "kicker": "KUNAR  ·  AFGHANISTAN",
        "head": "Blast beside Afghan school kills seven pupils",
        "deck": "Depot explosion injures about 97; officials blame negligence at an explosives store.",
        "scene": "school",
        "accent": ORANGE,
    },
    {
        "kicker": "TAIWAN  ·  EAST ASIA",
        "head": "Taiwan votes as jets circle the island",
        "deck": "Local polls in 22 cities; voters back ending the nuclear-free policy as China sends 33 warplanes.",
        "scene": "ballot",
        "accent": NAVY,
    },
    {
        "kicker": "VICTORIA  ·  AUSTRALIA",
        "head": "Labor loses Victoria after 12 years",
        "deck": "Liberal Jess Wilson to be the first woman elected premier of the state.",
        "scene": "parliament",
        "accent": GREEN,
    },
]

BRIEFS = [
    ("KYIV", "Russia claims 1,246 drones downed; Kyiv offers a truce."),
    ("RIYADH", "Saudi defences down a Houthi missile aimed at Riyadh."),
    ("GAZA CITY", "Israeli strike kills two MSF staff; Gaza toll now 17."),
    ("GULF OF OMAN", "US disables a ship it says breached the Iran blockade."),
    ("BERLIN", "Bundestag passes a record 556bn euro 2027 budget, 317-260."),
    ("MOMBASA", "Cult leader Mackenzie guilty over 123 follower deaths."),
    ("VRAEM, PERU", "Air force helicopter crash kills eight on a rescue run."),
    ("KAMPALA", "Uganda starts Africa's first mRNA Ebola vaccine trial."),
    ("KAMCHATKA", "Magnitude 6.7 quake strikes near Yelizovo; no damage."),
    ("TIRANA", "Albania protests turn violent; crowds demand PM quits."),
    ("MADRID", "Spain votes Sunday in a snap poll; the right leads."),
    ("MYANMAR", "Airstrike on a wedding kills about 20, witnesses say."),
    ("BUENOS AIRES", "Tribunal rejects Argentina's Falklands oil bid, 18-3."),
    ("KYIV", "Zelenskyy: Libya strike was not cleared with allies."),
    ("NEW DELHI", "Rahul Gandhi attacks the 850-seat Lok Sabha plan."),
    ("TAMIL NADU", "Karthigai Deepam lamp lit; crowds gather to watch."),
    ("WASHINGTON", "Hackers 'breach' the US Air Force cloud platform."),
    ("CUPERTINO", "OpenAI sues Apple over alleged trade-secret theft."),
    ("TAIPEI", "Voters back a nuclear revival in the energy vote."),
    ("BOLOGNA", "Spain beat Britain 2-0 in the Davis Cup semi-final."),
    ("GENEVA", "Gukesh and Sindarov draw chess Game 4; match tied 2-2."),
    ("CRICKET", "India crumble to 116 for 6 in the second Test v NZ."),
    ("MARKETS", "S&P 500 up 1.6% to 7,297; gold jumps 3.8% to $3,669."),
    ("CANARY IS.", "Migrant boat tragedy leaves at least eight dead."),
    ("LIMA", "El Nino rains flood cities in Peru and Ecuador."),
    ("THE HAGUE", "Duterte trial opens Nov 30; first witness to testify."),
    ("MANILA", "Philippines posts a record $6.9bn October deficit."),
    ("NEW YORK", "Macy's parade held on Saturday after postponement."),
    ("JERUSALEM", "Netanyahu weighs a rotating PM deal with Eisenkot."),
    ("GURUGRAM", "27 Bangladeshi nationals deported after arrests."),
]

ALSO = [
    "Saudi film '7 Dogs' opens in China",
    "Australia raises student visa fee to A$4,000",
    "Italy plans school rules: no burqas, 30% cap",
    "Louisville: seven shot at a birthday party",
    "US storms leave 600,000 without power",
    "FSSAI finds bacteria in a Bisleri sample",
    "Tata Sons files caveats in Bombay HC",
    "Hockey India elections cleared for Dec 5",
    "Denmark and India agree a green pact",
    "Pag-IBIG helps 18,000 families buy homes",
    "Creamline, Farm Fresh open PVL finals",
    "Dallas Mavericks rally past Suns 113-109",
    "Jensi Kanabar, 14, breaks a Sania record",
    "Gavi buys 1.5m doses of Ebola vaccine",
    "Texas midterms spur a relocation rethink",
    "US pushes Venezuela, Iraq over OPEC exit",
    "Geneva chess: four games, four draws",
]

TIMELINE = [
    ("07:22", "Uganda Ebola trial first reported"),
    ("11:00", "Davis Cup semi begins in Bologna"),
    ("11:30", "Deepam lamp lit in Tamil Nadu"),
    ("14:34", "Kamchatka quake reported"),
    ("~15:00", "Kunar blast toll confirmed"),
    ("~18:00", "Victoria result called"),
]

# pins are (number, name, x, y) relative to the map box at (18, 288)
PINS = [
    ("1", "KUNAR", 470, 40),
    ("2", "RIYADH", 440, 52),
    ("3", "GAZA CITY", 412, 46),
    ("4", "KYIV", 380, 28),
    ("5", "TAIPEI", 560, 55),
    ("6", "MELBOURNE", 575, 88),
    ("7", "MADRID", 330, 35),
    ("8", "TIRANA", 368, 42),
    ("9", "KAMPALA", 390, 76),
    ("10", "LIMA", 165, 72),
]

REGIONS = [
    "South Asia", "East Asia", "South-East Asia", "Middle East", "Europe",
    "Africa", "Oceania", "North America", "South America", "Russia & C. Asia",
]

# ---------------------------------------------------------------- scenes


def draw_school_scene(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(38, 52, 84))
    d.rectangle([x + 18, y + h - 34, x + 88, y + h - 6], fill=(232, 214, 178))
    d.polygon([(x + 12, y + h - 34), (x + 53, y + h - 52), (x + 94, y + h - 34)],
              fill=(163, 22, 33))
    d.rectangle([x + 46, y + h - 20, x + 60, y + h - 6], fill=(38, 52, 84))
    for wx in (26, 66):
        d.rectangle([x + wx, y + h - 30, x + wx + 12, y + h - 20],
                    fill=(247, 220, 120))
    cx, cy = x + w - 52, y + 26
    for ang in range(0, 360, 30):
        import math
        r1, r2 = 26, 10
        a = math.radians(ang)
        b = math.radians(ang + 15)
        d.polygon([(cx, cy),
                   (cx + r1 * math.cos(a), cy + r1 * math.sin(a)),
                   (cx + r2 * math.cos(b), cy + r2 * math.sin(b))],
                  fill=(247, 180, 40))
    d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=(214, 106, 24))
    for sx in (x + 130, x + 210):
        d.ellipse([sx, y + 10, sx + 3, y + 13], fill=(247, 242, 230))


def draw_ballot_scene(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 58, 95))
    d.rectangle([x + 30, y + h - 40, x + 110, y + h - 8], fill=(232, 214, 178))
    d.rectangle([x + 52, y + h - 52, x + 88, y + h - 40], fill=(247, 242, 230))
    d.line([(x + 70, y + 8), (x + 70, y + h - 52)], fill=(247, 242, 230), width=2)
    d.polygon([(x + 60, y + h - 62), (x + 80, y + h - 62), (x + 70, y + h - 52)],
              fill=(247, 242, 230))
    d.polygon([(x + 200, y + 22), (x + 258, y + 22), (x + 246, y + 30),
               (x + 212, y + 30)], fill=(247, 242, 230))
    d.polygon([(x + 212, y + 30), (x + 246, y + 30), (x + 236, y + 38),
               (x + 220, y + 38)], fill=(200, 210, 220))
    d.polygon([(x + 228, y + 14), (x + 258, y + 22), (x + 252, y + 26),
               (x + 226, y + 20)], fill=(247, 242, 230))
    for sx in (x + 150, x + 280):
        d.ellipse([sx, y + 44, sx + 3, y + 47], fill=(247, 220, 120))


def draw_parliament_scene(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(46, 110, 64))
    d.ellipse([x + w - 58, y + 8, x + w - 18, y + 48], fill=(247, 220, 120))
    d.rectangle([x + 30, y + h - 42, x + w - 30, y + h - 8], fill=(232, 214, 178))
    d.polygon([(x + 24, y + h - 42), (x + w // 2, y + h - 62),
               (x + w - 24, y + h - 42)], fill=(163, 22, 33))
    for cx in range(x + 48, x + w - 40, 34):
        d.rectangle([cx, y + h - 36, cx + 12, y + h - 8], fill=(46, 110, 64))
    d.rectangle([x + 14, y + h - 6, x + w - 14, y + h - 2], fill=(232, 214, 178))


SCENES = {"school": draw_school_scene, "ballot": draw_ballot_scene,
          "parliament": draw_parliament_scene}

# ---------------------------------------------------------------- page


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead
    d.text((18, 8), "THE WORLD IN ONE DAY", font=SERIF_B(52), fill=INK)
    d.text((18, 64), "SATURDAY 28 NOVEMBER 2026  ·  50 STORIES  ·  10 REGIONS",
           font=SANS_B(15), fill=RED)
    tag = "ONE DAY — ONE PAGE"
    d.text((W - 18 - d.textlength(tag, font=SANS_B(13)), 66), tag,
           font=SANS_B(13), fill=GREY)
    rule(d, 18, 86, W - 18, 3)

    # ---- three lead stories
    col_w, gap = 322, 10
    x0 = 18
    top = 96
    for i, lead in enumerate(LEADS):
        x = x0 + i * (col_w + gap)
        SCENES[lead["scene"]](d, x, top, col_w, 62)
        y = top + 70
        d.text((x, y), lead["kicker"], font=SANS_B(12), fill=RED)
        y += 17
        y = text_block(d, x, y, wrap(d, lead["head"], SERIF_B(19), col_w),
                       SERIF_B(19), leading=22)
        y = text_block(d, x, y + 2, wrap(d, lead["deck"], SANS(12.5), col_w),
                       SANS(12.5), fill=(60, 58, 52), leading=15)
        d.rectangle([x, top, x + col_w, y + 4], outline=(190, 182, 166))
    rule(d, 18, 266, W - 18, 2)

    # ---- map section
    d.text((18, 272), "WHERE IT HAPPENED — 10 PLACES", font=SANS_B(14), fill=INK)
    mx, my, mw, mh = 18, 292, 640, 104
    d.rectangle([mx, my, mx + mw, my + mh], fill=LIGHT_BLUE)
    # simplified continents
    d.polygon([(mx + 30, my + 28), (mx + 150, my + 12), (mx + 210, my + 22),
               (mx + 195, my + 48), (mx + 120, my + 58), (mx + 55, my + 52)],
              fill=LAND)  # North America
    d.polygon([(mx + 150, my + 62), (mx + 185, my + 58), (mx + 195, my + 86),
               (mx + 168, my + 100), (mx + 152, my + 80)], fill=LAND)  # S. America
    d.polygon([(mx + 300, my + 18), (mx + 380, my + 10), (mx + 420, my + 26),
               (mx + 400, my + 52), (mx + 330, my + 56), (mx + 300, my + 40)],
              fill=LAND)  # Europe / W. Asia
    d.polygon([(mx + 330, my + 58), (mx + 400, my + 54), (mx + 420, my + 86),
               (mx + 380, my + 104), (mx + 340, my + 88)], fill=LAND)  # Africa
    d.polygon([(mx + 430, my + 16), (mx + 560, my + 8), (mx + 600, my + 30),
               (mx + 580, my + 62), (mx + 500, my + 66), (mx + 440, my + 44)],
              fill=LAND)  # Asia
    d.polygon([(mx + 540, my + 78), (mx + 600, my + 74), (mx + 610, my + 92),
               (mx + 560, my + 100), (mx + 538, my + 90)], fill=LAND)  # Australia
    for num, name, px, py in PINS:
        cx, cy = mx + px, my + py
        d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=RED,
                  outline=(255, 255, 255), width=2)
        nw = d.textlength(num, font=SANS_B(10))
        d.text((cx - nw / 2, cy - 7), num, font=SANS_B(10),
               fill=(255, 255, 255))
    d.text((mx + 4, my + mh - 14), "Schematic map — pins mark the places in today's leads and briefs.",
           font=SANS(10), fill=GREY)
    # place list, two columns at the right
    lx = 680
    for i, (num, name, _, _) in enumerate(PINS):
        col = i // 5
        row = i % 5
        px = lx + col * 165
        py = 294 + row * 21
        d.ellipse([px, py, px + 16, py + 16], fill=RED)
        d.text((px + 5, py + 2), num, font=SANS_B(10), fill=(255, 255, 255))
        d.text((px + 21, py + 1), name, font=SANS_B(12), fill=INK)
    rule(d, 18, 404, W - 18, 2)

    # ---- the day in brief
    d.text((18, 412), "THE DAY IN BRIEF — 30 STORIES", font=SANS_B(14), fill=INK)
    tag2 = "ALL EVENTS OF 28 NOVEMBER 2026"
    d.text((W - 18 - d.textlength(tag2, font=SANS_B(11)), 414), tag2,
           font=SANS_B(11), fill=GREY)
    brief_top = 434
    col_w2 = 488
    for half in range(2):
        x = 18 + half * (col_w2 + 12)
        y = brief_top
        for place, text in BRIEFS[half * 15:(half + 1) * 15]:
            d.ellipse([x, y + 2, x + 7, y + 9], fill=RED)
            label = place + " — "
            lw = d.textlength(label, font=SANS_B(12))
            d.text((x + 12, y), label, font=SANS_B(12), fill=RED)
            lines = wrap(d, text, SANS(12), col_w2 - 12 - lw)
            yy = y
            for j, line in enumerate(lines[:2]):
                d.text((x + 12 + (lw if j == 0 else 0), yy), line,
                       font=SANS(12), fill=INK)
                yy += 14
            y = yy + 8
        if half == 0:
            first_col_end = y
    rule(d, 18, 770, W - 18, 2)

    # ---- also on 28 November
    d.text((18, 778), "ALSO ON 28 NOVEMBER", font=SANS_B(14), fill=INK)
    also_top = 800
    acol_w = 322
    for ci in range(3):
        x = 18 + ci * (acol_w + 10)
        y = also_top
        chunk = ALSO[ci * 6:(ci + 1) * 6] if ci < 2 else ALSO[12:]
        for item in chunk:
            lines = wrap(d, item, SANS(11.5), acol_w - 12)
            d.text((x, y), "·", font=SANS_B(12), fill=RED)
            yy = y
            for line in lines[:2]:
                d.text((x + 12, yy), line, font=SANS(11.5), fill=INK)
                yy += 14
            y = yy + 2
    rule(d, 18, 898, W - 18, 2)

    # ---- timeline
    d.text((18, 906), "THE DAY AS REPORTED — UTC", font=SANS_B(14), fill=INK)
    tw = (W - 36) // 6
    for i, (when, what) in enumerate(TIMELINE):
        x = 18 + i * tw
        d.text((x, 930), when, font=SANS_B(14), fill=RED)
        text_block(d, x, 950, wrap(d, what, SANS(11), tw - 12), SANS(11),
                   fill=(60, 58, 52), leading=13)
        if i:
            d.line([(x - 6, 930), (x - 6, 988)], fill=(200, 192, 176), width=1)
    rule(d, 18, 992, W - 18, 2)

    # ---- date-check footer
    d.rectangle([0, 998, W, H], fill=INK)
    note = ("DATE CHECK — 28 NOV ONLY: excluded Argentina bank ban (26 Nov), "
            "Britain Davis Cup QF win + Italy semi win (27 Nov). "
            "Uganda trial announced 27 Nov, reported 28 Nov.")
    d.text((18, 1004), note, font=SANS(11), fill=(247, 242, 230))

    img.save(OUT, optimize=True)
    print("saved", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    build()

#!/usr/bin/env python3
"""Redraw everything the website takes from the card definitions in cards.py.

    python3 tools/build.py          card pictures, hero picture, icons and the web font
    python3 tools/build.py --pdf    the same, plus the A4 print sheets (needs Chrome or Chromium)

Needs: pip install fonttools uharfbuzz brotli
"""
import base64
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
ASSETS = os.path.join(ROOT, "assets")
sys.path.insert(0, HERE)

import cards
import svgcards as sc
from cards import INK, DRINKS, SPECIALS, star4

CORAL, GREEN = "#FF8FA3", "#8FE0B5"
PDF = os.path.join(ROOT, "print", "sugar-tower-cards-a4.pdf")

def slug(name):
    return name.lower().replace(" ", "-")

def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)

def deco(x, y, r, fill):
    return star4(x, y, r, fill=fill, stroke=INK, stroke_width=3, stroke_linejoin="round")

# ---------- card pictures ----------
def build_cards():
    for i, d in enumerate(DRINKS):
        n = d["n"]
        write(f"{ASSETS}/cards/front/{slug(d['name'])}.svg",
              sc.picture(sc.front_g(i, d), f"{d['name']} card, drink side"))
        write(f"{ASSETS}/cards/back/{slug(d['name'])}.svg",
              sc.picture(sc.back_g(d), f"{d['name']} card, sugar side: {n} sugar cube{'' if n == 1 else 's'}"))
    for i, d in enumerate(SPECIALS):
        write(f"{ASSETS}/cards/special/{slug(d['name'])}.svg", sc.picture(sc.special_g(i, d), f"{d['name']} card"))
    return 2 * len(DRINKS) + len(SPECIALS)

# ---------- the three cards at the top of the page ----------
def build_hero():
    by = {d["name"]: (i, d) for i, d in enumerate(DRINKS)}
    inner = (deco(176, 40, 20, "#FFFFFF") + deco(652, 36, 15, CORAL) + deco(788, 512, 17, "#FFFFFF") + deco(22, 510, 13, GREEN)
             + sc.placed(sc.front_g(*by["Orange Juice"]), 26, 96, 0.9, -8)
             + sc.placed(sc.front_g(*by["Zero Lemon Soda"]), 516, 96, 0.9, 8)
             + sc.placed(sc.back_g(by["Cola"][1]), 256, 30))
    write(f"{ASSETS}/hero-cards.svg",
          sc.picture(inner, "Three Sugar Tower cards. The Cola card is turned over and shows 10 sugar cubes.", 812, 540))

# ---------- small pictures ----------
def sheet_g(x, y, rot, fills):
    cells = ''.join(f'<rect x="{18 + c*52}" y="{20 + r*70}" width="44" height="62" rx="7" fill="{fills[(r*3+c) % len(fills)]}" stroke="{INK}" stroke-width="3"></rect>'
                    for r in range(3) for c in range(3))
    return (f'<g transform="translate({x} {y}) rotate({rot} 95 124)"><rect x="4" y="10" width="190" height="244" rx="10" fill="{INK}" opacity="0.16"></rect>'
            f'<rect x="0" y="0" width="190" height="244" rx="10" fill="#FFFFFF" stroke="{INK}" stroke-width="4"></rect>{cells}</g>')

def build_small():
    fills = [d["panel"] for d in DRINKS[:9]]
    inner = sheet_g(140, 34, 8, ["#FFFFFF"]) + sheet_g(34, 22, -6, fills) + deco(322, 30, 15, "#FFFFFF") + deco(22, 284, 12, CORAL)
    write(f"{ASSETS}/print-sheets.svg", sc.picture(inner, "Two printed sheets with nine cards on each", 360, 310))
    for mood in ("happy", "smile"):
        cube = f'<g stroke-linejoin="round" stroke-linecap="round">{cards.cube(4, 4, mood)}</g>'
        write(f"{ASSETS}/cube-{mood}.svg", sc.picture(cube, "Sugar cube", 54, 54))
    shutil.copyfile(f"{ASSETS}/cube-happy.svg", f"{ASSETS}/favicon.svg")

# ---------- web font: Baloo 2, Latin letters only ----------
UNICODES = list(range(0x20, 0x7F)) + list(range(0xA0, 0x100)) + [0x2013, 0x2014, 0x2018, 0x2019, 0x201C, 0x201D, 0x2022, 0x2026]

def build_font():
    from fontTools import subset
    from fontTools.ttLib import TTFont
    font = TTFont(sc.FONT_FILE, recalcTimestamp=False)
    options = subset.Options()
    options.name_IDs = [0, 1, 2, 3, 4, 5, 6, 13, 14]      # keep the copyright and licence names
    subsetter = subset.Subsetter(options)
    subsetter.populate(unicodes=UNICODES)
    subsetter.subset(font)
    font.flavor = "woff2"
    os.makedirs(f"{ASSETS}/fonts", exist_ok=True)
    font.save(f"{ASSETS}/fonts/baloo2-latin.woff2")

# ---------- print sheets ----------
CHROMES = ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "chrome",
           "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
           "/Applications/Chromium.app/Contents/MacOS/Chromium")

def find_chrome():
    if os.environ.get("CHROME"):
        return os.environ["CHROME"]
    for name in CHROMES:
        found = shutil.which(name) or (name if os.path.isfile(name) else None)
        if found:
            return found
    sys.exit("--pdf needs Chrome or Chromium. If it is installed, set CHROME=/path/to/chrome and run again.")

def build_pdf():
    import sheets
    chrome = find_chrome()
    with open(sc.FONT_FILE, "rb") as f:
        font = base64.b64encode(f.read()).decode("ascii")
    pages = "\n".join(f'<div class="page">\n{p}\n</div>' for p in sheets.pages())
    doc = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Sugar Tower cards: print sheets (A4)</title>
<style>
@font-face {{ font-family: 'Baloo 2'; font-weight: 400 800; src: url(data:font/ttf;base64,{font}) format('truetype'); }}
@page {{ size: A4; margin: 0; }}
html, body {{ margin: 0; }}
* {{ -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
/* contain: size keeps a page in one piece. Without it Chrome cuts the bottom row of cards where the unscaled card boxes cross the page edge. */
.page {{ width: 210mm; height: 297mm; overflow: hidden; contain: size; break-after: page; }}
.page:last-child {{ break-after: auto; }}
</style>
</head>
<body>
{pages}
</body>
</html>
'''
    os.makedirs(os.path.dirname(PDF), exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "sheets.html")
        write(src, doc)
        cmd = [chrome, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--virtual-time-budget=10000",
               f"--print-to-pdf={PDF}", pathlib.Path(src).as_uri()]
        if hasattr(os, "geteuid") and os.geteuid() == 0:
            cmd.insert(1, "--no-sandbox")       # Chrome will not start as root without it
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

if __name__ == "__main__":
    n = build_cards()
    build_hero()
    build_small()
    build_font()
    print(f"{n} card pictures, hero-cards.svg, print-sheets.svg, cube icons and the web font are in assets/")
    if "--pdf" in sys.argv[1:]:
        build_pdf()
        print("print sheets:", os.path.relpath(PDF, ROOT))

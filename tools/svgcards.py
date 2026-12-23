"""The Sugar Tower cards as stand-alone SVG pictures for the website.

Each picture is 300 x 428: the 300 x 420 card plus its flat shadow. They follow the
HTML cards in cards.py: same art, colours, type and positions.

A picture loaded with <img> cannot use the page's web font, so outline() turns
every <text> into paths drawn with the real Baloo 2 glyphs.
"""
import html
import os
import re

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

import cards
from cards import INK, FONT, el, star4

FONT_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts", "Baloo2[wght].ttf")

# ---------- text: measuring and outlining ----------
_face = hb.Face(hb.Blob.from_file_path(FONT_FILE))
UPM = _face.upem
_fonts = {}

def _font(weight):
    if weight not in _fonts:
        f = hb.Font(_face)
        f.set_variations({"wght": weight})
        _fonts[weight] = f
    return _fonts[weight]

def _shape(s, weight):
    buf = hb.Buffer()
    buf.add_str(str(s))
    buf.guess_segment_properties()
    hb.shape(_font(weight), buf)
    return buf.glyph_infos, buf.glyph_positions

def textw(s, size, weight=800):
    """Width of a line of text in px."""
    return sum(p.x_advance for p in _shape(s, weight)[1]) * size / UPM

def _num(v):
    return f"{v:.2f}".rstrip("0").rstrip(".")

def _attr(attrs, name, default=None):
    m = re.search(rf'(?:^| ){name}="([^"]*)"', attrs)
    return m.group(1) if m else default

def _outline_text(m):
    attrs, s = m.group(1), html.unescape(m.group(2))
    x, y = float(_attr(attrs, "x")), float(_attr(attrs, "y"))
    size, weight = float(_attr(attrs, "font-size")), int(_attr(attrs, "font-weight", 400))
    spacing = float(_attr(attrs, "letter-spacing", 0))
    infos, positions = _shape(s, weight)
    k = size / UPM
    width = sum(p.x_advance * k + spacing for p in positions)
    pen_x = x - {"middle": width / 2, "end": width}.get(_attr(attrs, "text-anchor", "start"), 0)
    d = []
    for info, p in zip(infos, positions):
        pen = SVGPathPen(None, ntos=_num)
        # font units to px, y pointing down, moved to where this glyph starts
        moved = TransformPen(pen, (k, 0, 0, -k, pen_x + p.x_offset * k, y - p.y_offset * k))
        _font(weight).draw_glyph_with_pen(info.codepoint, moved)
        d.append(pen.getCommands())
        pen_x += p.x_advance * k + spacing
    return f'<path d="{"".join(d)}" fill="{_attr(attrs, "fill", "#000000")}" stroke="none"></path>'

def outline(svg):
    """Replace every <text> element with a <path> of its glyph outlines."""
    return re.sub(r"<text ([^>]*)>([^<]*)</text>", _outline_text, svg)

# ---------- the cards ----------
ARTG = f'fill="none" stroke="{INK}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"'

def T(x, y, s, size, weight=800, anchor="middle", fill=INK, extra=""):
    return (f'<text x="{x:g}" y="{y:g}" text-anchor="{anchor}" font-family="{FONT}" font-weight="{weight}" '
            f'font-size="{size}" fill="{fill}" stroke="none"{extra}>{s}</text>')

def art_g(inner, x, y, s):
    return f'<g transform="translate({x:g} {y:g}) scale({s})" {ARTG}>{inner}</g>'

def base(shadow=True):
    s = f'<rect x="2" y="10" width="296" height="416" rx="28" fill="{INK}" opacity="0.16"></rect>' if shadow else ''
    return s + f'<rect x="2" y="2" width="296" height="416" rx="28" fill="#FFFFFF" stroke="{INK}" stroke-width="4"></rect>'

def sparks(i):
    s = ''.join(star4(x, y, r) for x, y, r in cards.SPARK[i % 3])
    s += ''.join(el("circle", cx=x, cy=y, r=3, fill="#FFFFFF", stroke="none")
                 for x, y in (((60, 78), (224, 196)), ((230, 90), (52, 236)), ((48, 120), (232, 250)))[i % 3])
    return f'<g transform="translate(12 12)" opacity="0.9">{s}</g>'

def wrap(text, size, weight, maxw):
    """One line if it fits, otherwise the most even two lines."""
    if textw(text, size, weight) <= maxw:
        return [text]
    words = text.split()
    best = None
    for k in range(1, len(words)):
        a, b = ' '.join(words[:k]), ' '.join(words[k:])
        score = max(textw(a, size, weight), textw(b, size, weight))
        if best is None or score < best[0]:
            best = (score, [a, b])
    return best[1]

def front_g(i, d, shadow=True):
    """Drink side: the character, a question cube and the name."""
    lines = wrap(d["name"], 27, 800, 208)
    two = len(lines) == 2
    ph = 72 if two else 44
    pw = min(252, max(textw(l, 27) for l in lines) + 44)
    px, py = (300 - pw) / 2, 394 - ph
    s = base(shadow) + f'<rect x="12" y="12" width="276" height="396" rx="19" fill="{d["panel"]}"></rect>' + sparks(i)
    s += (f'<rect x="29" y="29" width="38" height="38" rx="10" fill="#FFFFFF" stroke="{INK}" stroke-width="4"></rect>' + T(48, 58, "?", 27))
    if d["n"] == 0:
        s += (f'<rect x="201.5" y="32.5" width="73" height="31" rx="15.5" fill="#FFFFFF" stroke="{INK}" stroke-width="3"></rect>'
              + T(238.5, 54.5, "ZERO", 17, extra=' letter-spacing="1"'))
    s += art_g(d["art"](), 34, 58 if two else 72, 1.16)
    s += f'<rect x="{px+2:g}" y="{py+2:g}" width="{pw-4:g}" height="{ph-4}" rx="20" fill="#FFFFFF" stroke="{INK}" stroke-width="4"></rect>'
    if two:
        s += T(150, py + 31, lines[0], 27) + T(150, py + 61, lines[1], 27)
    else:
        s += T(150, py + 32, lines[0], 27)
    return s

def _nest(svg, x, y):
    svg = re.sub(r'^<svg role="img" aria-label="[^"]*"', f'<svg x="{x:g}" y="{y:g}"', svg)
    return re.sub(r' style="[^"]*"', '', svg, count=1)

def back_g(d, shadow=True):
    """Sugar side: the tower of cubes and the number in both top corners."""
    n = d["n"]
    s = base(shadow)
    s += f'<rect x="13.5" y="13.5" width="273" height="393" rx="17.5" fill="#FFFFFF" stroke="{d["accent"]}" stroke-width="3"></rect>'
    s += f'<path d="M15 339 H285 V389 a16 16 0 0 1 -16 16 H31 a16 16 0 0 1 -16 -16 Z" fill="{d["panel"]}"></path>'
    tw = textw(d["name"], 21)
    x0 = (300 - (38 + 8 + tw)) / 2
    s += art_g(d["art"](), x0, 351, 0.19) + T(x0 + 46, 381, d["name"], 21, anchor="start")
    for cx in (51, 249):
        s += f'<circle cx="{cx}" cy="51" r="29" fill="{INK}"></circle>' + T(cx, 63, n, 34, fill="#FFFFFF")
    if n == 0:
        s += _nest(cards.ghost(), 32, 112)
        s += T(150, 268, "Sweet, but 0 sugar cubes. Water", 17, 700) + T(150, 290, "is still the best everyday drink.", 17, 700)
    else:
        rows = (n + 1) // 2
        s += _nest(cards.tower(n), 50, 339 - (rows * 44 + 18))
    return s

def special_g(i, d, shadow=True):
    """Special card: the same picture on both sides."""
    s = base(shadow) + f'<rect x="12" y="12" width="276" height="396" rx="19" fill="{d["panel"]}"></rect>' + sparks(i)
    s += T(150, 80, d["name"], 50, extra=' letter-spacing="1"')
    lines = wrap(d["text"], 17, 700, 214)
    ph = 60 if len(lines) == 2 else 40
    py = 394 - ph
    s += f'<g transform="translate(45 {106 if ph == 60 else 116}) scale(1.05)" {ARTG}>{d["art"]()}</g>'
    s += f'<rect x="28" y="{py+2}" width="244" height="{ph-4}" rx="16" fill="#FFFFFF" stroke="{INK}" stroke-width="4"></rect>'
    if len(lines) == 2:
        s += T(150, py + 26, lines[0], 17, 700) + T(150, py + 46, lines[1], 17, 700)
    else:
        s += T(150, py + 27, lines[0], 17, 700)
    return s

def placed(inner, x, y, scale=1.0, rot=0):
    """A card moved, scaled and turned about its middle, for pictures that hold several cards."""
    r = f' rotate({rot} {150*scale:g} {210*scale:g})' if rot else ''
    return f'<g transform="translate({x:g} {y:g}){r} scale({scale})">{inner}</g>'

def picture(inner, label, w=300, h=428, viewbox=None):
    """A complete SVG file, with its text outlined."""
    vb = viewbox or f"0 0 {w} {h}"
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{w}" height="{h}" role="img" aria-label="{label}">'
            f'<title>{label}</title>{outline(inner)}</svg>\n')

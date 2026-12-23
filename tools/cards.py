"""Sugar Tower card art.

Everything that is drawn on a card lives here: the colours, the faces, the drink
characters, the sugar cube towers and the three special cards.

- DRINKS and SPECIALS list the cards. Change a name, a number of sugar cubes or a
  colour here, then run build.py to redraw every picture the website uses.
- front(), back() and special() return a card as HTML (300 x 420 px). The print
  sheets are made from these.
- svgcards.py redraws the same cards as stand-alone SVG pictures for the website.
"""
import math

INK = "#4A2C2A"
FONT = "'Baloo 2', 'Nunito', 'Trebuchet MS', system-ui, sans-serif"

def a(**kw):
    return ' '.join(f'{k.replace("_","-")}="{v}"' for k, v in kw.items())
def el(tag, inner="", **kw):
    return f'<{tag} {a(**kw)}>{inner}</{tag}>'

def star4(cx, cy, r, fill="#FFFFFF", **kw):
    d = f"M{cx} {cy-r} Q{cx} {cy} {cx+r} {cy} Q{cx} {cy} {cx} {cy+r} Q{cx} {cy} {cx-r} {cy} Q{cx} {cy} {cx} {cy-r} Z"
    kw.setdefault("stroke", "none")
    return el("path", d=d, fill=fill, **kw)

def face(cx, cy, mood="smile", col=INK, s=1.0, blush="#FF8FA3"):
    e, r = 15*s, 4.6*s
    out = []
    def dot(x):
        return el("circle", cx=round(x,1), cy=cy, r=round(r,1), fill=col, stroke="none") + \
               el("circle", cx=round(x-1.4*s,1), cy=round(cy-1.4*s,1), r=round(1.5*s,1), fill="#FFFFFF", stroke="none")
    def arc(x, up):
        k = -7*s if up else 6*s
        return el("path", d=f"M{round(x-6*s,1)} {round(cy+(1 if up else -1)*s,1)} q{round(6*s,1)} {round(k,1)} {round(12*s,1)} 0", fill="none", stroke=col, stroke_width=round(3.2*s,1))
    if mood == "wink":
        out += [dot(cx-e), arc(cx+e, True)]
    elif mood == "happy":
        out += [arc(cx-e, True), arc(cx+e, True)]
    elif mood == "sleep":
        out += [arc(cx-e, False), arc(cx+e, False)]
    else:
        out += [dot(cx-e), dot(cx+e)]
    if mood in ("open", "happy"):
        out.append(el("path", d=f"M{round(cx-6*s,1)} {round(cy+8*s,1)} h{round(12*s,1)} q0 {round(9*s,1)} {round(-6*s,1)} {round(9*s,1)} q{round(-6*s,1)} 0 {round(-6*s,1)} {round(-9*s,1)} Z", fill="#E5566D", stroke=col, stroke_width=round(3*s,1)))
    elif mood == "sleep":
        out.append(el("circle", cx=cx, cy=round(cy+12*s,1), r=round(3.2*s,1), fill="none", stroke=col, stroke_width=round(3*s,1)))
    else:
        out.append(el("path", d=f"M{round(cx-6*s,1)} {round(cy+9*s,1)} q{round(6*s,1)} {round(7*s,1)} {round(12*s,1)} 0", fill="none", stroke=col, stroke_width=round(3.2*s,1)))
    for sx in (-1, 1):
        out.append(el("ellipse", cx=round(cx+sx*(e+11*s),1), cy=round(cy+9*s,1), rx=round(6.5*s,1), ry=round(4*s,1), fill=blush, stroke="none", opacity="0.75"))
    return ''.join(out)

def shadow(cx=100, rx=52):
    return el("ellipse", cx=cx, cy=205, rx=rx, ry=7, fill=INK, stroke="none", opacity="0.12")
def straw(d, col):
    return el("path", d=d, stroke=INK, stroke_width=13, fill="none") + el("path", d=d, stroke=col, stroke_width=7, fill="none")
def ice(pos):
    return ''.join(el("rect", x=x, y=y, width=22, height=22, rx=6, fill="#FFFFFF", stroke="none", opacity="0.6", transform=f"rotate({rot} {x+11} {y+11})") for x, y, rot in pos)
def bubbles(pos, col="#FFFFFF"):
    return ''.join(el("circle", cx=x, cy=y, r=r, fill=col, stroke="none", opacity="0.75") for x, y, r in pos)
def slice_(cx, cy, r, rind, flesh, seg):
    return (el("circle", cx=cx, cy=cy, r=r, fill=rind) + el("circle", cx=cx, cy=cy, r=r-6, fill=flesh, stroke="none") +
            el("path", d=f"M{cx-r+8} {cy} H{cx+r-8} M{cx} {cy-r+8} V{cy+r-8} M{cx-r+11} {cy-r+11} L{cx+r-11} {cy+r-11} M{cx+r-11} {cy-r+11} L{cx-r+11} {cy+r-11}", stroke=seg, stroke_width="2.4", fill="none"))
def lemon(cx, cy, r=19): return slice_(cx, cy, r, "#FFD84D", "#FFF4AE", "#F2C200")
def orange(cx, cy, r=20): return slice_(cx, cy, r, "#FF9F2E", "#FFD694", "#FF8A00")
def peach(cx, cy):
    return (el("path", d=f"M{cx+3} {cy-15} q13 -15 24 -6 q-9 13 -24 6 Z", fill="#7CC36B", stroke_width=4) +
            el("circle", cx=cx, cy=cy, r=18, fill="#FFB199") +
            el("path", d=f"M{cx+1} {cy-17} q-8 15 -1 32", fill="none", stroke_width=3, opacity="0.45"))
def leaf(cx, cy, rot=0):
    return el("path", d=f"M{cx} {cy} q4 -18 22 -20 q0 18 -22 20 Z", fill="#7CC36B", stroke_width=4, transform=f"rotate({rot} {cx} {cy})")
def drop(cx, cy, col, s=1.0):
    return el("path", d=f"M{cx} {cy-10*s} q{-9*s} {12*s} {-9*s} {17*s} a{9*s} {9*s} 0 0 0 {18*s} 0 q0 {-5*s} {-9*s} {-17*s} Z", fill=col, stroke_width=3.5)
def hilite(d): return el("path", d=d, stroke="#FFFFFF", stroke_width=7, fill="none", opacity="0.55")

RIM = "#E4E1EA"
def can(body, band, mood="smile", fcol=INK, extra="", icon=None):
    return (shadow() + el("rect", x=66, y=186, width=68, height=14, rx=7, fill=RIM) +
            el("rect", x=58, y=52, width=84, height=142, rx=20, fill=body) +
            el("path", d="M58 150 H142 V174 H58 Z", fill=band) +
            el("rect", x=66, y=40, width=68, height=18, rx=9, fill=RIM) +
            el("path", d="M92 45 H108", stroke_width=4, opacity="0.4", fill="none") +
            hilite("M72 74 V114") + (icon or star4(100, 162, 9, fill=body, stroke=INK, stroke_width=3)) + extra + face(100, 112, mood, fcol))
def glass(liquid, strawcol, mood="smile", extra="", ices=((70, 94, -12), (106, 98, 10))):
    return (shadow() + straw("M130 12 L113 120", strawcol) +
            el("path", d="M58 88 H142 L134.5 188 Q134 197 125 197 H75 Q66 197 65.5 188 Z", fill=liquid, stroke="none") + ice(ices) +
            el("path", d="M54 56 H146 L136 190 Q135 200 125 200 H75 Q65 200 64 190 Z", fill="#FFFFFF", fill_opacity="0.3") +
            el("path", d="M57 88 H143", stroke_width=3, opacity="0.35", fill="none") + extra + face(100, 150, mood))
def bottle(liquid, cap, mood="smile", nozzle=False, extra="", label="#FFFFFF", fcol=INK):
    return (shadow(rx=46) + (el("rect", x=91, y=7, width=18, height=17, rx=5, fill="#FFFFFF") if nozzle else "") +
            el("rect", x=82, y=20, width=36, height=24, rx=7, fill=cap) +
            el("rect", x=88, y=44, width=24, height=16, fill="#FFFFFF", fill_opacity="0.75") +
            el("path", d="M70 78 Q70 60 88 60 H112 Q130 60 130 78 L133 186 Q133 200 119 200 H81 Q67 200 67 186 Z", fill=liquid) +
            el("path", d="M68.5 154 H131.5 L132.5 182 H67.5 Z", fill=label) + hilite("M79 82 V120") + extra + face(100, 122, mood, fcol))
def carton(body, top, strawcol, mood="smile", extra=""):
    return (shadow() + straw("M112 58 L119 26 L142 18", strawcol) +
            el("path", d="M60 78 L76 54 H124 L140 78 Z", fill=top) +
            el("rect", x=60, y=76, width=80, height=124, rx=10, fill=body) +
            el("path", d="M60 160 H140 V180 H60 Z", fill=top) + hilite("M72 90 V124") + extra + face(100, 124, mood))
def jar(liquid, strawcol, mood="smile", extra=""):
    return (shadow() + el("path", d="M142 104 Q174 104 174 131 Q174 158 142 158", fill="none") + straw("M126 12 L113 112", strawcol) +
            el("path", d="M61 94 H139 V178 Q139 197 121 197 H79 Q61 197 61 178 Z", fill=liquid, stroke="none") + ice(((70, 100, -10), (106, 104, 12))) +
            el("rect", x=58, y=62, width=84, height=138, rx=22, fill="#FFFFFF", fill_opacity="0.3") +
            el("rect", x=62, y=48, width=76, height=18, rx=7, fill="#C9CED6") + extra + face(100, 152, mood))
def mug(liquid, mood="smile", extra=""):
    return (shadow(cx=98, rx=54) + el("path", d="M140 116 Q172 116 172 142 Q172 168 140 168", fill="none") +
            el("path", d="M50 96 H142 V168 Q142 200 110 200 H82 Q50 200 50 168 Z", fill="#FFFFFF") +
            el("ellipse", cx=96, cy=97, rx=46, ry=10, fill=liquid) +
            el("path", d="M122 100 Q136 116 130 132", fill="none", stroke_width=3) +
            el("rect", x=121, y=130, width=18, height=20, rx=4, fill="#FFD84D", stroke_width=3.5) + extra + face(92, 150, mood))

def svg(inner, label, w=190, h=209, vb="0 0 200 220", extra_style=""):
    return (f'<svg role="img" aria-label="{label}" viewBox="{vb}" width="{w}" height="{h}" style="display: block; flex: none; position: relative{extra_style}">'
            f'<g fill="none" stroke="{INK}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round">{inner}</g></svg>')

ZP = "#D8F5E6"
DRINKS = [
 dict(name="Lemonade", n=10, panel="#FFF1A8", accent="#FFD84D", art=lambda: glass("#FFE27A", "#FF8FA3", "happy", extra=lemon(146, 60))),
 dict(name="Cola", n=10, panel="#FFD2CC", accent="#F47C7C", art=lambda: can("#F47C7C", "#FFFFFF", "smile")),
 dict(name="Orange Juice", n=10, panel="#FFDFB3", accent="#FFB347", art=lambda: glass("#FFB347", "#7CC36B", "wink", extra=orange(146, 60), ices=())),
 dict(name="Peach Iced Tea", n=8, panel="#FFDACA", accent="#FFB199", art=lambda: glass("#E8A66B", "#FF8FA3", "smile", extra=peach(146, 60))),
 dict(name="Ginger Ale", n=8, panel="#F2EBBB", accent="#E6CF6A", art=lambda: can("#E6CF6A", "#8FD17F", "open", extra=bubbles(((126, 76, 5), (118, 92, 3.5), (130, 132, 4))))),
 dict(name="Chocolate Soy Milk", n=8, panel="#EBD5C3", accent="#C89472", art=lambda: carton("#C89472", "#F7E8DA", "#FF8FA3", "smile")),
 dict(name="Sparkling Juice", n=7, panel="#E8D9FB", accent="#C9A0F0", art=lambda: bottle("#C9A0F0", "#FFD84D", "happy", extra=bubbles(((118, 88, 4.5), (84, 140, 3.5), (120, 144, 4), (112, 74, 3))) + ''.join(el("circle", cx=x, cy=y, r=5.5, fill="#9B6BD6", stroke_width=3) for x, y in ((93, 165), (107, 165), (100, 174))))),
 dict(name="Honey Green Tea", n=6, panel="#DEF0C4", accent="#BEDD8F", art=lambda: bottle("#BEDD8F", "#7CC36B", "smile", extra=drop(90, 170, "#FFC93C", 0.8) + leaf(100, 176, 20))),
 dict(name="Sports Drink", n=5, panel="#CCEBFC", accent="#7CCBF5", art=lambda: bottle("#7CCBF5", "#FF9F2E", "open", nozzle=True, extra=drop(100, 170, "#7CCBF5", 0.8))),
 dict(name="Vitamin Drink", n=5, panel="#FFD7E5", accent="#FFA3C4", art=lambda: bottle("#FFA3C4", "#FFFFFF", "wink", extra=el("path", d="M100 159 V177 M91 168 H109", stroke="#FF6FA5", stroke_width=6, fill="none"))),
 dict(name="Lemon Tea", n=3, panel="#FBEBC0", accent="#F4CF85", art=lambda: mug("#F4CF85", "smile", extra=lemon(56, 88, 17))),
 dict(name="Homemade Iced Tea", n=1, panel="#F6DDC4", accent="#DFA066", art=lambda: jar("#DFA066", "#7CC36B", "happy")),
 dict(name="Zero Cola", n=0, panel=ZP, accent="#8FE0B5", art=lambda: can("#6E6676", "#FFFFFF", "smile", fcol="#FFFFFF", icon=star4(100, 162, 9, fill="#6E6676", stroke=INK, stroke_width=3))),
 dict(name="Zero Lemon Soda", n=0, panel=ZP, accent="#8FE0B5", art=lambda: can("#C8EE95", "#FFD84D", "wink", extra=bubbles(((126, 78, 5), (120, 94, 3.5))), icon=star4(100, 162, 9, fill="#FFFFFF", stroke=INK, stroke_width=3))),
 dict(name="Zero Iced Tea", n=0, panel=ZP, accent="#8FE0B5", art=lambda: glass("#E8A66B", "#8FE0B5", "happy", extra=leaf(140, 62, -30))),
 dict(name="Zero Sports Drink", n=0, panel=ZP, accent="#8FE0B5", art=lambda: bottle("#A9E3F7", "#6E6676", "smile", nozzle=True, extra=drop(100, 170, "#A9E3F7", 0.8))),
]

SPARK = [((238, 74, 9), (36, 150, 7), (246, 232, 6)), ((40, 96, 8), (244, 158, 9), (30, 262, 6)), ((236, 118, 7), (34, 200, 9), (248, 286, 6))]
def sparkles(i):
    s = ''.join(star4(x, y, r) for x, y, r in SPARK[i % 3])
    s += ''.join(el("circle", cx=x, cy=y, r=3, fill="#FFFFFF", stroke="none") for x, y in (((60, 78), (224, 196)), ((230, 90), (52, 236)), ((48, 120), (232, 250)))[i % 3])
    return f'<svg aria-hidden="true" viewBox="0 0 276 392" width="276" height="392" style="position: absolute; left: 0; top: 0; opacity: 0.9">{s}</svg>'

OUTER = f"position: relative; width: 300px; height: 420px; box-sizing: border-box; border: 4px solid {INK}; border-radius: 30px; background: #FFFFFF; padding: 8px; box-shadow: 0 8px 0 rgba(74, 44, 42, 0.16)"
QCUBE = (f'<svg role="img" aria-label="How many sugar cubes?" viewBox="0 0 48 48" width="48" height="48" style="display: block; flex: none">'
         f'<rect x="5" y="5" width="38" height="38" rx="10" fill="#FFFFFF" stroke="{INK}" stroke-width="4"></rect>'
         f'<text x="24" y="34" text-anchor="middle" font-family="{FONT}" font-weight="800" font-size="27" fill="{INK}">?</text></svg>')

def front(i, d):
    zero = d["n"] == 0
    ribbon = (f'<div style="padding: 2px 12px 0; border: 3px solid {INK}; border-radius: 999px; background: #FFFFFF; font: 800 17px/1.55 {FONT}; letter-spacing: 1px; color: {INK}">ZERO</div>' if zero else '')
    return (f'<div style="{OUTER}">\n'
            f'<div style="position: relative; width: 100%; height: 100%; box-sizing: border-box; border-radius: 19px; background: {d["panel"]}; padding: 12px 12px 14px; display: flex; flex-direction: column; align-items: center; justify-content: space-between; overflow: hidden">\n'
            f'{sparkles(i)}\n'
            f'<div style="position: relative; align-self: stretch; display: flex; justify-content: space-between; align-items: center; height: 48px">{QCUBE}{ribbon}</div>\n'
            f'{svg(d["art"](), d["name"] + " character", w=232, h=255, extra_style="; margin: -30px 0 -8px")}\n'
            f'<div style="position: relative; box-sizing: border-box; max-width: 100%; padding: 7px 18px 3px; border: 4px solid {INK}; border-radius: 22px; background: #FFFFFF; font: 800 27px/1.1 {FONT}; color: {INK}; text-align: center">{d["name"]}</div>\n'
            f'</div>\n</div>')

def cube(x, y, mood=None):
    s = (el("rect", x=x, y=y, width=46, height=46, rx=10, fill="#FFFFFF", stroke=INK, stroke_width=4) +
         el("path", d=f"M{x+9} {y+38} H{x+38} V{y+9}", stroke="#E4DBF2", stroke_width=4, fill="none") +
         el("circle", cx=x+11, cy=y+11, r=2.2, fill="#E4DBF2", stroke="none"))
    if mood: s += face(x+23, y+21, mood, s=0.62)
    return s
def tower(n):
    rows = math.ceil(n/2); parts = [el("ellipse", cx=100, cy=235, rx=66, ry=7, fill=INK, stroke="none", opacity="0.12")]
    moods = ["smile", "happy", "wink", "open"]
    for r in range(rows):
        y = 232 - 46 - r*44; top = (r == rows-1)
        if top and n % 2 == 1:
            parts.append(cube(77, y, moods[n % 4]))
        else:
            parts.append(cube(53, y, moods[n % 4] if top else None)); parts.append(cube(101, y, moods[(n+1) % 4] if top else None))
    h = rows*44 + 2 + 16
    return (f'<svg role="img" aria-label="{n} sugar cube{"" if n == 1 else "s"}" viewBox="0 {244-h} 200 {h}" width="200" height="{h}" style="display: block; flex: none">'
            f'<g stroke-linejoin="round" stroke-linecap="round">{"".join(parts)}</g></svg>')
def ghost():
    s = (el("ellipse", cx=100, cy=101, rx=50, ry=6, fill=INK, stroke="none", opacity="0.12") +
         el("rect", x=68, y=34, width=64, height=64, rx=14, fill="#FFFFFF", fill_opacity="0.6", stroke=INK, stroke_width=4, stroke_dasharray="1 10", stroke_linecap="round") +
         star4(100, 66, 15, fill="#FFD84D", stroke=INK, stroke_width=3, stroke_linejoin="round") + star4(150, 40, 9, fill="#8FE0B5") + star4(46, 60, 7, fill="#8FE0B5") + star4(144, 86, 5, fill="#FFD84D"))
    return f'<svg role="img" aria-label="No sugar cubes" viewBox="0 0 200 112" width="236" height="132" style="display: block; flex: none">{s}</svg>'
def badge(n, side):
    return (f'<div style="position: absolute; {side}: 10px; top: 10px; width: 58px; height: 58px; box-sizing: border-box; border-radius: 50%; background: {INK}; color: #FFFFFF; font: 800 34px/62px {FONT}; text-align: center">{n}</div>')
def back(i, d):
    n = d["n"]
    if n == 0:
        mid = (ghost() + f'<div style="max-width: 244px; font: 700 17px/1.3 {FONT}; color: {INK}; text-align: center; text-wrap: balance">Sweet, but 0 sugar cubes. Water is still the best everyday drink.</div>')
        midstyle = "flex-direction: column; align-items: center; justify-content: center; gap: 8px; padding-top: 60px"
    else:
        mid = tower(n); midstyle = "align-items: flex-end; justify-content: center"
    return (f'<div style="{OUTER}">\n'
            f'<div style="position: relative; width: 100%; height: 100%; box-sizing: border-box; border: 3px solid {d["accent"]}; border-radius: 19px; background: #FFFFFF; display: flex; flex-direction: column; overflow: hidden">\n'
            f'<div style="flex: 1 1 auto; min-height: 0; display: flex; {midstyle}">{mid}</div>\n'
            f'<div style="flex: none; box-sizing: border-box; min-height: 66px; padding: 8px 10px; background: {d["panel"]}; display: flex; align-items: center; justify-content: center; gap: 8px">'
            f'{svg(d["art"](), d["name"], w=38, h=42)}'
            f'<div style="font: 800 21px/1.1 {FONT}; color: {INK}; padding-top: 4px">{d["name"]}</div></div>\n'
            f'{badge(n, "left")}{badge(n, "right")}\n'
            f'</div>\n</div>')

def skip_art():
    return (el("path", d="M24 160 Q100 -104 176 160", stroke_width=7, stroke_dasharray="1 15", fill="none") +
            el("path", d="M176 160 l3 -23 M176 160 l-18 -12", stroke_width=7, fill="none") +
            el("ellipse", cx=100, cy=173, rx=40, ry=6, fill=INK, stroke="none", opacity="0.14") +
            el("path", d="M70 102 H130 L124.5 160 Q124 167 117 167 H83 Q76 167 75.5 160 Z", fill="#FFD84D", stroke="none") +
            el("path", d="M66 78 H134 L126 162 Q125 170 117 170 H83 Q75 170 74 162 Z", fill="#FFFFFF", fill_opacity="0.45") + face(100, 128, "sleep") +
            f'<text x="92" y="68" font-family="{FONT}" font-weight="800" font-size="22" fill="{INK}" stroke="none">z</text>'
            f'<text x="106" y="52" font-family="{FONT}" font-weight="800" font-size="16" fill="{INK}" stroke="none">z</text>')
def reverse_art():
    def arrow(d, w):
        return el("path", d=d, stroke=INK, stroke_width=17, fill="none") + el("path", d=w, stroke=INK, stroke_width=17, fill="none") + el("path", d=d, stroke="#FFFFFF", stroke_width=8, fill="none") + el("path", d=w, stroke="#FFFFFF", stroke_width=8, fill="none")
    return (arrow("M32 74 A72 72 0 0 1 162 60", "M162 60 l0 -22 M162 60 l-19 -11") + arrow("M168 116 A72 72 0 0 1 38 130", "M38 130 l0 22 M38 130 l19 11") +
            el("rect", x=71, y=66, width=58, height=58, rx=13, fill="#FFFFFF", stroke_width=5) + el("path", d="M82 114 H119 V78", stroke="#E4DBF2", stroke_width=5, fill="none") + face(100, 92, "happy", s=0.8))
def refill_art():
    return (el("rect", x=112, y=24, width=56, height=78, rx=10, fill="#FFF1A8", transform="rotate(14 140 63)") + el("rect", x=96, y=22, width=56, height=78, rx=10, fill="#FFFFFF", transform="rotate(-6 124 61)") +
            el("ellipse", cx=84, cy=177, rx=44, ry=6, fill=INK, stroke="none", opacity="0.14") +
            drop(58, 48, "#FF8FA3", 0.9) + drop(84, 34, "#FF8FA3", 0.7) +
            el("path", d="M50 84 H118 L112.5 164 Q112 171 105 171 H63 Q56 171 55.5 164 Z", fill="#FF8FA3", stroke="none") +
            el("path", d="M46 70 H122 L114 166 Q113 174 105 174 H63 Q55 174 54 166 Z", fill="#FFFFFF", fill_opacity="0.4") + face(84, 126, "open") +
            el("circle", cx=152, cy=142, r=30, fill=INK, stroke="#FFFFFF", stroke_width=5) +
            f'<text x="152" y="154" text-anchor="middle" font-family="{FONT}" font-weight="800" font-size="34" fill="#FFFFFF" stroke="none">+2</text>')
SPECIALS = [
 dict(name="SKIP", panel="#FF9E9E", text="The next player skips a turn.", art=skip_art),
 dict(name="REVERSE", panel="#B9A6F5", text="Play goes the other way.", art=reverse_art),
 dict(name="REFILL", panel="#7FDDC0", text="The next player draws 2 cards and skips a turn.", art=refill_art),
]
def special(i, d):
    return (f'<div style="{OUTER}">\n'
            f'<div style="position: relative; width: 100%; height: 100%; box-sizing: border-box; border-radius: 19px; background: {d["panel"]}; padding: 18px 14px 14px; display: flex; flex-direction: column; align-items: center; justify-content: space-between; overflow: hidden">\n'
            f'{sparkles(i)}\n'
            f'<div style="position: relative; font: 800 50px/1 {FONT}; letter-spacing: 1px; color: {INK}; padding-top: 6px">{d["name"]}</div>\n'
            f'{svg(d["art"](), d["name"] + " card picture", w=210, h=200, vb="0 0 200 190")}\n'
            f'<div style="position: relative; box-sizing: border-box; width: 100%; padding: 9px 12px 5px; border: 4px solid {INK}; border-radius: 18px; background: #FFFFFF; font: 700 17px/1.2 {FONT}; color: {INK}; text-align: center; text-wrap: balance">{d["text"]}</div>\n'
            f'</div>\n</div>')

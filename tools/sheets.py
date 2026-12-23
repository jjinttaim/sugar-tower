"""A4 print sheets for the Sugar Tower cards: 5 double-sided sheets, 9 cards a sheet.

pages() returns the 10 pages (front and back of each sheet) as HTML. Each page is
794 x 1123 px, which is A4 at 96 px per inch, so one card prints at 63 x 88.2 mm.
"""
import cards
from cards import INK, FONT, DRINKS, SPECIALS

# print cards carry no drop shadow: the white edge round the outline is the cut margin
cards.OUTER = cards.OUTER.replace("; box-shadow: 0 8px 0 rgba(74, 44, 42, 0.16)", "")
assert "box-shadow" not in cards.OUTER

MM = 96 / 25.4
PW, PH = 794, 1123                    # A4 at 96 px/in
CW, CH = 63 * MM, 88.2 * MM           # one card: 63 x 88.2 mm
GW, GH = 3 * CW, 3 * CH
GX, GY = (PW - GW) / 2, (PH - GH) / 2
S = 0.756                             # the 300 x 420 card drawn at 60 x 84 mm inside its cell
LINE = "#B3B3B3"

def px(v):
    return f"{v:.2f}".rstrip("0").rstrip(".")

def cell(card_html):
    if card_html is None:
        return '<div></div>'
    return (f'<div style="display: flex; align-items: center; justify-content: center; overflow: hidden">'
            f'<div style="position: relative; flex: none; width: {px(300*S)}px; height: {px(420*S)}px">'
            f'<div style="position: absolute; left: 0; top: 0; width: 300px; height: 420px; transform: scale({S}); transform-origin: 0 0">\n{card_html}\n</div></div></div>')

def guides():
    xs = [GX + k * CW for k in range(4)]
    ys = [GY + k * CH for k in range(4)]
    lines = ''.join(f'<line x1="{px(x)}" y1="{px(GY)}" x2="{px(x)}" y2="{px(GY+GH)}"></line>' for x in xs)
    lines += ''.join(f'<line x1="{px(GX)}" y1="{px(y)}" x2="{px(GX+GW)}" y2="{px(y)}"></line>' for y in ys)
    return (f'<svg aria-hidden="true" viewBox="0 0 {PW} {PH}" width="{PW}" height="{PH}" style="position: absolute; left: 0; top: 0">'
            f'<g stroke="{LINE}" stroke-width="1" fill="none">{lines}</g></svg>')

def sheet(top_left, bottom, card_htmls):
    label = f"position: absolute; font: 700 13px/16px {FONT}; color: {INK}; white-space: nowrap"
    return f'''<div style="position: relative; width: {PW}px; height: {PH}px; box-sizing: border-box; background: #FFFFFF; overflow: hidden">
{guides()}
<div style="{label}; left: 40px; top: 40px">{top_left}</div>
<div style="{label}; right: 40px; top: 40px">A4 &#183; Print at 100% (actual size)</div>
<div style="position: absolute; left: {px(GX)}px; top: {px(GY)}px; width: {px(GW)}px; height: {px(GH)}px; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); grid-template-rows: repeat(3, minmax(0, 1fr))">
{chr(10).join(cell(c) for c in card_htmls)}
</div>
<div style="{label}; left: 40px; top: 1066px">{bottom}</div>
</div>'''

def mirror(card_htmls):
    """The other side of a sheet that is turned over on its long edge."""
    return [c for r in range(3) for c in reversed(card_htmls[r*3:r*3+3])]

D = [("d", i) for i in range(len(DRINKS))]
SK, RV, RF = ("s", 0), ("s", 1), ("s", 2)
LAYOUT = [D[0:9], D[0:9], D[9:16] + [SK, RV], D[9:16] + [SK, RV], [SK, SK, RV, RV, RF, RF, RF, RF, None]]

def draw(slot, side):
    if slot is None:
        return None
    kind, i = slot
    if kind == "s":
        return cards.special(i, SPECIALS[i])
    return cards.front(i, DRINKS[i]) if side == "front" else cards.back(i, DRINKS[i])

# every card the rules ask for is on the sheets: 2 of each drink, 4 of each special card
count = {}
for slots in LAYOUT:
    for slot in slots:
        if slot:
            count[slot] = count.get(slot, 0) + 1
assert all(count[("d", i)] == 2 for i in range(16)) and all(count[("s", i)] == 4 for i in range(3)), count
assert sum(count.values()) == 44

def pages():
    """The 10 pages in print order: sheet 1 front, sheet 1 back, sheet 2 front, ..."""
    out = []
    for k, slots in enumerate(LAYOUT, 1):
        same = all(s is None or s[0] == "s" for s in slots)
        out.append(sheet(f"SUGAR TOWER &#183; Sheet {k} of 5 &#183; FRONT{'' if same else ' (drink side)'}",
                         f"Print Sheet {k} BACK on the other side (flip on the long edge). Then cut along the grey lines.",
                         [draw(s, "front") for s in slots]))
        out.append(sheet(f"SUGAR TOWER &#183; Sheet {k} of 5 &#183; BACK{' (same pictures)' if same else ' (sugar cube side)'}",
                         f"This is the other side of Sheet {k} FRONT. The columns are mirrored so both sides line up.",
                         mirror([draw(s, "back") for s in slots])))
    return out

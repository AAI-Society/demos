"""Render landscape.json to landscape.svg.

Usage: python3 landscape/build_landscape.py
The data lives in landscape.json; edit that, not the SVG.
"""
import json
from pathlib import Path
from xml.sax.saxutils import escape

HERE = Path(__file__).parent
DATA = json.loads((HERE / "landscape.json").read_text())

W = 1600
PAD = 40
GAP = 20
BG, PANEL, LINE = "#0A0A0A", "#141414", "#2A2A2A"
LIME, PAPER, MUTED = "#CFFF04", "#F0EDEA", "#8F8A82"
SANS = "Inter, -apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, 'IBM Plex Mono', Menlo, Consolas, monospace"

TILE_H = 58
TILE_GAP = 10
BOX_HEAD = 58

out = []


def text(x, y, s, size=14, fill=PAPER, family=SANS, weight=400, anchor="start", spacing=None):
    extra = f' letter-spacing="{spacing}"' if spacing else ""
    out.append(
        f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" font-weight="{weight}" '
        f'fill="{fill}" text-anchor="{anchor}"{extra}>{escape(s)}</text>'
    )


def rect(x, y, w, h, fill="none", stroke="none", r=8, dash=None, sw=1):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" '
        f'stroke="{stroke}" stroke-width="{sw}"{d}/>'
    )


STYLE = {
    # kind: (fill, stroke, dash, name colour, sub colour, mark fill, mark text)
    "standard": (LIME, LIME, None, BG, "#3A4700", BG, LIME),
    "tool": (BG, LIME, None, PAPER, MUTED, LIME, BG),
    "doc": (BG, "#5A5650", None, PAPER, MUTED, PAPER, BG),
    "ext": (BG, "#5A5650", "2 4", PAPER, MUTED, "#3A3835", PAPER),
    "open": (PANEL, "#4A4742", "5 5", MUTED, "#6B6660", None, None),
}


def tile(x, y, w, item):
    fill, stroke, dash, name_c, sub_c, mark_fill, mark_text = STYLE[item["kind"]]
    rect(x, y, w, TILE_H, fill=fill, stroke=stroke, dash=dash, r=6, sw=1.5 if item["kind"] == "tool" else 1)
    tx = x + 14
    if mark_fill:
        rect(x + 10, y + 10, 38, 38, fill=mark_fill, r=5)
        letters = "".join(c for c in item["name"] if c.isalnum())[:2]
        text(x + 29, y + 35, letters.upper() if item["kind"] != "tool" else letters, 15, mark_text, MONO, 700, "middle")
        tx = x + 60
    family = MONO if item["kind"] in ("tool", "ext") else SANS
    text(tx, y + 25, item["name"], 13.5 if item["kind"] == "open" else 14.5, name_c, family, 600)
    text(tx, y + 44, item["sub"], 12, sub_c)


def box_height(n_items, cols):
    rows = -(-n_items // cols)
    return BOX_HEAD + rows * TILE_H + (rows - 1) * TILE_GAP + 18


def box(x, y, w, h, b, cols):
    rect(x, y, w, h, fill=PANEL, stroke=LINE, r=10)
    text(x + 18, y + 28, b["name"].upper(), 13, LIME, MONO, 700, spacing="1.5")
    text(x + 18, y + 46, b["note"], 12, MUTED)
    tw = (w - 36 - (cols - 1) * TILE_GAP) / cols
    for i, item in enumerate(b["items"]):
        cx = x + 18 + (i % cols) * (tw + TILE_GAP)
        cy = y + BOX_HEAD + (i // cols) * (TILE_H + TILE_GAP)
        tile(cx, cy, tw, item)


y = PAD
text(PAD, y + 16, "ADVANCED AI SOCIETY  /  OPEN VERIFICATION LAB", 13, LIME, MONO, 700, spacing="2")
text(PAD, y + 62, DATA["title"], 40, PAPER, SANS, 700)
text(PAD, y + 92, DATA["subtitle"], 16, MUTED)
y += 122

# Keystones
kw = (W - 2 * PAD - GAP) / 2
KH = 150
for i, k in enumerate(DATA["keystones"]):
    x = PAD + i * (kw + GAP)
    rect(x, y, kw, KH, fill=LIME, r=10)
    text(x + 24, y + 30, "KEYSTONE", 12, "#3A4700", MONO, 700, spacing="2")
    text(x + 24, y + 72, k["name"], 34, BG, SANS, 800)
    text(x + kw - 24, y + 30, "AAI-Society/" + k["repo"], 12, "#3A4700", MONO, 600, "end")
    text(x + 24, y + 100, k["line"], 14.5, "#1A1F00", SANS, 500)
    text(x + 24, y + 128, "   ·   ".join(k["facts"]), 12.5, "#3A4700", MONO, 600)
y += KH + GAP

# Domain rows
bw = (W - 2 * PAD - 2 * GAP) / 3
for row in DATA["rows"]:
    h = max(box_height(len(b["items"]), 2) for b in row)
    for i, b in enumerate(row):
        box(PAD + i * (bw + GAP), y, bw, h, b, 2)
    y += h + GAP

# Wide row
wide = DATA["wide"]
h = box_height(len(wide["items"]), 4)
box(PAD, y, W - 2 * PAD, h, wide, 4)
y += h + GAP

# Builds on
BH = 86
rect(PAD, y, W - 2 * PAD, BH, fill=BG, stroke=LINE, r=10)
text(PAD + 18, y + 28, "BUILDS ON", 13, MUTED, MONO, 700, spacing="1.5")
cx = PAD + 18
for name in DATA["builds_on"]:
    cw = 22 + len(name) * 7.6
    rect(cx, y + 42, cw, 28, fill="none", stroke="#3A3835", r=14)
    text(cx + cw / 2, y + 61, name, 12.5, MUTED, MONO, 500, "middle")
    cx += cw + 10
y += BH + 26

# Legend
lx = PAD
for kind, label in [("standard", "standard"), ("tool", "open-source tool"), ("doc", "guide or document"),
                    ("ext", "implementation outside the Society"), ("open", "open research question")]:
    fill, stroke, dash, *_ = STYLE[kind]
    rect(lx, y - 12, 22, 14, fill=fill, stroke=stroke, dash=dash, r=3)
    text(lx + 30, y, label, 12.5, MUTED)
    lx += 52 + len(label) * 7.2
text(W - PAD, y, "advancedaisociety.org", 12.5, MUTED, MONO, 500, "end")
y += PAD - 8

svg = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {int(y)}" width="{W}" height="{int(y)}" '
    f'role="img" aria-label="{escape(DATA["title"])}: {escape(DATA["subtitle"])}">\n'
    f'<rect width="{W}" height="{int(y)}" fill="{BG}"/>\n' + "\n".join(out) + "\n</svg>\n"
)
(HERE / "landscape.svg").write_text(svg)
print(f"wrote landscape.svg ({W}x{int(y)})")

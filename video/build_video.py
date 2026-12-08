"""Build the demo reel from the saved demo output.

Every terminal scene replays demos/<name>/output.txt, which run-all.sh wrote
from a real run. Nothing shown in a terminal is typed in by hand here.

Usage:
    python3 video/build_video.py --music /path/to/track.mp3 [--fonts DIR] [--out FILE]

--fonts is a folder holding Inter-Variable.ttf, IBMPlexMono-Regular.ttf and
IBMPlexMono-Medium.ttf (the Society's brand fonts). Without it the system
fonts are used.

Needs: Pillow, ffmpeg, rsvg-convert (for the landscape slide).
"""
import argparse
import re
import subprocess
import sys
import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
W, H, FPS = 1920, 1080, 30
BG, PANEL, LINE = (10, 10, 10), (20, 20, 20), (42, 42, 42)
LIME, PAPER, MUTED = (207, 255, 4), (240, 237, 234), (143, 138, 130)
RED, AMBER = (255, 107, 94), (255, 190, 92)

# ---------------------------------------------------------------- storyboard
# ("title", seconds) | ("text", seconds, kicker, headline, body)
# ("card", seconds, kicker, name, tagline, facts)
# ("term", seconds, demo folder, window title, caption, options)
# ("image", seconds, kicker, path)
STORY = [
    ("title", 6.5),
    ("text", 6, "OUR MISSION",
     "To ensure the power to verify what AI does belongs to everyone.",
     "These are working demos from the Open Verification Lab. Every terminal you are about to see is a real run."),
    ("card", 4.5, "KEYSTONE 01  /  THE STANDARD", "Proof-of-Control",
     "Evidence that an AI agent stayed within the controls it was given.",
     "127 requirements   ·   6 domains   ·   4 Verifiability Tiers   ·   an LF Decentralized Trust lab"),
    ("term", 25, "01-proof-of-control", "ov-poc-standard / impl",
     "11 attacks on an agent's evidence trail. Each one succeeds without the requirement and stops with it.", {}),
    ("card", 4.5, "KEYSTONE 02  /  DISCLOSURE", "VSLA",
     "On what basis should one machine believe another machine's bug report?",
     "3 levels   ·   2 tracks   ·   26 threats   ·   modelled on SLSA"),
    ("term", 21, "02-vsla", "vsla / reference verifier",
     "The sender claims a level. The receiver computes one. Claimed L2, verified L1.", {"truncate": True}),
    ("card", 3.5, "C4 AUTHORIZATION", "transit", "Signing the bytes is not signing the deed.", ""),
    ("term", 13, "03-transit", "transit",
     "One signed request. The policy engine approves one transfer; the backend executes another.", {"sections": [0]}),
    ("card", 3.5, "EVIDENCE AND AUDIT", "ephemeris", "Internal consistency is not evidence.", ""),
    ("term", 14, "04-ephemeris", "ephemeris",
     "A rewritten log passes every internal check. Only a root someone else already holds catches it.", {}),
    ("card", 3.5, "C6 SECURITY", "parallax", "Which parties must you still trust, and for how long would you not know?", ""),
    ("term", 12, "05-parallax", "parallax",
     "A hardware enclave still leaves five parties to trust. Four of them you would never catch.", {}),
    ("card", 3.5, "C5 IDENTITY", "occultation", "What does unlinkability cost per action, and what breaks when it runs out?", ""),
    ("term", 13, "06-occultation", "occultation",
     "Ordinary patch drift splits a fleet of 120 until one host is alone, identified before any credential is shown.",
     {"sections": [1], "truncate": True}),
    ("card", 3.5, "C1 PROVENANCE", "spectrum", "A digest is a change detector, not a checkable claim.", ""),
    ("term", 11, "07-spectrum", "spectrum",
     "It catches a tool that changes after approval. It does not catch poisoned content, and it says so.", {}),
    ("card", 3.5, "EVIDENCE AND AUDIT", "poc-audit", "What actually backs each claim in an evidence record.", ""),
    ("term", 13, "08-poc-audit", "poc-audit",
     "A record that passes validation. Field by field: 2 established, 1 asserted, the rest unchecked.", {"truncate": True}),
    ("image", 9, "THE LANDSCAPE", "landscape/landscape.svg"),
    ("text", 8, "GET INVOLVED",
     "There is no safe, responsible, or accountable AI without verifiable AI.",
     "Run the demos: github.com/AAI-Society/demos\nJoin the work: advancedaisociety.org"),
]

# ---------------------------------------------------------------- fonts
FONT_DIR = None


def font(kind, size):
    if FONT_DIR:
        try:
            if kind in ("sans", "bold"):
                f = ImageFont.truetype(str(FONT_DIR / "Inter-Variable.ttf"), size)
                f.set_variation_by_name("Bold" if kind == "bold" else "Regular")
                return f
            name = "IBMPlexMono-Medium.ttf" if kind == "monob" else "IBMPlexMono-Regular.ttf"
            return ImageFont.truetype(str(FONT_DIR / name), size)
        except OSError:
            pass
    system = {
        "sans": ("/System/Library/Fonts/Helvetica.ttc", 0), "bold": ("/System/Library/Fonts/Helvetica.ttc", 1),
        "mono": ("/System/Library/Fonts/Menlo.ttc", 0), "monob": ("/System/Library/Fonts/Menlo.ttc", 1),
    }[kind]
    try:
        return ImageFont.truetype(system[0], size, index=system[1])
    except OSError:
        return ImageFont.load_default(size)


_fonts = {}


def F(kind, size):
    if (kind, size) not in _fonts:
        _fonts[(kind, size)] = font(kind, size)
    return _fonts[(kind, size)]


def wrap_px(draw, text, fnt, width):
    lines = []
    for para in text.split("\n"):
        cur = ""
        for word in para.split():
            trial = (cur + " " + word).strip()
            if draw.textlength(trial, font=fnt) <= width:
                cur = trial
            else:
                lines.append(cur)
                cur = word
        lines.append(cur)
    return lines


def base():
    im = Image.new("RGB", (W, H), BG)
    return im, ImageDraw.Draw(im)


def footer(d):
    d.text((120, H - 78), "ADVANCED AI SOCIETY  /  OPEN VERIFICATION LAB", font=F("monob", 20), fill=MUTED)
    d.text((W - 120, H - 78), "advancedaisociety.org", font=F("mono", 20), fill=MUTED, anchor="ra")


# ---------------------------------------------------------------- scenes
def scene_title(t, dur):
    im, d = base()
    logo = Image.open(ROOT / "assets" / "logo-offwhite.png").convert("RGBA")
    lw = 900
    logo = logo.resize((lw, int(logo.height * lw / logo.width)), Image.LANCZOS)
    im.paste(logo, ((W - lw) // 2, 370), logo)
    d.rectangle([(W - 120) // 2, 480, (W + 120) // 2, 486], fill=LIME)
    lines = ["There is no safe, responsible, or accountable AI", "without verifiable AI."]
    for i, line in enumerate(lines):
        d.text((W // 2, 560 + i * 66), line, font=F("bold", 50), fill=PAPER, anchor="ma")
    d.text((W // 2, 780), "OPEN VERIFICATION LAB   /   DEMO REEL", font=F("monob", 24), fill=LIME, anchor="ma")
    return im


def scene_text(t, dur, kicker, headline, body):
    im, d = base()
    d.rectangle([120, 250, 126, 250 + 44], fill=LIME)
    d.text((146, 256), kicker, font=F("monob", 26), fill=LIME)
    y = 350
    for line in wrap_px(d, headline, F("bold", 68), W - 300):
        d.text((120, y), line, font=F("bold", 68), fill=PAPER)
        y += 88
    y += 40
    for line in wrap_px(d, body, F("sans", 36), W - 400):
        d.text((120, y), line, font=F("sans", 36), fill=MUTED)
        y += 54
    footer(d)
    return im


def scene_card(t, dur, kicker, name, tagline, facts):
    im, d = base()
    keystone = kicker.startswith("KEYSTONE")
    if keystone:
        d.rounded_rectangle([90, 200, W - 90, 850], radius=28, fill=LIME)
        ink, soft = BG, (58, 71, 0)
    else:
        ink, soft = PAPER, MUTED
        d.rectangle([120, 300, 126, 344], fill=LIME)
    x = 170 if keystone else 146
    d.text((x, 306 if not keystone else 290), kicker, font=F("monob", 28), fill=soft if keystone else LIME)
    name_font = F("bold", 150) if keystone else F("monob", 130)
    d.text((x - (0 if keystone else 26), 370), name, font=name_font, fill=ink)
    y = 590
    for line in wrap_px(d, tagline, F("sans", 46), W - 420):
        d.text((x - (0 if keystone else 26), y), line, font=F("sans", 46), fill=ink)
        y += 62
    if facts:
        d.text((x, 770), facts, font=F("monob", 26), fill=soft)
    footer(d)
    return im


HILITE = [
    (re.compile(r"SUCCEEDS|POOL EXHAUSTED|not detected|(?<=L\d )no\b|\bnever(?=\s{2,})|Incomparable"), RED),
    (re.compile(r"refused|REFUSED|detected|DETECTED|blocked|\[PASS\]|ESTABLISHED|(?<=L\d )ok\b|verified Finding L2"), LIME),
    (re.compile(r"UNCHECKED|ASSERTED|verified Finding L1|singletons\s+1"), AMBER),
]

TERM = dict(x=100, y=130, w=W - 200, h=760, bar=54, pad=34, size=25, lh=35)
_term_cache = {}


def load_term(folder, opts):
    key = folder
    if key in _term_cache:
        return _term_cache[key]
    raw = (ROOT / "demos" / folder / "output.txt").read_text().rstrip("\n").split("\n")
    # split into sections at narration lines, optionally keep only some
    sections, cur = [], []
    for line in raw:
        if line.startswith("# ") and cur and any(s.strip() for s in cur):
            sections.append(cur)
            cur = []
        cur.append(line)
    sections.append(cur)
    if "sections" in opts:
        sections = [sections[i] for i in opts["sections"]]
    lines = [l for sec in sections for l in sec]
    while lines and not lines[0].strip():
        lines.pop(0)
    cols = int((TERM["w"] - 2 * TERM["pad"]) / (TERM["size"] * 0.6))
    rows = []  # (kind, text)
    for line in lines:
        kind = "say" if line.startswith("# ") else "cmd" if line.startswith("$ ") else "out"
        if len(line) <= cols:
            rows.append((kind, line))
        elif opts.get("truncate") and kind == "out":
            rows.append((kind, line[: cols - 1] + "…"))
        else:
            indent = len(line) - len(line.lstrip())
            wrapped = textwrap.wrap(line, cols, subsequent_indent=" " * (indent + 9 if kind == "out" else 2))
            rows.extend((kind, w) for w in wrapped)
    _term_cache[key] = rows
    return rows


def draw_row(d, x, y, kind, text):
    mono, monob = F("mono", TERM["size"]), F("monob", TERM["size"])
    if kind == "say":
        d.text((x, y), text, font=mono, fill=MUTED)
        return
    if kind == "cmd":
        d.text((x, y), "$", font=monob, fill=LIME)
        d.text((x + d.textlength("$ ", font=monob), y), text[2:], font=monob, fill=PAPER)
        return
    d.text((x, y), text, font=mono, fill=(200, 197, 192))
    for rx, colour in HILITE:
        for m in rx.finditer(text):
            px = x + d.textlength(text[: m.start()], font=mono)
            d.text((px, y), m.group(0), font=monob, fill=colour)


def scene_term(t, dur, folder, title, caption, opts):
    rows = load_term(folder, opts)
    reveal_for = dur * 0.78
    # each row gets a slot; command rows take a longer slot because they are typed
    weights = [3.0 if k == "cmd" else 1.6 if k == "say" else 1.0 for k, _ in rows]
    total = sum(weights)
    shown, partial, acc = 0, None, 0.0
    for i, w in enumerate(weights):
        slot = w / total * reveal_for
        if t >= acc + slot or (t >= acc and rows[i][0] != "cmd"):
            shown = i + 1
        elif t >= acc:
            frac = (t - acc) / (slot * 0.7)
            partial = (i, min(1.0, frac))
            break
        else:
            break
        acc += slot

    im, d = base()
    x0, y0, w, h = TERM["x"], TERM["y"], TERM["w"], TERM["h"]
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], radius=18, fill=PANEL, outline=LINE, width=2)
    d.rounded_rectangle([x0, y0, x0 + w, y0 + TERM["bar"]], radius=18, fill=(28, 28, 28))
    d.rectangle([x0, y0 + 30, x0 + w, y0 + TERM["bar"]], fill=(28, 28, 28))
    for i, c in enumerate([(80, 78, 74)] * 3):
        d.ellipse([x0 + 24 + i * 26, y0 + 20, x0 + 38 + i * 26, y0 + 34], fill=c)
    d.text((x0 + w // 2, y0 + 15), title, font=F("mono", 22), fill=MUTED, anchor="ma")

    visible = rows[:shown]
    if partial:
        i, frac = partial
        text = rows[i][1]
        visible = visible + [("cmd", text[: max(2, int(len(text) * frac))] + "▌")]
    max_rows = (h - TERM["bar"] - 2 * 24) // TERM["lh"]
    visible = visible[-max_rows:]
    y = y0 + TERM["bar"] + 24
    for kind, text in visible:
        draw_row(d, x0 + TERM["pad"], y, kind, text)
        y += TERM["lh"]

    cy = y0 + h + 34
    d.rectangle([x0, cy + 4, x0 + 6, cy + 40], fill=LIME)
    cap_font = F("sans", 34)
    for i, line in enumerate(wrap_px(d, caption, cap_font, w - 40)[:2]):
        d.text((x0 + 26, cy + i * 44), line, font=cap_font, fill=PAPER)
    return im


_img_cache = {}


def scene_image(t, dur, kicker, path):
    if path not in _img_cache:
        png = ROOT / "video" / "build" / "landscape.png"
        png.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["rsvg-convert", "-h", "2000", str(ROOT / path), "-o", str(png)], check=True)
        _img_cache[path] = Image.open(png).convert("RGB")
    src = _img_cache[path]
    im, d = base()
    # slow push-in from the whole picture
    zoom = 1.0 + 0.06 * (t / dur)
    th = int((H - 40) * zoom)
    tw = int(src.width * th / src.height)
    scaled = src.resize((tw, th), Image.BILINEAR)
    im.paste(scaled, ((W - tw) // 2, (H - th) // 2))
    return im


SCENES = {"title": scene_title, "text": scene_text, "card": scene_card, "term": scene_term, "image": scene_image}
STATIC = {"title", "text", "card"}


def main():
    global FONT_DIR
    ap = argparse.ArgumentParser()
    ap.add_argument("--music", required=True)
    ap.add_argument("--fonts")
    ap.add_argument("--out", default=str(ROOT / "video" / "build" / "aais-demo-reel.mp4"))
    ap.add_argument("--still", type=float, help="write one frame at this second to video/build/still.png and stop")
    args = ap.parse_args()
    FONT_DIR = Path(args.fonts) if args.fonts else None
    total = sum(s[1] for s in STORY)

    def frame_at(sec):
        acc = 0.0
        for scene in STORY:
            kind, dur, *rest = scene
            if sec < acc + dur:
                return kind, sec - acc, dur, rest
            acc += dur
        kind, dur, *rest = STORY[-1]
        return kind, dur, dur, rest

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    if args.still is not None:
        kind, t, dur, rest = frame_at(args.still)
        SCENES[kind](t, dur, *rest).save(out.parent / "still.png")
        print("wrote", out.parent / "still.png")
        return

    fade = 0.35
    cmd = [
        "ffmpeg", "-y", "-loglevel", "error",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-i", args.music,
        "-filter_complex",
        f"[1:a]atrim=0:{total},afade=t=in:d=1.5,afade=t=out:st={total - 4}:d=4,volume=0.85[a]",
        "-map", "0:v", "-map", "[a]",
        "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-t", str(total), str(out),
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    black = Image.new("RGB", (W, H), BG)
    static_cache = {}
    n = int(total * FPS)
    for i in range(n):
        sec = i / FPS
        kind, t, dur, rest = frame_at(sec)
        key = (kind, tuple(map(str, rest)))
        if kind in STATIC:
            if key not in static_cache:
                static_cache.clear()
                static_cache[key] = SCENES[kind](t, dur, *rest)
            im = static_cache[key]
        else:
            im = SCENES[kind](t, dur, *rest)
        edge = min(t, dur - t)
        if edge < fade:
            im = Image.blend(black, im, edge / fade)
        proc.stdin.write(im.tobytes())
        if i % (FPS * 10) == 0:
            print(f"  {sec:5.0f}s / {total:.0f}s", file=sys.stderr)
    proc.stdin.close()
    if proc.wait() != 0:
        sys.exit("ffmpeg failed")
    print("wrote", out, f"({total:.0f}s)")


if __name__ == "__main__":
    main()

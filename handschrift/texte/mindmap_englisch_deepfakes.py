"""Mind map Deepfakes (Englisch, Partner A) in Sangs Handschrift: Mittelkasten + 4 Äste mit Stichpunkten, eine Karo-Seite.
Langfassung: englisch/media-ai-deepfakes-partner-a.md
python3 mindmap_englisch_deepfakes.py AUSGABEPRÄFIX   → PRÄFIX_p1_alpha.npy, dann ../werkzeug/kuli.py
"""
import os
import sys

import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__)) + "/"
sys.path[:0] = [HERE + "../bibliothek"]
import render_text_plus as RP  # noqa: E402  (Ordentlich-Modus, Ä/Ö/Ü, Apostroph)
import render_loesung as R  # noqa: E402

RP.extend()
h = R.Hand(7)
W_PAGE, H_PAGE, GRID0, GRID = R.W_PAGE, R.H_PAGE, R.GRID0, R.GRID
SP = R.SPACE + 3
PAD, LH, IND = 14, GRID, 22

CENTER = ["DEEPFAKES", "deeptomcruise: Miles Fisher + Chris Ume"]
BRANCHES = [
    ("1 Definition", [
        "digitally manipulated videos, images, audio",
        "made with AI (deep learning + fake)",
        "a real person seems to say or do things they never did",
        "the fake part is nearly impossible to detect",
        "example: fake Tom Cruise on TikTok = actor Miles Fisher + AI by Chris Ume",
    ]),
    ("2 Applications", [
        "entertainment: viral TikTok videos for fun, parodies",
        "business: Fisher and Ume started a company",
        "identity rights: a star gives consent, everybody gets paid",
        "creator: technology is „morally neutral“, positive uses outweigh negative",
        "(+) film dubbing, de-ageing actors, satire",
    ]),
    ("3 Problems", [
        "fools millions of people (even Justin Bieber)",
        "in the wrong hands: disastrous consequences",
        "could compromise actors or politicians",
        "election interference, threat to democracy (US Congress hearings)",
        "advancing rapidly: from weeks to 5-6 days per video",
        "ethics: companies decide themselves what is ethical",
        "uncharted territory, nobody has the answers",
        "(+) fake news, fraud, cyberbullying, loss of trust",
    ]),
    ("4 How to spot", [
        "video: „The short answer is not really“",
        "detection tools exist, but technology is catching up",
        "(+) check the source and date",
        "(+) odd blinking, blurry edges, wrong shadows, bad lip-sync",
        "(+) reverse image search, fact-checking sites",
        "(+) be sceptical if a video is shocking",
    ]),
]

canvas = np.zeros((H_PAGE, W_PAGE), np.float32)
img = Image.new("L", (W_PAGE, H_PAGE), 0)
draw = ImageDraw.Draw(img)


def line(x0, y0, x1, y1, w=2):
    draw.line([(x0, y0), (x1, y1)], fill=255, width=w)


def rect(x0, y0, x1, y1):
    for a, b, c, d in ((x0, y0, x1, y0), (x1, y0, x1, y1), (x1, y1, x0, y1), (x0, y1, x0, y0)):
        line(a, b, c, d)


def words(text):
    return [h.run(w) for w in text.split(" ") if w]


def wrap_bullet(text, width):
    """Zeilen als Liste von [(parts, wd, dx)]; Folgezeilen eingerückt."""
    lines, cur, x = [], [], IND
    for parts, wd in words(text):
        if cur and x + wd > width:
            lines.append(cur)
            cur, x = [], IND
        cur.append((parts, wd, x))
        x += wd + SP
    if cur:
        lines.append(cur)
    return lines


def write(text, x, yb):
    parts, wd = h.run(text)
    R.paste(canvas, parts, x, yb)
    return wd


def branch_height(title, items, width):
    n = 1 + sum(len(wrap_bullet(t, width - 2 * PAD)) for t in items)
    return n * LH + 2 * PAD + 8


def branch(title, items, x0, y0, x1):
    width = x1 - x0
    hgt = branch_height(title, items, width)
    rect(x0, y0, x1, y0 + hgt)
    yb = y0 + PAD + 22
    wd = write(title, x0 + PAD, yb)
    line(x0 + PAD - 2, yb + 7, x0 + PAD + wd + 4, yb + 7)
    yb += LH + 8
    for t in items:
        dash, _ = h.run("-")
        R.paste(canvas, dash, x0 + PAD, yb)
        for k, ln in enumerate(wrap_bullet(t, width - 2 * PAD)):
            for parts, wd2, dx in ln:
                R.paste(canvas, parts, x0 + PAD + dx, yb)
            yb += LH
    return y0 + hgt


# Kopf
write("Englisch", 50, GRID0 + GRID)
d = "30.11.26"
write(d, 1360 - h.run(d)[1], GRID0 + GRID)
title = "Deepfakes: Mind map (Partner A, TODAY video)"
wd = write(title, 50, GRID0 + 3 * GRID)
line(48, GRID0 + 3 * GRID + 7, 54 + wd, GRID0 + 3 * GRID + 7)
write("(+) = not in the video, extra information for 2b", 50, GRID0 + 4 * GRID + 10)

# Layout
LX0, LX1, RX0, RX1 = 40, 690, 724, 1374
top = GRID0 + 6 * GRID
hA = branch_height(*BRANCHES[0], LX1 - LX0)
hB = branch_height(*BRANCHES[1], RX1 - RX0)
row1 = max(hA, hB)
# Mitte
cw = max(h.run(CENTER[0])[1], h.run(CENTER[1])[1]) + 60
cy0 = top + row1 + 50
cx0, cx1 = W_PAGE // 2 - cw // 2, W_PAGE // 2 + cw // 2
cy1 = cy0 + 2 * LH + 30
rect(cx0, cy0, cx1, cy1)
rect(cx0 + 5, cy0 + 5, cx1 - 5, cy1 - 5)
for k, t in enumerate(CENTER):
    w_ = h.run(t)[1]
    write(t, W_PAGE // 2 - w_ // 2, cy0 + 40 + k * LH)
row2 = cy1 + 50

bA = branch(*BRANCHES[0], LX0, top, LX1)
bB = branch(*BRANCHES[1], RX0, top, RX1)
bC = branch(*BRANCHES[2], LX0, row2, LX1)
bD = branch(*BRANCHES[3], RX0, row2, RX1)

# Äste von der Mitte zu den Kästen
line(cx0, cy0, (LX0 + LX1) // 2, bA)
line(cx1, cy0, (RX0 + RX1) // 2, bB)
line(cx0, cy1, (LX0 + LX1) // 2, row2)
line(cx1, cy1, (RX0 + RX1) // 2, row2)

if max(bC, bD) > H_PAGE - 30:
    sys.exit(f"passt nicht auf eine Seite: {max(bC, bD)}")

out = sys.argv[1]
c = np.maximum(canvas, np.asarray(img, np.float32) / 255)
np.save(f"{out}_p1_alpha.npy", c)
bg = np.full((H_PAGE, W_PAGE, 3), 255, np.uint8)
for i in range(0, (W_PAGE - GRID0) // GRID + 1):
    bg[:, GRID0 + i * GRID] = 205
for i in range(0, (H_PAGE - GRID0) // GRID + 1):
    bg[GRID0 + i * GRID, :] = 205
ink = np.clip(c, 0, 1)[..., None]
Image.fromarray((bg * (1 - ink) + np.array([18, 18, 23]) * ink).astype(np.uint8)).save(f"{out}_p1.png")
print("1 Seite, unten bei", max(bC, bD))

#!/usr/bin/env python3
"""Amber rack-room pixel banner for Awesome Craft AWS. Original scene, no brand marks."""
from pathlib import Path

P = 8
W = 100
H = 34  # 800x272
out = []


def r(x, y, w, h, c, cls=None, extra=""):
    a = f' class="{cls}"' if cls else ""
    out.append(
        f'<rect x="{x*P}" y="{y*P}" width="{w*P}" height="{h*P}" fill="{c}"{a}{extra}/>'
    )


F = {
    "A": ["010", "101", "111", "101", "101"],
    "C": ["011", "100", "100", "100", "011"],
    "F": ["111", "100", "110", "100", "100"],
    "G": ["011", "100", "101", "101", "011"],
    "P": ["110", "101", "110", "100", "100"],
    "R": ["110", "101", "110", "101", "101"],
    "S": ["011", "100", "010", "001", "110"],
    "T": ["111", "010", "010", "010", "010"],
    "W": ["101", "101", "101", "111", "101"],
    " ": ["000", "000", "000", "000", "000"],
}

style = """
<style>
.tw{animation:tw 2.4s steps(2) infinite}
@keyframes tw{0%,100%{opacity:1}50%{opacity:.15}}
.blink{animation:tw 1s steps(1) infinite}
.glow{animation:glow 1.6s steps(3) infinite}
.glow2{animation:glow 1.8s steps(3) infinite .5s}
.glow3{animation:glow 2s steps(3) infinite 1s}
@keyframes glow{0%,100%{opacity:.35}50%{opacity:1}}
.led{animation:led 1.2s steps(2) infinite}
.led2{animation:led 1.6s steps(2) infinite .4s}
.led3{animation:led 2s steps(2) infinite .8s}
@keyframes led{0%,100%{opacity:1}50%{opacity:.2}}
.sweep{animation:sweep 2.8s steps(4) infinite}
@keyframes sweep{0%,100%{opacity:.25}50%{opacity:1}}
</style>
"""


def glyph(ch, x, y, col="#f4e6d0"):
    rows = F[ch]
    for dy, row in enumerate(rows):
        for dx, bit in enumerate(row):
            if bit == "1":
                r(x + dx, y + dy, 1, 1, col)


# Warm machine-room dusk, no brand marks
sky = ["#141018", "#1c1418", "#26181c", "#321c1c", "#3e2420", "#4a2c22", "#5a3424"]
for i, c in enumerate(sky):
    r(0, i * 4, W, 4, c)
r(0, 22, W, 2, "#c4844a")
r(0, 24, W, 2, "#8a4a38")
r(0, 26, W, 8, "#121018")
r(0, 26, W, 1, "#3a2a28")

title = "CRAFT AWS"
tx, ty = 30, 2
for i, ch in enumerate(title):
    glyph(ch, tx + i * 4, ty, "#f4e6d0")

# Distant rack silhouettes
for i, x in enumerate(range(6, 96, 6)):
    h = 3 + (i * 2) % 5
    r(x, 22 - h, 4, h, "#1a1418")
    if i % 2 == 0:
        r(x + 1, 22 - h + 1, 1, 1, "#e08a4a", "led")
    if i % 3 == 0:
        r(x + 2, 22 - 2, 1, 1, "#7ec8c4", "led2")

# Workbench
r(2, 26, 96, 2, "#3a2e2a")
r(2, 28, 96, 5, "#161218")
r(2, 28, 96, 1, "#6a5040")

# Left: server racks on the bench
r(6, 13, 24, 13, "#141018")
r(6, 13, 24, 1, "#e08a4a")
for colx, delay in ((8, "led"), (16, "led2"), (22, "led3")):
    r(colx, 16, 5, 8, "#1c1824")
    r(colx + 1, 17, 3, 1, "#e08a4a", delay)
    r(colx + 1, 19, 3, 1, "#7ec8c4", "glow")
    r(colx + 1, 21, 3, 1, "#c4844a", "glow2")

# Centre: stacked infrastructure blocks
r(34, 13, 32, 13, "#141018")
r(34, 13, 32, 1, "#c4844a")
r(36, 16, 28, 3, "#1c1824")
r(37, 17, 10, 1, "#e08a4a", "sweep")
r(48, 17, 14, 1, "#7ec8c4", "led")
r(36, 20, 20, 3, "#1c1824")
r(37, 21, 8, 1, "#c4844a", "glow")
r(46, 21, 8, 1, "#e0b070", "glow2")
r(36, 24, 12, 1, "#3dbea0", "led3")

# Right: a cost ledger and a key bench
r(70, 13, 24, 13, "#141018")
r(70, 13, 24, 1, "#7ec8c4")
r(72, 16, 20, 8, "#0e0c14")
r(74, 18, 3, 4, "#e08a4a", "glow")
r(78, 19, 3, 3, "#c4844a", "glow2")
r(82, 17, 3, 5, "#7ec8c4", "led")
r(86, 20, 4, 2, "#e0b070", "sweep")
r(74, 23, 8, 1, "#3dbea0", "led2")

# Ceiling ticks
for i, x in enumerate(range(4, 96, 6)):
    cls = ["led", "led2", "led3"][i % 3]
    col = ["#e08a4a", "#7ec8c4", "#e0b070", "#c4844a"][i % 4]
    r(x, 8, 1, 1, col, cls)

out.append(
    f'<text x="{8}" y="{H*P-8}" font-family="monospace" font-size="12" fill="#d8c4b4">'
    f"&gt; open tools, the cloud services are not"
    f'<tspan class="blink">_</tspan></text>'
)

svg = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W*P} {H*P}" '
    f'width="{W*P}" height="{H*P}" shape-rendering="crispEdges">'
    + style
    + "".join(out)
    + "</svg>"
)
dest = Path(__file__).resolve().parent / "assets" / "craft-aws.svg"
dest.write_text(svg)
print(f"wrote {dest} ({dest.stat().st_size} bytes)")

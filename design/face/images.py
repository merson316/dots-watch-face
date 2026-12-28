"""Everything drawn as an image: dot fonts, columns, rows and the moon."""

import cairosvg
import os
from L import D as DG, moon, path

DESIGN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.path.dirname(DESIGN) + "/watchface/src/main/res"
for d in ("drawable-nodpi", "font", "raw", "values", "xml"):
    os.makedirs(f"{RES}/{d}", exist_ok=True)
MADE = set()  # images written in this run; older ones are deleted at the end


def png(name, w, h, inner, scale=1):
    MADE.add(name)
    cairosvg.svg2png(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" fill="none" stroke-linecap="round">{inner}</svg>'.encode(),
        write_to=f"{RES}/drawable-nodpi/{name}.png",
        scale=scale,
    )


# ---------- glyphs
G = {k: DG[k].split() for k in "0123456789"}
rows = dict(
    A="01110 10001 10001 11111 10001 10001 10001",
    B="11110 10001 10001 11110 10001 10001 11110",
    C="01110 10001 10000 10000 10000 10001 01110",
    D="11110 10001 10001 10001 10001 10001 11110",
    E="11111 10000 10000 11110 10000 10000 11111",
    F="11111 10000 10000 11110 10000 10000 10000",
    G="01110 10001 10000 10111 10001 10001 01110",
    H="10001 10001 10001 11111 10001 10001 10001",
    I="111 010 010 010 010 010 111",
    J="00111 00010 00010 00010 00010 10010 01100",
    K="10001 10010 10100 11000 10100 10010 10001",
    L="10000 10000 10000 10000 10000 10000 11111",
    M="10001 11011 10101 10101 10001 10001 10001",
    N="10001 11001 10101 10011 10001 10001 10001",
    O="01110 10001 10001 10001 10001 10001 01110",
    P="11110 10001 10001 11110 10000 10000 10000",
    Q="01110 10001 10001 10001 10101 10010 01101",
    R="11110 10001 10001 11110 10100 10010 10001",
    S="01111 10000 10000 01110 00001 00001 11110",
    T="11111 00100 00100 00100 00100 00100 00100",
    U="10001 10001 10001 10001 10001 10001 01110",
    V="10001 10001 10001 10001 10001 01010 00100",
    W="10001 10001 10001 10101 10101 11011 10001",
    X="10001 10001 01010 00100 01010 10001 10001",
    Y="10001 10001 01010 00100 00100 00100 00100",
    Z="11111 00001 00010 00100 01000 10000 11111",
)
G.update({k: v.split() for k, v in rows.items()})
G.update(
    {
        "-": "000 000 000 111 000 000 000".split(),
        ".": "0 0 0 0 0 0 1".split(),
        ",": "00 00 00 00 01 01 10".split(),
        ":": "0 0 1 0 1 0 0".split(),
        "%": "11001 11001 00010 00100 01000 10011 10011".split(),
        "°": "11 11 00 00 00 00 00".split(),
        "/": "00001 00001 00010 00100 01000 10000 10000".split(),
        "+": "00000 00100 00100 11111 00100 00100 00000".split(),
    }
)
G[" "] = ["00"] * 7
RN = {" ": "space", "-": "dash", ".": "dot", ",": "comma", ":": "colon", "%": "pct", "°": "deg", "/": "slash", "+": "plus"}


def glyph(prefix, ch, p, h, d, col):
    g = G[ch]
    w = (len(g[0]) + 1) * p
    y0 = (h - 6 * p) / 2
    n = f"{prefix}_{RN.get(ch, ch.lower())}"
    png(n, w, h, path([(p + c * p, y0 + r * p) for r, l in enumerate(g) for c, b in enumerate(l) if b == "1"], col, d))
    return n, w


fonts = []


def bfont(name, chars, p, h, d, col):
    s = f'    <BitmapFont name="{name}">\n'
    for ch in chars:
        n, w = glyph(name, ch, p, h, d, col)
        s += f'      <Character name="{ch}" resource="{n}" width="{w}" height="{h}"/>\n'
    fonts.append(s + "    </BitmapFont>\n")


bfont("time", "0123456789:", 13, 92, 11, "#F4F4F4")
bfont("time_dim", "0123456789:", 13, 92, 7, "#C4C4C4")
bfont("big", "".join(G), 12, 84, 10.5, "#FFFFFF")
bfont("giant", "0123456789", 21, 148, 18, "#F4F4F4")
bfont("giant_dim", "0123456789", 21, 148, 10, "#C4C4C4")


# Ring redraws every second, and dashed lines are costly to draw. So awake, the panel uses images: a column of 1 to 8 dots (pitch 11, lowest
# dot 6 from the bottom), and rows of dots (pitch 16 or 22). White, coloured with a tint. Always-on draws once a minute and keeps the dashes.
def nfont(name, n, w, h, at, d):
    f = f'    <BitmapFont name="{name}">\n'
    for i in range(1, n + 1):
        png(f"{name}_{i}", w(i), h, path([at(j) for j in range(i)], "#FFFFFF", d))
        f += f'      <Character name="{i}" resource="{name}_{i}" width="{w(i)}" height="{h}"/>\n'
    fonts.append(f + "    </BitmapFont>\n")


nfont("bar", 8, lambda i: 12, 90, lambda j: (6, 84 - 11 * j), 9)
nfont("row16", 8, lambda i: 16 * i, 16, lambda j: (8 + 16 * j, 8), 12)
nfont("row22", 6, lambda i: 22 * i, 22, lambda j: (11 + 22 * j, 11), 15)
png("track", 12, 90, path([(6, 84 - 11 * j) for j in range(8)], "#333333", 8))


for nm, on, of, d in (("moon", "#F4F4F4", "#4A4A4A", 9.5), ("moon_dim", "#8A8A8A", "#2C2C2C", 5.9)):
    s = f'    <BitmapFont name="{nm}">\n'
    for i in range(29):
        l, k = moon(i, 50, 50)
        png(f"{nm}_{i}", 100, 100, path(l, on, d) + path(k, of, d))
        s += f'      <{"Character" if i < 10 else "Word"} name="{i}" resource="{nm}_{i}" width="100" height="100"/>\n'
    fonts.append(s + "    </BitmapFont>\n")

"""Everything drawn as an image: dot fonts, columns, rows, moon and the Matrix background."""

import cairosvg
import math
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
# 3 x 5 letters for Matrix, on its grid of 10 px, and at half size
G5 = {
    k: v.split()
    for k, v in {
        "0": "111 101 101 101 111",
        "1": "010 110 010 010 111",
        "2": "111 001 111 100 111",
        "3": "111 001 111 001 111",
        "4": "101 101 111 001 001",
        "5": "111 100 111 001 111",
        "6": "111 100 111 101 111",
        "7": "111 001 001 010 010",
        "8": "111 101 111 101 111",
        "9": "111 101 111 001 111",
        " ": "00 00 00 00 00",
        ":": "0 1 0 1 0",
        ".": "0 0 0 0 1",
        ",": "00 00 00 01 10",
        "-": "000 000 111 000 000",
        "%": "101 001 010 100 101",
        "°": "11 11 00 00 00",
        "/": "001 001 010 100 100",
        "+": "000 010 111 010 000",
        "A": "010 101 111 101 101",
        "B": "110 101 110 101 110",
        "C": "011 100 100 100 011",
        "D": "110 101 101 101 110",
        "E": "111 100 110 100 111",
        "F": "111 100 110 100 100",
        "G": "011 100 101 101 011",
        "H": "101 101 111 101 101",
        "I": "111 010 010 010 111",
        "J": "001 001 001 101 010",
        "K": "101 101 110 101 101",
        "L": "100 100 100 100 111",
        "M": "101 111 111 101 101",
        "N": "110 101 101 101 101",
        "O": "010 101 101 101 010",
        "P": "110 101 110 100 100",
        "Q": "010 101 101 110 011",
        "R": "110 101 110 101 101",
        "S": "011 100 010 001 110",
        "T": "111 010 010 010 010",
        "U": "101 101 101 101 111",
        "V": "101 101 101 101 010",
        "W": "101 101 111 111 101",
        "X": "101 101 010 101 101",
        "Y": "101 101 010 010 010",
        "Z": "111 001 010 100 111",
    }.items()
}


def bfont5(name, chars, p, d, col):
    s = f'    <BitmapFont name="{name}">\n'
    h = 6 * p
    for ch in chars:
        g = G5[ch]
        w = (len(g[0]) + 1) * p
        n = f"{name}_{RN.get(ch, ch.lower())}"
        png(n, w, h, path([(p + c * p, p + q * p) for q, l in enumerate(g) for c, b in enumerate(l) if b == "1"], col, d))
        s += f'      <Character name="{ch}" resource="{n}" width="{w}" height="{h}"/>\n'
    fonts.append(s + "    </BitmapFont>\n")


DAYCH = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"  # all letters: the day may come in the watch's language
bfont5("mid", "".join(G5), 10, 8.5, "#F4F4F4")
bfont5("mid_dim", DAYCH, 10, 5, "#8A8A8A")
bfont5("half", "".join(G5), 5, 4.6, "#F4F4F4")
bfont("mtime", "0123456789:", 10, 80, 9, "#FFFFFF")
bfont("mtime_dim", "0123456789:", 10, 80, 6.5, "#C4C4C4")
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


# Matrix's unlit dots, left out where text or half-size dots go
def mhole(x, y):
    return (
        (200 < y < 236 and abs(x - 228) < 95)
        or (292 < y < 324 and any(abs(x - m) < 54 for m in (128, 247, 355)))
        or (244 < y < 292 and any(abs(x - m) < 54 for m in (247, 355)))
    )


png(
    "matrix_bg",
    456,
    456,
    path(
        [
            (8 + c * 10, 8 + q * 10)
            for c in range(45)
            for q in range(45)
            if math.hypot(c * 10 - 220, q * 10 - 220) < 221 and not mhole(8 + c * 10, 8 + q * 10)
        ],
        "#222222",
        6.5,
    ),
)
for nm, on, of, d in (("moon", "#F4F4F4", "#4A4A4A", 9.5), ("moon_dim", "#8A8A8A", "#2C2C2C", 5.9)):
    s = f'    <BitmapFont name="{nm}">\n'
    for i in range(29):
        l, k = moon(i, 50, 50)
        png(f"{nm}_{i}", 100, 100, path(l, on, d) + path(k, of, d))
        s += f'      <{"Character" if i < 10 else "Word"} name="{i}" resource="{nm}_{i}" width="100" height="100"/>\n'
    fonts.append(s + "    </BitmapFont>\n")

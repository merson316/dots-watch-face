"""The eight complication slots, and how each layout draws them."""

from .kit import A0, A1, A2, A3, B_, GY, HIDE, M_, WH, btext, cond, darc, dline, draw, grp, lst, oval, text, tmpl, tr

# ---------- complications
TX, TI, IC = "[COMPLICATION.TEXT]", "[COMPLICATION.TITLE]", "[COMPLICATION.MONOCHROMATIC_IMAGE]"
VAL = {
    "SHORT_TEXT": TX,
    "RANGED_VALUE": f"{TX} != null ? {TX} : round([COMPLICATION.RANGED_VALUE_VALUE])",
    "GOAL_PROGRESS": f"{TX} != null ? {TX} : round([COMPLICATION.GOAL_PROGRESS_VALUE])",
}
RV, RA, RB = "[COMPLICATION.RANGED_VALUE_VALUE]", "[COMPLICATION.RANGED_VALUE_MIN]", "[COMPLICATION.RANGED_VALUE_MAX]"
GV, GT = "[COMPLICATION.GOAL_PROGRESS_VALUE]", "[COMPLICATION.GOAL_PROGRESS_TARGET_VALUE]"
FR = {"RANGED_VALUE": f"(clamp({RV}, {RA}, {RB}) - {RA}) / ({RB} - {RA})", "GOAL_PROGRESS": f"clamp({GV}, 0, {GT}) / {GT}"}


def img(x, y, s, tint, res=IC):
    return f'<PartImage x="{x}" y="{y}" width="{s}" height="{s}"{f" tintColor={chr(34)}{tint}{chr(34)}" if tint else ""}><Image resource="{res}"/></PartImage>'


S = lambda e: tmpl("%s", e)
# Steps come as text, and the watch has sent "6482", "6,482" and "6 482" (with one of several kinds of space). The separator is left out:
# five characters with one in second place, or six with one in third place. The rest must look like three digits: "6 May", "3 / 5" and
# "1, 23" stay as they are.
SEPS = ", \u00a0\u202f\u2009"


def among_(e, i, cs):
    return "(" + " || ".join(f'subText({e}, {i}, {i + 1}) == "{c}"' for c in cs) + ")"


def sep(e, n):
    return f'textLength({e}) == {n + 4} && {among_(e, n, SEPS)} && {among_(e, n + 3, "0123456789")} && {among_(e, n + 2, "0123456789")} && subText({e}, {n + 1}, {n + 2}) != " " && subText({e}, {n + 1}, {n + 2}) != "-"'  # separator after n digits


def ex(t_):
    return TX if VAL[t_] == TX else f"({VAL[t_]})"


def SV(t_):  # a slot's value without the separator
    if t_ == "RANGED_VALUE" or VAL[t_] != TX:
        return S(VAL[t_])  # steps do not come as this type, and a plain number has no separator
    e = ex(t_)
    return tmpl(
        "%s%s",
        f"({sep(e, 1)}) ? subText({e}, 0, 1) : (({sep(e, 2)}) ? subText({e}, 0, 2) : {e})",
        f'({sep(e, 1)}) ? subText({e}, 2, 5) : (({sep(e, 2)}) ? subText({e}, 3, 6) : "")',
    )


def upto(t_, n):  # is the value at most n characters long, without the separator?
    e = ex(t_)
    if t_ == "RANGED_VALUE" or VAL[t_] != TX or n not in (4, 5):
        return f"textLength({e}) <= {n}"
    return f"textLength({e}) <= {n} || ({sep(e, n - 3)})"


# Goal reached: the watch's own goal, or 10,000 when it does not share one, told by the length: five digits or more.
GOAL = f"([STEP_GOAL] > 0 && [STEP_PERCENT] >= 100) || ([STEP_GOAL] <= 0 && (textLength({TX}) >= 6 || (textLength({TX}) == 5 && !{among_(TX, 1, SEPS + '.')})))"


def crow(t_, w, split, col, word, hit=None, zv=27, zl=22):  # value + label row, h 36
    row_ = lambda n, lab, c=col: grp(n, 0, 0, w, 36, text(0, 0, split - 10, 36, zv, B_, c, "END", SV(t_), True) + lab)
    words = lambda n, b, c=col: row_(n, text(split, 0, w - split, 36, zl, M_, GY, "START", b, True, True), c)
    named = cond([(hit, words("vg", word, A0))], words("vw", word)) if hit else words("vw", word)
    # A Pixel Watch sends steps and heart rate with an icon and no title. The face can't see which app fills a slot, so "Row labels" decides.
    icon_ = grp(
        "labels", 0, 0, w, 36, lst("labels", [("words", grp("named", 0, 0, w, 36, named)), ("icons", row_("vi", img(split, 7, 22, GY)))])
    )
    return cond(
        [(f"{TI} != null", words("vt", S(TI)))], cond([(f"{IC} != null", icon_)], text(6, 0, w - 6, 36, zv, B_, col, "START", SV(t_), True))
    )


def label(x, y, w, h, z, al, word, s=24):  # title, else the word for the default app, else the app's icon
    ix = x if al == "START" else x + (w - s) // 2
    im = img(ix, y + 2, s, GY)
    t = lambda b: text(x, y, w, h, z, M_, GY, al, b, True, True)
    named = grp("labels", 0, 0, x + w, y + h, lst("labels", [("words", t(word)), ("icons", im)])) if word else im
    return cond([(f"{TI} != null", t(S(TI)))], cond([(f"{IC} != null", named)]))


def hitcol(hit, f, c):  # the accent at the goal, but only where the row says "steps": the face can't tell which app is in the slot
    return (
        cond(
            [
                (
                    f"{TI} == null && {IC} != null && ({hit})",
                    grp("labels_hit", 0, 0, 456, 456, lst("labels", [("words", f(A0)), ("icons", f(c))])),
                )
            ],
            f(c),
        )
        if hit
        else f(c)
    )


def goal_(t_):
    return GOAL if t_ == "SHORT_TEXT" else "[STEP_GOAL] > 0 && [STEP_PERCENT] >= 100"


def stack(t_, w, h, x, y, word, hit=None):  # Giant: value above label
    return grp(
        "stack",
        0,
        0,
        w,
        h,
        hitcol(hit, lambda c: text(x, y, w - x, 36, 27, B_, c, "START", SV(t_), True), WH) + label(x, y + 31, w - x, 27, 21, "START", word),
    )


def mdots(
    t_, w, h, cx, y, fam, most, size, word, col, ly, hit=None
):  # Matrix: value in dots, or in letters when it is too long, above a label
    bw = 2 * min(cx, w - cx)
    tw = min(bw, 108)  # letters: no wider than the hole for the label, so that slots 1 and 3 stay apart
    val = lambda c: cond(
        [(upto(t_, most), btext(cx - bw // 2, y, bw, size, size, fam, SV(t_), c, True))],
        text(cx - tw // 2, y + (size - 36) // 2, tw, 36, 26, B_, c, "CENTER", SV(t_), True, minsize=16),
    )
    return grp("mdots", 0, 0, w, h, hitcol(hit, val, col) + label(cx - 50, ly, 100, 28, 20, "CENTER", word))


NUM = {"RANGED_VALUE": "round([COMPLICATION.RANGED_VALUE_VALUE])", "GOAL_PROGRESS": "round([COMPLICATION.GOAL_PROGRESS_VALUE])"}


def texted(
    i, t_, w, h, bodies
):  # the app's text, or its number when it sends none. One check around it all keeps the expressions short (faster to load).
    if t_ not in NUM or i == 2:
        return bodies(t_)
    old = VAL[t_]
    VAL[t_] = TX
    a = bodies(t_)
    VAL[t_] = NUM[t_]
    b = bodies(t_)
    VAL[t_] = old
    return grp("has_text", 0, 0, w, h, cond([(f"{TX} != null", a)], b))


def slot(i, name, x, y, w, h, bound, types, dflt, bodies):
    dp = f'<DefaultProviderPolicy defaultSystemProvider="{dflt[0]}" defaultSystemProviderType="{dflt[1]}"/>'
    return (
        f'<ComplicationSlot slotId="{i}" name="{name}" displayName="slot_{name}" x="{x}" y="{y}" width="{w}" height="{h}" supportedTypes="{" ".join(types)} EMPTY">{dp}{bound}{HIDE}'
        + "".join(f'<Complication type="{t_}">{texted(i, t_, w, h, bodies)}</Complication>' for t_ in types)
        + "</ComplicationSlot>"
    )


TXT = ["SHORT_TEXT", "RANGED_VALUE", "GOAL_PROGRESS"]
IMG = ["MONOCHROMATIC_IMAGE", "SMALL_IMAGE"]


def imgbody(t_, x, y, s, tint):
    return img(x, y, s, tint) if t_ == "MONOCHROMATIC_IMAGE" else img(x, y, s, "", "[COMPLICATION.SMALL_IMAGE]")


def layouts(r_=None, m=None, w=144, h=124, **more):
    return grp("by_layout", 0, 0, w, h, lst("layout", [(k, b) for k, b in (("ring", r_), ("modules", m), *more.items()) if b]))


def s1(t_):  # 144 x 124, centre x 72
    disc = draw(oval(72, 66, 58, A2), 0, 0, 144, 124)
    if t_ in IMG:
        return layouts(
            grp("if_panel", 0, 0, 144, 124, lst("panel", [("complication", grp("big_i", 0, 0, 144, 124, imgbody(t_, 42, 20, 60, A0)))])),
            grp("disc", 0, 0, 144, 124, disc + imgbody(t_, 46, 40, 52, A3)),
            matrix=grp("mx_i", 0, 0, 144, 124, imgbody(t_, 50, 30, 48, A0)),
        )
    ln = lambda n: upto(t_, n)
    num = cond(
        [
            (ln(2), btext(0, 0, 144, 84, 84, "big", SV(t_), A0, True)),
            (ln(3), btext(0, 14, 144, 56, 56, "big", SV(t_), A0, True)),
            (ln(5), btext(0, 24, 144, 32, 32, "big", SV(t_), A0, True)),
        ],
        text(4, 18, 136, 48, 36, B_, A0, "CENTER", SV(t_), True),
    )
    lab = cond([(f"{TI} != null", text(0, 88, 144, 34, 24, M_, GY, "CENTER", S(TI), True, True)), (f"{IC} != null", img(58, 94, 26, GY))])
    mod = cond(
        [
            (f"{IC} != null", grp("d_i", 0, 0, 144, 124, img(56, 20, 32, A3) + text(22, 58, 100, 42, 32, B_, A3, "CENTER", SV(t_), True))),
            (
                f"{TI} != null",
                grp(
                    "d_t",
                    0,
                    0,
                    144,
                    124,
                    text(22, 28, 100, 42, 32, B_, A3, "CENTER", SV(t_), True)
                    + text(26, 70, 92, 28, 20, M_, A3, "CENTER", S(TI), True, True),
                ),
            ),
        ],
        text(18, 44, 108, 44, 32, B_, A3, "CENTER", SV(t_), True),
    )
    return layouts(
        grp("if_panel", 0, 0, 144, 124, lst("panel", [("complication", grp("big_n", 0, 5, 144, 119, num + lab))])),
        grp("disc", 0, 0, 144, 124, disc + mod),
        matrix=mdots(t_, 144, 124, 74, 24, "mid", 3, 60, "bpm", A0, 82),
    )


def circ(t_, word=None):  # 100 x 100
    side = (
        dict(giant=stack(t_, 100, 100, 19, 10, word, goal_(t_) if t_ in TXT else None))
        if word and t_ in TXT
        else dict(giant=imgbody(t_, 19, 18, 40, WH))
        if word
        else {}
    )
    side["matrix"] = (
        grp("mx_ci", 0, 0, 100, 100, imgbody(t_, 30, 18, 40, WH))
        if t_ in IMG
        else mdots(t_, 100, 100, 50, 23, "half", 5, 30, word, WH, 66, goal_(t_) if word else None)
    )
    disc = draw(oval(50, 50, 50, "#1E1E20"), 0, 0, 100, 100)
    if t_ in IMG:
        return layouts(w=100, h=100, m=grp("c_i", 0, 0, 100, 100, disc + imgbody(t_, 26, 26, 48, WH)), **side)
    if t_ == "SHORT_TEXT":
        b = cond(
            [
                (
                    f"{TI} != null",
                    grp(
                        "c_t",
                        0,
                        0,
                        100,
                        100,
                        text(6, 18, 88, 36, 26, B_, WH, "CENTER", SV(t_), True, minsize=16)
                        + text(10, 50, 80, 28, 20, M_, "#B4B4B8", "CENTER", S(TI), True, True, 16),
                    ),
                ),
                (
                    f"{IC} != null",
                    grp(
                        "c_ic",
                        0,
                        0,
                        100,
                        100,
                        img(37, 16, 26, "#B4B4B8") + text(6, 42, 88, 38, 26, B_, WH, "CENTER", SV(t_), True, minsize=16),
                    ),
                ),
            ],
            text(6, 31, 88, 38, 26, B_, WH, "CENTER", SV(t_), True, minsize=16),
        )
        return layouts(w=100, h=100, m=grp("c_s", 0, 0, 100, 100, disc + b), **side)
    rg = draw(darc(50, 50, 42, 20, 359, 7, "#4B4B4E"), 0, 0, 100, 100) + draw(
        darc(50, 50, 42, 20, 1, 7, WH, tr("endAngle", f"1 + 18 * (clamp(round({FR[t_]} * 20), 1, 20) - 1)")), 0, 0, 100, 100
    )
    return layouts(
        w=100, h=100, m=grp("c_r", 0, 0, 100, 100, disc + rg + text(15, 33, 70, 34, 22, B_, WH, "CENTER", SV(t_), True, minsize=16)), **side
    )


def bottom(
    t_,
):  # 248 x 72 at 104,350. Modules draws in the top 54; Ring draws the gauge 18 lower, halfway between the rows and the seconds ring
    v = VAL[t_]
    pill = draw(
        '<RoundRectangle x="0" y="0" width="248" height="54" cornerRadiusX="27" cornerRadiusY="27"><Fill color="#1E1E20"/></RoundRectangle>',
        0,
        0,
        248,
        54,
    )
    if t_ == "SHORT_TEXT":
        row = lambda c: cond(
            [
                (
                    f"{TI} != null",
                    grp(
                        "b_t",
                        0,
                        0,
                        248,
                        54,
                        text(20, 9, 112, 36, 26, B_, c, "END", S(v), True) + text(142, 9, 92, 36, 22, M_, GY, "START", S(TI), True, True),
                    ),
                ),
                (f"{IC} != null", grp("b_i", 0, 0, 248, 54, text(20, 9, 112, 36, 26, B_, c, "END", S(v), True) + img(142, 15, 24, GY))),
            ],
            text(20, 9, 208, 36, 26, B_, c, "CENTER", S(v), True),
        )
        return layouts(
            w=248,
            h=72,
            hourly=grp("b_h", 0, 8, 248, 54, row(WH)),
            matrix=grp("b_x", 0, 8, 248, 54, row(WH)),
            r_=grp("b_r", 0, 8, 248, 54, row(WH)),
            m=grp("b_m", 0, 0, 248, 54, pill + row(WH)),
        )
    n = f"(clamp(round({FR[t_]} * 10), 1, 10) - 1)"
    # The battery sends plain "84". Add the sign to a bare whole number on a 0-100 scale that is close to the
    # battery level: the two can update at different moments.
    B = "[BATTERY_PERCENT]"
    batt = f"{RA} == 0 && {RB} == 100 && {RV} - {B} <= 5 && {B} - {RV} <= 5 && {TX} != null"
    bare = f"{batt} && textLength({TX}) == ({RV} >= 100 ? 3 : ({RV} >= 10 ? 2 : 1))"
    LOW = f"{B} <= 15 && ![BATTERY_CHARGING_STATUS]"  # when battery saver turns on by itself; a face can't detect the saver

    def val(x, y, w, h, z, f_, c, al, word):  # when the battery is low, the number takes the accent colour, and says so where there is room
        plain = text(x, y, w, h, z, f_, c, al, S(v), True)
        if t_ != "RANGED_VALUE":
            return plain
        # Nested, not a flat list: when an earlier case stops being true, Wear OS shows the default, not a later case that is still true.
        lo = lambda fmt: cond(
            [(LOW, text(x, y, w, h, z, f_, A0, al, tmpl(fmt + word, TX), True))], text(x, y, w, h, z, f_, c, al, tmpl(fmt, TX), True)
        )
        norm = cond([(bare, lo("%s%%"))], lo("%s"))
        if word:
            ch = lambda f: text(x - 20, y, w + 40, h, z, f_, c, al, tmpl(f + " chg", TX), True)
            norm = cond([("[BATTERY_CHARGING_STATUS]", cond([(bare, ch("%s%%"))], ch("%s")))], norm)
        return cond([(batt, norm)], plain)

    def g(x, y, p, d, c, u):
        return draw(
            dline(x, y, x + 9 * p + 0.1, y, p, d, u) + dline(x, y, x + 0.1, y, p, d, c, tr("endX", f"{x + 0.1:g} + {n} * {p}")),
            0,
            0,
            248,
            54,
        )

    ringv = lambda n_: grp(n_, 0, 18, 248, 54, g(56, 10, 15, 10, A0, A1) + val(44, 19, 160, 35, 25, B_, WH, "CENTER", " low"))
    # Matrix: dots at 8 + 10 n of the face, 23 of them for the gauge
    mt = lambda c: cond(
        [(bare if t_ == "RANGED_VALUE" else "1 == 2", btext(4, -2, 240, 60, 60, "mid", tmpl("%s%%", TX), c, True))],
        cond(
            [(f"textLength({'(' + v + ')'}) <= 5", btext(4, -2, 240, 60, 60, "mid", S(v), c, True))],
            text(4, 10, 240, 36, 26, B_, c, "CENTER", S(v), True),
        ),
    )
    mbar = draw(
        dline(14, 68, 234.1, 68, 10, 8, "#555555")
        + dline(14, 68, 14.1, 68, 10, 8, "#FFFFFF", tr("endX", f"14.1 + (clamp(round({FR[t_]} * 23), 1, 23) - 1) * 10")),
        0,
        0,
        248,
        72,
    )
    mxv = grp(
        "g_x",
        0,
        0,
        248,
        72,
        (cond([(f"{batt}", cond([(LOW, mt(A0))], mt("#B4B4B4")))], mt("#B4B4B4")) if t_ == "RANGED_VALUE" else mt("#B4B4B4")) + mbar,
    )
    return layouts(
        w=248,
        h=72,
        hourly=ringv("g_h"),
        matrix=mxv,
        r_=ringv("g_r"),
        m=grp("g_m", 0, 0, 248, 54, pill + g(38, 27, 12, 9, WH, "#4B4B4E") + val(160, 9, 76, 36, 27, B_, WH, "START", "")),
    )


box = lambda w, h, m=2: f'<BoundingRoundBox x="{m}" y="{m}" width="{w - 2 * m}" height="{h - 2 * m}" cornerRadius="10" outlinePadding="2"/>'
ov = lambda w, h: f'<BoundingOval x="0" y="0" width="{w}" height="{h}" outlinePadding="2"/>'
# Drawing is clipped to the bounds, so they must hold the whole shape (slot 1's disc reaches y 124).
# The system step provider only offers SHORT_TEXT.
slots = (
    slot(1, "left", 54, 214, 144, 124, box(144, 124, 0), TXT + IMG, ("HEART_RATE", "SHORT_TEXT"), s1)
    + slot(
        2,
        "bottom",
        104,
        350,
        248,
        72,
        '<BoundingRoundBox x="0" y="0" width="248" height="72" cornerRadius="8" outlinePadding="2"/>',
        ["RANGED_VALUE", "GOAL_PROGRESS", "SHORT_TEXT"],
        ("WATCH_BATTERY", "RANGED_VALUE"),
        bottom,
    )
    + slot(3, "middle", 197, 230, 100, 100, ov(100, 100), TXT + IMG, ("SUNRISE_SUNSET", "SHORT_TEXT"), circ)
    + slot(
        4,
        "right",
        305,
        230,
        100,
        100,
        ov(100, 100),
        ["GOAL_PROGRESS", "RANGED_VALUE", "SHORT_TEXT"] + IMG,
        ("STEP_COUNT", "SHORT_TEXT"),
        lambda t_: circ(t_, "steps"),
    )
    + slot(
        5,
        "lower_row",
        203,
        313,
        186,
        36,
        box(186, 36),
        TXT,
        ("HEART_RATE", "SHORT_TEXT"),
        lambda t_: layouts(crow(t_, 186, 94, A0, "bpm"), w=186, h=36, hourly=crow(t_, 186, 133, A0, "bpm", None, 24, 20)),
    )
    + slot(
        6,
        "upper_row",
        203,
        278,
        186,
        36,
        box(186, 36),
        TXT,
        ("STEP_COUNT", "SHORT_TEXT"),
        lambda t_: layouts(
            crow(t_, 186, 94, WH, "steps", GOAL if t_ == "SHORT_TEXT" else "[STEP_GOAL] > 0 && [STEP_PERCENT] >= 100"), w=186, h=36
        ),
    )
    + slot(
        7,
        "lower_left",
        48,
        313,
        155,
        36,
        box(155, 36),
        TXT,
        ("STEP_COUNT", "SHORT_TEXT"),
        lambda t_: layouts(w=155, h=36, hourly=crow(t_, 155, 92, WH, "steps", goal_(t_), 24, 20)),
    )
    + slot(
        8,
        "side",
        324,
        166,
        100,
        58,
        box(100, 58),
        TXT,
        ("HEART_RATE", "SHORT_TEXT"),
        lambda t_: layouts(w=100, h=58, giant=stack(t_, 100, 58, 0, 0, "bpm")),
    )
)

"""Ring's panels that the face draws itself: Month, Day, Moon, Hours, Forecast, Rain and Steps."""

from .kit import A0, GY, HIDE, M_, SHOW, WH, both, btext, cond, dline, dot, draw, full, pick, tap, text, tmpl, tr
from .weather import CLOUD, DAYOK, RAIN, SNOW, SNOWS, WET, among, sky


# ---------- dot fields: cells first..last lit before / after "now"
def field(x0, y0, cols, nrows, p, d, past, fut, now, cp, cf, cn, dn, k):
    """past/fut = (first,last) cell expressions; now = cell expression"""
    o = ""
    for r in range(nrows):
        a, b = cols * r, cols * r + cols - 1
        for (f, l), c in ((past, cp), (fut, cf)):
            if not c:
                continue
            s = f"clamp({f},{a},{b})"
            e = f"clamp({l},{a},{b})"
            show = tr("alpha", f"({l}) >= ({f}) && ({f}) <= {b} && ({l}) >= {a} ? 255 : 0")
            if k == 1:
                o += btext(
                    x0 - p // 2,
                    y0 + r * p - p // 2,
                    cols * p,
                    p,
                    p,
                    f"row{p}",
                    tmpl("%s", f"round({e} - {s} + 1)"),
                    c,
                    pre=tr("x", f"{x0 - p // 2} + ({s} - {a}) * {p}") + show,
                    al="START",
                )
            else:
                o += draw(
                    dline(
                        x0,
                        y0 + r * p,
                        x0 + 1,
                        y0 + r * p,
                        p,
                        d,
                        c,
                        tr("startX", f"{x0} + ({s} - {a}) * {p}") + tr("endX", f"{x0}.2 + ({e} - {a}) * {p}"),
                    ),
                    pre=show,
                )
    return o + draw(
        dot(
            x0,
            y0,
            dn,
            cn,
            tr("x", f"{x0 - dn / 2:g} + (({now}) % {cols}) * {p}") + tr("y", f"{y0 - dn / 2:g} + floor(({now}) / {cols}) * {p}"),
        )
    )


# Ring's panel is centred on x = 128 and the rows end at 389, so that together they line up with the edges of the time.
def cap(body, x=53, w=150, col=WH, low=True):
    return text(x, 302, w, 34, 24, M_, col, "CENTER", body, auto=True, low=low, pre=HIDE)


F1 = "(([DAY_OF_WEEK] + 5) % 7 - ([DAY] - 1) + 35) % 7"
# Week number as on European calendars (ISO 8601): the number of the week's Thursday. [WEEK_IN_YEAR] counts from 1 January instead.
THU = "([DAY_OF_YEAR] - ([DAY_OF_WEEK] + 5) % 7 + 3)"
WEEK = f"round(floor((({THU} < 1 ? {THU} + (([YEAR] - 1) % 4 == 0 ? 366 : 365) : ({THU} > ([YEAR] % 4 == 0 ? 366 : 365) ? 1 : {THU})) - 1) / 7) + 1)"
month = both(
    "month",
    lambda a, b, k: field(
        80,
        217,
        7,
        6,
        16,
        12 * k,
        (f"({F1})", f"({F1}) + [DAY] - 2"),
        (f"({F1}) + [DAY]", f"({F1}) + [DAYS_IN_MONTH] - 1"),
        f"({F1}) + [DAY] - 1",
        a,
        b,
        A0,
        14 * k,
        k,
    ),
) + cap(tmpl("week %s", WEEK))
day = both(
    "day",
    lambda a, b, k: field(
        73, 226, 6, 4, 22, 15 * k, ("0", "[HOUR_0_23] - 1"), ("[HOUR_0_23] + 1", "23"), "[HOUR_0_23]", a, b, A0, 17 * k, k
    ),
) + cap(tmpl("day %s%%", "round(floor(([HOUR_0_23] * 60 + [MINUTE]) / 14.4))"))


# The position is a decimal from 0 to 28, such as 15.917. The font has one image per whole number.
def moonp(f, pre, al):
    return f'<PartText x="78" y="206" width="100" height="100" alpha="{al}">{pre}<Text align="CENTER" maxLines="1"><BitmapFont family="{f}" size="100">{tmpl("%s", "round([MOON_PHASE_POSITION])")}</BitmapFont></Text></PartText>'


moon_ = (
    moonp("moon", HIDE, 255)
    + moonp("moon_dim", SHOW, 0)
    + cap(
        tmpl("%s", pick("[MOON_PHASE_TYPE]", ["new moon", "crescent", "quarter", "waxing", "full moon", "waning", "quarter", "crescent"]))
    )
)


def track(x, k):
    return (
        f'<PartImage x="{x - 6}" y="214" width="12" height="90"><Image resource="track"/></PartImage>'
        if k == 1
        else draw(dline(x, 298, x, 298 - 77.2, 11, 8 * k, "#1E1E1E"))
    )


def vbar(x, lo, hi, c, k):  # dots lo to hi of a column, counted from 0
    if k == 1:
        return btext(
            x - 6, 214, 12, 90, 90, "bar", tmpl("%s", f"round({hi} - {lo} + 1)"), c, pre="" if lo == "0" else tr("y", f"214 - 11 * {lo}")
        )
    return draw(
        dline(x, 298, x, 297.8, 11, 9 * k, c, ("" if lo == "0" else tr("startY", f"298 - 11 * {lo}")) + tr("endY", f"297.8 - 11 * {hi}"))
    )


T = ["[WEATHER.TEMPERATURE]"] + [f"[WEATHER.HOURS.{i}.TEMPERATURE]" for i in range(1, 6)]


def mm(a, b, s):
    return f"(({a}) {s} ({b}) ? ({a}) : ({b}))"


def ext(s):
    return mm(mm(mm(T[0], T[1], s), mm(T[2], T[3], s), s), mm(T[4], T[5], s), s)


HI, LO = ext(">"), ext("<")


def hcols(a, b, k, lit=True):
    o = "".join(track(70 + i * 23, k) for i in range(6))
    if lit:
        o += "".join(
            vbar(70 + i * 23, "0", f"(1 + round(({t} - {LO}) * 6 / ({HI} - {LO} + 0.001)))", A0 if i == 0 else a, k)
            for i, t in enumerate(T)
        )
    return o


OKH = " && ".join(["[WEATHER.IS_AVAILABLE]"] + [f"[WEATHER.HOURS.{i}.IS_AVAILABLE]" for i in range(1, 6)])
# coldest to warmest of the six columns
RL, RH = f"round({LO})", f"round({HI})"


def span(lo, hi):
    return cond(
        [(f"{lo} == {hi}", cap(tmpl("%s°", lo)))], cond([(f"{lo} < 0", cap(tmpl("%s to %s°", lo, hi)))], cap(tmpl("%s–%s°", lo, hi)))
    )


HCAP = span(RL, RH)
hrs = cond(
    [(OKH, full("hours_ok", both("hours", lambda a, b, k: hcols(a, b, k)) + HCAP))],
    full("hours_none", both("hours_empty", lambda a, b, k: hcols(a, b, k, False)) + cap("no data", col=GY)),
)
NODATA = lambda name, mk: full(name, both(name + "_e", mk) + cap("no data", col=GY))
# Forecast: lowest to highest temperature, coloured by the weather. Today is the first column.
DLO = ["[WEATHER.DAY_TEMPERATURE_LOW]"] + [f"[WEATHER.DAYS.{i}.TEMPERATURE_LOW]" for i in range(1, 5)]
DHI = ["[WEATHER.DAY_TEMPERATURE_HIGH]"] + [f"[WEATHER.DAYS.{i}.TEMPERATURE_HIGH]" for i in range(1, 5)]
DCO = ["[WEATHER.CONDITION]"] + [f"[WEATHER.DAYS.{i}.CONDITION_DAY]" for i in range(1, 5)]
FLO, FHI = DLO[0], DHI[0]
for i in range(1, 5):  # clamp works as min and max
    FLO = f"clamp({FLO}, 0 - 200, ({DAYOK(i)} ? {DLO[i]} : {DLO[0]}))"
    FHI = f"clamp({FHI}, ({DAYOK(i)} ? {DHI[i]} : {DHI[0]}), 200)"


def fcols(a, b, k):
    o = ""
    for i in range(5):
        x = 72 + i * 28
        row_ = lambda t: f"round(({t} - {FLO}) * 7 / ({FHI} - {FLO} + 0.001))"
        bar = lambda c: vbar(x, row_(DLO[i]), row_(DHI[i]), c, k)
        body = bar(CLOUD)
        dim = lambda c: c if k == 1 else "#" + "".join(f"{int(int(c[j : j + 2], 16) * 0.6):02X}" for j in (1, 3, 5))
        body = sky(DCO[i], bar, dim)
        o += cond([(DAYOK(i), track(x, k) + body)])
    return o


# A letter for each day: today in the accent colour
DAYL = "".join(
    cond(
        [
            (
                DAYOK(i),
                cap(
                    tmpl("%s", pick(f"(([DAY_OF_WEEK] + {i - 1}) % 7)" if i else "([DAY_OF_WEEK] - 1)", list("SMTWTFS"))),
                    x=72 + i * 28 - 13,
                    w=26,
                    col=A0 if i == 0 else GY,
                    low=False,
                ),
            )
        ]
    )
    for i in range(5)
)
forecast = cond(
    [("[WEATHER.IS_AVAILABLE] && [WEATHER.DAYS.1.IS_AVAILABLE]", full("fc_ok", both("fc", fcols) + DAYL))],
    NODATA("fc_none", lambda a, b, k: "".join(track(72 + i * 28, k) for i in range(5))),
)
# Rain: chance today and the next five days. A dry day has no lit dots. Later days are white for snow, blue for rain.
RP = ["[WEATHER.CHANCE_OF_PRECIPITATION]"] + [f"[WEATHER.DAYS.{i}.CHANCE_OF_PRECIPITATION]" for i in range(1, 6)]


def rcols(a, b, k):
    o = ""
    for i, q in enumerate(RP):
        x = 70 + i * 23
        bar = lambda c: vbar(x, "0", f"(clamp(round({q} * 8 / 100), 1, 8) - 1)", c, k)
        body = bar(A0) if i == 0 else bar(a) if k < 1 else cond([(among(f"[WEATHER.DAYS.{i}.CONDITION_DAY]", SNOWS), bar(SNOW))], bar(RAIN))
        o += cond([(DAYOK(i), track(x, k) + cond([(f"{q} > 0", body)]))])
    return o


rain = cond(
    [("[WEATHER.IS_AVAILABLE] && [WEATHER.DAYS.1.IS_AVAILABLE]", full("rn_ok", both("rn", rcols) + cap(tmpl("%s %s%%", WET, RP[0]))))],
    NODATA("rn_none", lambda a, b, k: "".join(track(70 + i * 23, k) for i in range(6))),
)
# Steps: 40 dots are the daily goal. The next dot to earn is "now"; at the goal, all are lit.
SN = "floor([STEP_PERCENT] * 40 / 100)"


def sdots(done):
    return both(
        "steps_d" if done else "steps_n",
        lambda a, b, k: field(
            72,
            226,
            8,
            5,
            16,
            12 * k,
            ("0", "39" if done else f"{SN} - 1"),
            ("39", "0") if done else (f"{SN} + 1", "39"),
            "39" if done else SN,
            a,
            b,
            a if done else A0,
            (12 if done else 14) * k,
            k,
        ),
    )


# The goal is never below 1000, so 0 means that the watch has not sent any step data yet.
steps = cond(
    [
        (
            "[STEP_GOAL] > 0",
            full("st_ok", cond([("[STEP_PERCENT] >= 100", sdots(True))], sdots(False)) + cap(tmpl("goal %s%%", "[STEP_PERCENT]"))),
        )
    ],
    NODATA(
        "st_none",
        lambda a, b, k: draw(
            "".join(dline(72, 226 + r * 16, 72 + 112.2, 226 + r * 16, 16, 12 * k, "#333333" if k == 1 else "#1E1E1E") for r in range(5))
        ),
    ),
)


def ptap(name, target):
    return tap(name, 54, 206, 144, 130, target)

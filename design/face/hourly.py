"""The Hourly layout."""

from .kit import A0, GY, HIDE, M_, WEATHER, both, clock, cond, dateline, dline, draw, full, tap, text, tmpl, tr
from .weather import sky

# ---------- hourly layout: now and the next eight hours, the most that the watch supplies. Hours that are missing are left out.
HOK = lambda i: "[WEATHER.IS_AVAILABLE]" if i == 0 else f"[WEATHER.HOURS.{i}.IS_AVAILABLE]"
HT = ["[WEATHER.TEMPERATURE]"] + [f"[WEATHER.HOURS.{i}.TEMPERATURE]" for i in range(1, 9)]
HC = ["[WEATHER.CONDITION]"] + [f"[WEATHER.HOURS.{i}.CONDITION]" for i in range(1, 9)]
HD = ["[WEATHER.IS_DAY]"] + [f"[WEATHER.HOURS.{i}.IS_DAY]" for i in range(1, 9)]
QLO = QHI = HT[0]
for i in range(1, 9):
    QLO = f"clamp({QLO}, 0 - 200, ({HOK(i)} ? {HT[i]} : {HT[0]}))"
    QHI = f"clamp({QHI}, ({HOK(i)} ? {HT[i]} : {HT[0]}), 200)"


def htrack(x, k):
    return draw(dline(x, 276, x, 276 - 77.2, 11, 8 * k, "#333333" if k == 1 else "#1E1E1E"))


def hchart(a, b, k):
    o = ""
    dim = lambda c: c if k == 1 else "#" + "".join(f"{int(int(c[j : j + 2], 16) * 0.6):02X}" for j in (1, 3, 5))
    for i in range(9):
        x = 84 + i * 36
        bar = lambda c: draw(
            dline(x, 276, x, 275.8, 11, 9 * k, c, tr("endY", f"275.8 - 11 * (1 + round(({HT[i]} - {QLO}) * 6 / ({QHI} - {QLO} + 0.001)))"))
        )
        o += cond([(HOK(i), htrack(x, k) + sky(HC[i], bar, dim, HD[i]))])
    return o


HL = lambda i: f"round([IS_24_HOUR_MODE] ? ([HOUR_0_23] + {i}) % 24 : ([HOUR_0_23] + {i + 11}) % 12 + 1)"
hlabels = full(
    "h_lab",
    "".join(cond([(HOK(i), text(66 + i * 36, 283, 36, 28, 20, M_, A0 if i == 0 else GY, "CENTER", tmpl("%s", HL(i))))]) for i in range(9)),
    pre=HIDE,
)
chart = cond(
    [("[WEATHER.IS_AVAILABLE] && [WEATHER.HOURS.1.IS_AVAILABLE]", full("h_ok", both("h_chart", hchart) + hlabels))],
    full(
        "h_none",
        both("h_empty", lambda a, b, k: "".join(htrack(84 + i * 36, k) for i in range(9)))
        + text(128, 283, 200, 30, 22, M_, GY, "CENTER", "no weather data", pre=HIDE),
    ),
)
hourly = full(
    "hourly",
    dateline("h_date", 30) + clock(75) + chart + tap("h_date", 98, 28, 260, 38, "CALENDAR") + tap("h_chart", 62, 190, 332, 120, WEATHER),
)

"""The Giant layout."""

from .kit import A0, B_, HIDE, WEATHER, WH, awake, btext, cond, date, dline, draw, full, tap, text, tmpl, tr
from .weather import brow_r, brow_w, stackrow


# ---------- giant layout: hours above minutes, minutes in the accent colour
def giant_t(v, pre, at):
    dg = lambda x, y, w, src, tint="": btext(
        x, y, w, 148, 148, "giant" + v, tmpl("%s", src), tint, alpha=196 if v and tint else 255
    )  # dimmed like the hours in always-on: the accent is the largest lit area there
    hrs_ = cond(
        [("[IS_24_HOUR_MODE]", dg(60, 65, 254, "[HOUR_0_23_Z]"))],
        cond([("[HOUR_1_12] >= 10", dg(60, 65, 254, "[HOUR_1_12]"))], dg(186, 65, 128, "[HOUR_1_12]")),
    )
    return full("g_time" + v, hrs_ + dg(60, 233, 254, "[MINUTE_Z]", A0), at, pre)


GLOW = "[BATTERY_PERCENT] <= 15 && ![BATTERY_CHARGING_STATUS]"


def ggauge(c):  # the face draws this battery itself: slot 2 would cover the minutes
    n = "(clamp(round([BATTERY_PERCENT] / 10), 1, 10) - 1)"
    return draw(
        dline(149, 412, 257.1, 412, 12, 9, "#4B4B4E") + dline(149, 412, 149.1, 412, 12, 9, c, tr("endX", f"149.1 + {n} * 12"))
    ) + text(271, 395, 70, 34, 23, B_, c, "START", tmpl("%s%%", "[BATTERY_PERCENT]"))


giant = full(
    "giant",
    date(28)
    + awake(giant_t)
    + full(
        "g_rows",
        brow_w(92, stackrow)
        + brow_r(314, stackrow)
        + cond([(GLOW, ggauge(A0))], ggauge(WH))
        + tap("g_w", 318, 90, 110, 64, WEATHER)
        + tap("g_r", 318, 334, 100, 44, WEATHER)
        + tap("g_date", 128, 30, 200, 34, "CALENDAR")
        + tap("g_batt", 140, 392, 190, 42, "BATTERY_STATUS"),
        pre=HIDE,
    ),
)

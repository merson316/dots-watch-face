"""The Matrix layout."""

from .kit import A0, GY, HIDE, M_, WEATHER, WH, awake, btext, cond, draw, full, tap, text, tmpl, tr
from .weather import SOON


# ---------- matrix layout: everything sits on one grid, with dots at 8 + 10 n
def mx_date(v, pre, at):  # three letters, a gap and one or two digits, centred on the grid
    day, num = tmpl("%s", "[DAY_OF_WEEK_S]"), tmpl("%s", "[DAY]")
    tint = "" if v else "#B4B4B4"
    two = btext(118, 38, 120, 60, 60, "mid" + v, day, tint, True) + btext(258, 38, 80, 60, 60, "mid" + v, num, tint)
    one = btext(138, 38, 120, 60, 60, "mid" + v, day, tint, True) + btext(278, 38, 40, 60, 60, "mid" + v, num, tint)
    return full("mx_date" + v, cond([("[DAY] >= 10", two)], one), at, pre)


def mx_time(v, pre, at):
    c = lambda fmt, hf: (
        f'<DigitalClock x="95" y="108" width="266" height="80"><TimeText x="0" y="0" width="266" height="80" format="{fmt}" hourFormat="{hf}" align="CENTER"><BitmapFont family="mtime{v}" size="80"/></TimeText></DigitalClock>'
    )
    return full("mx_time" + v, cond([("[IS_24_HOUR_MODE]", c("hh:mm", "24"))], c("h:mm", "12")), at, pre)


# The second: a dot of the grid that goes round the edge. Its place is snapped to the grid, so it only covers a dot that is there.
# Drawn after the slots, or the battery's dots would hide it.
SNAP = lambda f, sign: f"3 + 10 * round((220 {sign} 211 * {f}(rad([SECOND] * 6))) / 10)"
mx_sec = draw(
    '<Ellipse x="0" y="0" width="10" height="10"><Fill color="' + A0 + '"/></Ellipse>',
    0,
    0,
    10,
    10,
    pre=HIDE + tr("x", SNAP("sin", "+")) + tr("y", SNAP("cos", "-")),
)
matrix = full(
    "matrix",
    full("mx_bg", '<PartImage x="0" y="0" width="456" height="456"><Image resource="matrix_bg"/></PartImage>', pre=HIDE)
    + awake(mx_date)
    + awake(mx_time)
    + full(
        "mx_w",
        cond(
            [
                (
                    "[WEATHER.IS_AVAILABLE]",
                    text(134, 200, 188, 36, 24, M_, WH, "CENTER", tmpl("%s° %s", "[WEATHER.TEMPERATURE]", SOON), True),
                )
            ],
            text(134, 200, 188, 36, 24, M_, GY, "CENTER", "no weather"),
        )
        + tap("mx_w", 134, 196, 188, 42, WEATHER),
        pre=HIDE,
    )
    + tap("mx_date", 108, 40, 240, 60, "CALENDAR"),
)

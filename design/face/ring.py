"""The Ring layout."""

from .kit import A0, HEALTH, HIDE, WEATHER, WH, clock, cond, darc, date, dot, draw, full, grp, lst, tap, tr
from .weather import brow_r, brow_w
from .panels import day, forecast, hrs, month, moon_, ptap, rain, steps

RR = 217  # radius of the seconds ring: as wide as fits, with the 15 px second dot 3 px from the edge of the screen
# A Pixel Watch shows unread notifications as a small bar below the ring at 6 o'clock. The ring opens there (seconds 29 to 31)
# to point at it. Do Not Disturb and airplane mode cover the dot at 12 o'clock: a face can't detect those, so the ring stays whole there.
ICONS = "[UNREAD_NOTIFICATION_COUNT] > 0"
gap = cond([(ICONS, draw('<Rectangle x="0" y="0" width="68" height="38"><Fill color="#000000"/></Rectangle>', 194, 418, 68, 38))])
seconds = full(
    "seconds",
    draw(darc(228, 228, RR, 60, 359.5, 8, "#333333"))
    + draw(darc(228, 228, RR, 60, 1, 8, WH, tr("endAngle", "[SECOND] * 6 + 1")))
    + draw(dot(228, 228 - RR, 15, A0), attr=' pivotX="0.5" pivotY="0.5"', pre=tr("angle", "[SECOND] * 6"))
    + gap,
    pre=HIDE,
)
ring = full(
    "ring",
    seconds
    + date(49)
    + clock(98)
    + grp(
        "panel",
        0,
        4,
        456,
        456,
        lst(
            "panel",
            [
                ("month", full("p_month", month + ptap("month", "CALENDAR"))),
                ("day", full("p_day", day + ptap("day", "CALENDAR"))),
                ("moon", full("p_moon", moon_ + ptap("moon", WEATHER))),
                ("hours", full("p_hours", hrs + ptap("hours", WEATHER))),
                ("forecast", full("p_forecast", forecast + ptap("forecast", WEATHER))),
                ("rain", full("p_rain", rain + ptap("rain", WEATHER))),
                ("steps", full("p_steps", steps + ptap("steps", HEALTH))),
            ],
        ),
    )
    + full("ring_rows", brow_w(210) + brow_r(245) + tap("weather", 203, 208, 186, 68, WEATHER), pre=HIDE),
)

"""The Modules layout."""

from .kit import HIDE, WEATHER, clock, dateline, draw, full, tap

mdate = dateline("m_date", 46)
modules = full(
    "modules",
    draw(
        '<RoundRectangle x="44" y="96" width="368" height="118" cornerRadiusX="59" cornerRadiusY="59"><Fill color="#1E1E20"/></RoundRectangle>',
        pre=HIDE,
    )
    + mdate
    + clock(109)
    + tap("m_date", 78, 40, 300, 54, WEATHER),
)

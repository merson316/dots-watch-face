"""What the weather means: colours, words such as "rain 2h", and the two weather rows."""

from .kit import B_, GY, M_, WH, cond, full, pick, text, tmpl

# ---------- days ahead: the watch may supply fewer than five, so each day has its own check and is left out when missing
DAYOK = lambda i: "[WEATHER.IS_AVAILABLE]" if i == 0 else f"[WEATHER.DAYS.{i}.IS_AVAILABLE]"
SUN, RAIN, CLOUD, SNOW, STORM, NIGHT = "#FFD23F", "#4DA3FF", "#A8A8A8", "#F4F4F4", "#B48CFF", "#BBD0FF"  # NIGHT: clear, after dark
SKY = [(SUN, (1, 8)), (RAIN, (4, 6, 12)), (SNOW, (5, 7, 10, 11)), (STORM, (9,))]  # condition numbers; all others are CLOUD


def sky(v, bar, dim=lambda c: c, day=None):  # one bar in the colour of the weather; day: the source that says whether it is light
    body = bar(dim(CLOUD))
    for c, ids in SKY:
        body = cond(
            [
                (
                    " || ".join(f"{v} == {n}" for n in ids),
                    cond([(f"!{day}", bar(dim(NIGHT)))], bar(dim(c))) if c == SUN and day else bar(dim(c)),
                )
            ],
            body,
        )
    return body


# The watch gives one chance for all precipitation. The word comes from the conditions: whichever of rain and snow comes first,
# now or in the next five hours. Sleet counts as snow.
SNOWS, RAINS = (5, 7, 10, 11), (4, 6, 9, 12)


def among(v, ids):
    return "(" + " || ".join(f"{v} == {n}" for n in ids) + ")"


WET = '"rain"'
for i in range(5, -1, -1):
    v = "[WEATHER.CONDITION]" if i == 0 else f"[WEATHER.HOURS.{i}.CONDITION]"
    ok = "[WEATHER.IS_AVAILABLE]" if i == 0 else f"[WEATHER.HOURS.{i}.IS_AVAILABLE]"
    WET = f'({ok} && {among(v, SNOWS)}) ? "snow" : (({ok} && {among(v, RAINS)}) ? "rain" : ({WET}))'


# ---------- value + label rows: beside each other in Ring, stacked in Giant
def ringrow(y, v, l, c):
    return full("row", text(203, y - 2, 84, 36, 27, B_, c, "END", v, True) + text(297, y - 2, 92, 36, 22, M_, GY, "START", l, True))


def stackrow(y, v, l, c):
    return full(
        "row", text(324, y, 100, 36, 27, B_, c, "START", v, True) + text(324, y + 31, 100, 28, 21, M_, GY, "START", l, True)
    )  # Giant


def brow(y, val, lab, ok, none, place=ringrow, fmt="%s"):  # built-in row
    return cond([(ok, place(y, tmpl(fmt, val), tmpl("%s", lab), WH))], place(y, "--", none, GY))


WX = pick(
    "[WEATHER.CONDITION]",
    [
        "weather",
        "clear",
        "cloudy",
        "fog",
        "rain",
        "snow",
        "rain",
        "snow",
        "sunny",
        "storm",
        "sleet",
        "snow",
        "rain",
        "mist",
        "cloudy",
        "windy",
        "weather",
    ],
)
# When it is dry now, the word tells when rain or snow starts, up to five hours ahead.
SOON = WX
for i in range(5, 0, -1):
    v = f"[WEATHER.HOURS.{i}.CONDITION]"
    ok = f"[WEATHER.HOURS.{i}.IS_AVAILABLE]"
    SOON = f'({ok} && {among(v, SNOWS)}) ? "snow {i}h" : (({ok} && {among(v, RAINS)}) ? "rain {i}h" : ({SOON}))'
# When it is wet now, it tells when that stops.
WETNOW = among("[WEATHER.CONDITION]", SNOWS + RAINS)
STOP = WX
for i in range(5, 0, -1):
    STOP = f'([WEATHER.HOURS.{i}.IS_AVAILABLE] && !{among(f"[WEATHER.HOURS.{i}.CONDITION]", SNOWS + RAINS)}) ? "dry {i}h" : ({STOP})'
SOON = f"{WETNOW} ? ({STOP}) : ({SOON})"
# The row above then names the rain or snow, so the chance row does not repeat it.
LATER = (
    f"!{WETNOW} && ("
    + " || ".join(f"([WEATHER.HOURS.{i}.IS_AVAILABLE] && {among(f'[WEATHER.HOURS.{i}.CONDITION]', SNOWS + RAINS)})" for i in range(1, 6))
    + ")"
)
# Wet now and for the next five hours, as far as the watch knows: a chance says nothing then, so the row shows today's high.
STAYS = (
    f"{WETNOW} && [WEATHER.HOURS.1.IS_AVAILABLE] && !("
    + " || ".join(f"([WEATHER.HOURS.{i}.IS_AVAILABLE] && !{among(f'[WEATHER.HOURS.{i}.CONDITION]', SNOWS + RAINS)})" for i in range(1, 6))
    + ")"
)
CHANCE = f'({LATER}) ? "chance" : ({WET})'


def brow_w(y, place=ringrow):
    return brow(y, "[WEATHER.TEMPERATURE]", SOON, "[WEATHER.IS_AVAILABLE]", "weather", place, "%s°")


def brow_p(y, place=ringrow):
    return brow(y, "[WEATHER.CHANCE_OF_PRECIPITATION]", CHANCE, "[WEATHER.IS_AVAILABLE]", "rain", place, "%s%%")


# When no rain or snow is near, the row shows something more useful: a high UV index, or today's high if the chance is 0%.
def brow_r(y, place=ringrow):
    dry = f"[WEATHER.IS_AVAILABLE] && !{WETNOW} && !({LATER})"
    one = lambda fmt, v, l: brow(y, v, l, "[WEATHER.IS_AVAILABLE]", "rain", place, fmt)
    return cond(
        [(f"{dry} && [WEATHER.UV_INDEX] >= 6", one("%s", "[WEATHER.UV_INDEX]", '"UV"'))],
        cond(
            [
                (
                    f"({STAYS}) || ([WEATHER.IS_AVAILABLE] && !{WETNOW} && [WEATHER.CHANCE_OF_PRECIPITATION] == 0)",
                    one("%s°", "[WEATHER.DAY_TEMPERATURE_HIGH]", '"high"'),
                )
            ],
            brow_p(y, place),
        ),
    )

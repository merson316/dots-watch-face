"""Helpers that write the XML, and the parts that several layouts share: clock, date and tap areas."""

import math


# ---------- xml helpers
def esc(e):
    return e.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


A0 = "[CONFIGURATION.accent.0]"
A1 = "[CONFIGURATION.accent.1]"
A2 = "[CONFIGURATION.accent.2]"
A3 = "[CONFIGURATION.accent.3]"
WH, GY = "#F4F4F4", "#A8A8A8"
HIDE = '<Variant mode="AMBIENT" target="alpha" value="0"/>'
SHOW = '<Variant mode="AMBIENT" target="alpha" value="255"/>'
_n = [0]


def grp(name, x, y, w, h, body, attr="", pre=""):
    return f'<Group name="{name}" x="{x}" y="{y}" width="{w}" height="{h}"{attr}>{pre}{body}</Group>'


def full(name, body, attr="", pre=""):
    return grp(name, 0, 0, 456, 456, body, attr, pre)


def tmpl(fmt, *ps):
    return f"<Template>{fmt}" + "".join(f'<Parameter expression="{esc(p)}"/>' for p in ps) + "</Template>"


def text(x, y, w, h, size, font, col, align, body, auto=False, low=False, minsize=20, pre=""):
    if low:
        body = f"<Lower>{body}</Lower>"
    return f'<PartText x="{x}" y="{y}" width="{w}" height="{h}">{pre}<Text align="{align}" maxLines="1" ellipsis="TRUE"{" isAutoSize=" + chr(34) + "TRUE" + chr(34) if auto else ""}><Font family="{font}" size="{size}" minSize="{minsize}" color="{col}">{body}</Font></Text></PartText>'


B_, M_ = "jetbrains_mono_bold", "jetbrains_mono_medium"


def btext(x, y, w, h, size, fam, body, tint="", up=False, pre="", al="CENTER", alpha=255):
    if up:
        body = f"<Upper>{body}</Upper>"
    return f'<PartText x="{x}" y="{y}" width="{w}" height="{h}"{f" tintColor={chr(34)}{tint}{chr(34)}" if tint else ""}{f" alpha={chr(34)}{alpha}{chr(34)}" if alpha < 255 else ""}>{pre}<Text align="{al}" maxLines="1"><BitmapFont family="{fam}" size="{size}">{body}</BitmapFont></Text></PartText>'


def cond(cases, default=""):
    # Nested, never a flat list: when an earlier case stops being true, Wear OS shows the default, not a later case that is still true.
    if len(cases) > 1:
        return cond(cases[:1], cond(cases[1:], default))
    _n[0] += 1
    k = f"c{_n[0]}_"
    ex = "".join(f'<Expression name="{k}{i}"><![CDATA[{e}]]></Expression>' for i, (e, _) in enumerate(cases))
    return (
        f"<Condition><Expressions>{ex}</Expressions>"
        + "".join(f'<Compare expression="{k}{i}">{b}</Compare>' for i, (_, b) in enumerate(cases))
        + (f"<Default>{default}</Default>" if default else "")
        + "</Condition>"
    )


def lst(id_, opts):
    return f'<ListConfiguration id="{id_}">' + "".join(f'<ListOption id="{o}">{b}</ListOption>' for o, b in opts) + "</ListConfiguration>"


def tr(t_, e):
    return f'<Transform target="{t_}" value="{esc(e)}"/>'


def draw(shapes, x=0, y=0, w=456, h=456, attr="", pre=""):
    return f'<PartDraw x="{x}" y="{y}" width="{w}" height="{h}"{attr}>{pre}{shapes}</PartDraw>'


def dot(cx, cy, d, col, tx=""):
    return f'<Ellipse x="{cx - d / 2:g}" y="{cy - d / 2:g}" width="{d}" height="{d}"><Fill color="{col}"/>{tx}</Ellipse>'


def dline(x1, y1, x2, y2, p, d, col, tx=""):
    return f'<Line startX="{x1:g}" startY="{y1:g}" endX="{x2:g}" endY="{y2:g}"><Stroke color="{col}" thickness="{d}" cap="ROUND" dashIntervals="0.1 {p - 0.1:g}"/>{tx}</Line>'


def darc(cx, cy, r, n, end, d, col, tx=""):
    p = 2 * math.pi * r / n
    return f'<Arc centerX="{cx}" centerY="{cy}" width="{2 * r}" height="{2 * r}" startAngle="0" endAngle="{end:g}"><Stroke color="{col}" thickness="{d}" cap="ROUND" dashIntervals="0.1 {p - 0.1:.4f}"/>{tx}</Arc>'


def oval(cx, cy, r, col):
    return f'<Ellipse x="{cx - r}" y="{cy - r}" width="{2 * r}" height="{2 * r}"><Fill color="{col}"/></Ellipse>'


def clock(y):
    # Four digits and the colon are 338 wide. A Pixel Watch once drew the edge of a stale sixth character after the time (cause unknown,
    # not seen on the emulator). The box is only 3 wider on each side, so that a sixth one falls outside it.
    def one(f, extra, alpha):
        def c(fmt, hf):
            return f'<DigitalClock x="56" y="{y}" width="344" height="92" alpha="{alpha}">{extra}<TimeText x="0" y="0" width="344" height="92" format="{fmt}" hourFormat="{hf}" align="CENTER"><BitmapFont family="{f}" size="92"/></TimeText></DigitalClock>'

        return cond([("[IS_24_HOUR_MODE]", c("hh:mm", "24"))], c("h:mm", "12"))

    return one("time", HIDE, 255) + one("time_dim", SHOW, 0)


DATE = tmpl("%s %s %s", "[DAY_OF_WEEK_S]", "[DAY]", "[MONTH_S]")


def date(y):
    return text(88, y, 280, 36, 25, M_, WH, "CENTER", DATE, pre='<Variant mode="AMBIENT" target="alpha" value="144"/>')


def both(name, mk):
    """interactive + always-on versions"""
    return full(name + "_on", mk(WH, "#4A4A4A", 1), pre=HIDE) + full(name + "_dim", mk("#8A8A8A", "#2C2C2C", 0.62), ' alpha="0"', SHOW)


def pick(src, names):
    e = f'"{names[-1]}"'
    for i in range(len(names) - 2, -1, -1):
        e = f'{src} == {i} ? "{names[i]}" : ({e})'
    return e


# ---------- tap areas: the face draws these parts itself, so they need their own action. Slots bring theirs.
WEATHER = "com.google.android.apps.weather/com.google.android.wearable.weather.pixel.ui.activity.WeatherActivity"  # Pixel Watch; WFF has no weather shortcut
HEALTH = "com.fitbit.FitbitMobile/com.google.android.wearable.fitbit.mainapp.today.TodayMainActivity"  # Pixel Watch: what the watch's own steps slot opens


def tap(name, x, y, w, h, target):
    return f'<PartDraw name="tap_{name}" x="{x}" y="{y}" width="{w}" height="{h}"><Launch target="{target}"/><Rectangle x="0" y="0" width="{w}" height="{h}"><Fill color="#00000000"/></Rectangle></PartDraw>'


def dateline(n, y):  # date and temperature
    b = lambda body, c=WH: text(78, y, 300, 34, 25, M_, c, "CENTER", body)
    return full(
        n,
        cond(
            [("[WEATHER.IS_AVAILABLE]", b(tmpl("%s %s %s %s°", "[DAY_OF_WEEK_S]", "[DAY]", "[MONTH_S]", "[WEATHER.TEMPERATURE]")))], b(DATE)
        ),
        pre=HIDE,
    ) + full(n + "_dim", b(DATE, "#8A8A8A"), ' alpha="0"', SHOW)


def awake(f):
    return f("", HIDE, "") + f("_dim", SHOW, ' alpha="0"')  # a normal and an always-on version

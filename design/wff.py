"""Generates the Dots watch face project: Ring, Modules, Matrix, Giant and Hourly. The parts are in face/."""

import datetime, os, shutil
from lxml import etree
from PIL import Image, ImageDraw
from L import PN
from face.images import DESIGN, MADE, RES, fonts
from face.kit import lst

# Keep this order: it numbers the conditions in the XML.
from face.ring import ring
from face.modules import modules
from face.matrix import matrix, mx_sec
from face.giant import giant
from face.hourly import hourly
from face.slots import slots
from face.settings import conf, strings

xml = (
    '<?xml version="1.0" encoding="UTF-8"?>\n<WatchFace width="456" height="456" clipShape="CIRCLE">\n<Metadata key="CLOCK_TYPE" value="DIGITAL"/>\n<Metadata key="PREVIEW_TIME" value="11:24:38"/>\n<UserConfigurations>'
    + conf
    + "</UserConfigurations>\n<BitmapFonts>\n"
    + "".join(fonts)
    + '</BitmapFonts>\n<Scene backgroundColor="#ff000000">'
    + lst("layout", [("ring", ring), ("modules", modules), ("matrix", matrix), ("giant", giant), ("hourly", hourly)])
    + slots
    + lst("layout", [("matrix", mx_sec)])
    + "</Scene>\n</WatchFace>\n"
)
doc = etree.fromstring(xml.encode(), etree.XMLParser(remove_blank_text=True, strip_cdata=False))
etree.indent(doc, "  ")
for f in doc.iter("Font", "BitmapFont"):
    if f.getparent().tag == "BitmapFonts":
        continue
    for e in f.iter():
        if e.text and not e.text.strip():
            e.text = None
        if e is not f and e.tail and not e.tail.strip():
            e.tail = None
open(RES + "/raw/watchface.xml", "wb").write(etree.tostring(doc, xml_declaration=True, encoding="UTF-8", pretty_print=True))
open(RES + "/values/strings.xml", "w").write(
    '<?xml version="1.0" encoding="utf-8"?>\n<resources>\n'
    + "".join(f'    <string name="{k}">{v}</string>\n' for k, v in strings.items())
    + "</resources>\n"
)
open(RES + "/xml/watch_face_info.xml", "w").write(
    '<?xml version="1.0" encoding="utf-8"?>\n<WatchFaceInfo>\n    <Preview value="@drawable/preview" />\n    <MultipleInstancesAllowed value="true" />\n    <Editable value="true" />\n    <FlavorsSupported value="true" />\n</WatchFaceInfo>\n'
)
for w in ("Medium", "Bold"):
    shutil.copy(f"{DESIGN}/fonts/JetBrainsMono-{w}.ttf", f"{RES}/font/jetbrains_mono_{w.lower()}.ttf")
# Icons and the preview are the face itself, drawn by sim.py, so they can't go out of date. sim.py uses the fonts in design/fonts.
import sim


def icon(n, size, **cfg):
    f = sim.R(
        sim.X, datetime.datetime(2026, 12, 25, 11, 24, 38), {"accent": "red", "layout": "ring", "panel": "forecast", **cfg}, sim.DEF
    ).sf
    f.write_to_png(f"{RES}/drawable-nodpi/{n}.png")
    im = Image.open(f"{RES}/drawable-nodpi/{n}.png").convert("RGBA")
    m = Image.new("L", (912, 912))
    ImageDraw.Draw(m).ellipse((0, 0, 911, 911), fill=255)
    im.putalpha(m.resize((456, 456)))
    MADE.add(n)
    im.resize((size, size), Image.LANCZOS).save(f"{RES}/drawable-nodpi/{n}.png")


for q in ("ring", "modules", "matrix", "giant", "hourly"):
    icon("icon_" + q, 200, layout=q)
for q in PN:
    icon("icon_panel_" + q.lower(), 200, panel=q.lower())
icon("preview", 456)
for f in os.listdir(f"{RES}/drawable-nodpi"):
    if f[:-4] not in MADE:
        os.remove(f"{RES}/drawable-nodpi/{f}")
        print("deleted old image", f)
print(len(xml), "chars;", len(os.listdir(RES + "/drawable-nodpi")), "images")

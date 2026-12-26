"""The settings, presets and strings."""

from L import PN

TH = [
    ("red", "Red", "#FF3B30 #4A1A17 #D6281F #FFFFFF"),
    ("amber", "Amber", "#FFB020 #4A3508 #FFB020 #000000"),
    ("green", "Green", "#4BE38A #123F26 #4BE38A #000000"),
    ("blue", "Blue", "#5AB0FF #16324D #5AB0FF #000000"),
    ("white", "White", "#F4F4F4 #4A4A4A #F4F4F4 #000000"),
    ("purple", "Purple", "#B57BFF #33204F #B57BFF #000000"),
    ("pink", "Pink", "#FF6FB5 #4A1B33 #FF6FB5 #000000"),
    ("teal", "Teal", "#2FD6C8 #0D3D39 #2FD6C8 #000000"),
]
strings = {
    "app_name": "Dots",
    "set_colour": "Colour",
    "set_layout": "Layout",
    "set_panel": "Panel",
    "set_labels": "Row labels",
    "labels_words": "Words",
    "labels_icons": "Icons",
    "layout_ring": "Ring",
    "layout_modules": "Modules",
    "layout_matrix": "Matrix",
    "layout_giant": "Giant",
    "layout_hourly": "Hourly",
    "preset_everyday": "Everyday",
    "preset_widgets": "Widgets",
    "preset_matrix": "Matrix",
    "preset_giant": "Giant",
    "preset_hourly": "Hourly",
    "slot_lower_left": "Lower left",
    "slot_side": "Side",
    "slot_left": "Left",
    "slot_bottom": "Bottom",
    "slot_middle": "Middle",
    "slot_right": "Right",
    "slot_lower_row": "Lower row",
    "slot_upper_row": "Upper row",
}
conf = '<ColorConfiguration id="accent" displayName="set_colour" defaultValue="red">'
for i, n, c in TH:
    strings["colour_" + i] = n
    conf += f'<ColorOption id="{i}" displayName="colour_{i}" colors="{c}"/>'
# Only one setting may list complicationSlotIds: Wear OS 7 rejects the whole face if Layout and Panel both do.
conf += '</ColorConfiguration><ListConfiguration id="layout" displayName="set_layout" defaultValue="ring"><ListOption id="ring" displayName="layout_ring" icon="icon_ring" childSettingIds="panel labels" complicationSlotIds="1 2 5 6"/><ListOption id="modules" displayName="layout_modules" icon="icon_modules" complicationSlotIds="1 2 3 4"/><ListOption id="matrix" displayName="layout_matrix" icon="icon_matrix" childSettingIds="labels" complicationSlotIds="1 2 3 4"/><ListOption id="giant" displayName="layout_giant" icon="icon_giant" childSettingIds="labels" complicationSlotIds="4 8"/><ListOption id="hourly" displayName="layout_hourly" icon="icon_hourly" childSettingIds="labels" complicationSlotIds="2 5 7"/></ListConfiguration>'
conf += '<ListConfiguration id="panel" displayName="set_panel" defaultValue="forecast">'
for q in PN:
    k = q.lower()
    strings["panel_" + k] = q
    conf += f'<ListOption id="{k}" displayName="panel_{k}" icon="icon_panel_{k}"/>'
conf += '</ListConfiguration><ListConfiguration id="labels" displayName="set_labels" defaultValue="words"><ListOption id="words" displayName="labels_words"/><ListOption id="icons" displayName="labels_icons"/></ListConfiguration><Flavors defaultValue="everyday">'
for f, l in (("everyday", "ring"), ("widgets", "modules"), ("matrix", "matrix"), ("giant", "giant"), ("hourly", "hourly")):
    conf += f'<Flavor id="{f}" displayName="preset_{f}" icon="icon_{l}"><Configuration id="accent" optionId="red"/><Configuration id="layout" optionId="{l}"/><Configuration id="panel" optionId="forecast"/><Configuration id="labels" optionId="words"/></Flavor>'
conf += "</Flavors>"

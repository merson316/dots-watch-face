# Dots watch face: development notes

A Watch Face Format (WFF) 5 digital face for the 45 mm Pixel Watch 5: Wear OS 7, API 37, 456 x 456 round.
It is XML and images only, with no app code. All four layouts are built: Ring, Modules, Giant and Hourly.
A fifth, Matrix, was removed on 2026-12-28: it looked too much like the others and nothing stood out. Its last version is in commit `c1b64e8`.

## Still open

- Check always-on for all layouts on the watch: it was off in the watch's settings when Giant and Hourly were checked.
- Check the Row labels setting on the watch.
- Check the assumptions below that are not marked as confirmed.
- Before any Play release, make a private signing key. Release builds are unsigned until then. `dots-test.keystore` is public by design.

## Build, install and test

1. Run `./check.sh`. It clones google/watchface (a fixed version) into `.wff-tools`, checks that the generated files are up to date, runs Google's format validator, builds the debug APK, then runs Google's memory check.
2. Install it on a Wear OS 7 emulator or the watch, and make it the current face:

   ```
   adb install -r watchface/build/outputs/apk/debug/watchface-debug.apk
   adb shell am broadcast -a com.google.android.wearable.app.DEBUG_SURFACE --es operation set-watchface --es watchFaceId io.github.merson316.dots
   ```
3. Work through `docs/testing.md`. Take a screenshot of each layout, awake and always-on.
4. Report results, and fix what fails first.

Emulator: any Wear OS 7 (API 37) image, on a large round profile. In a VM it needs nested virtualisation (`/dev/kvm` present). If that is missing, test on a watch over Wi-Fi.

## What the tests showed

Checked on 2026-12-25, on a Wear OS 7.0 (API 37) emulator at 456 x 456:
- `./check.sh` passes: validator, debug build and memory check.
- Ring with the five panels of that time, and Modules, draw awake and always-on. Each was tested as a build with other defaults, not through the editor.
- The original build was rejected: only one setting may list `complicationSlotIds`. Slot 1 is now listed under both layouts, not under Panel.

Fixed after that test, and confirmed on the emulator:
- `[MOON_PHASE_POSITION]` is a decimal from 0 to 28 (such as 15.917), so it is rounded before it picks an image.
- The battery sends plain `84`. Slot 2 adds the % sign to a bare number that is close to `[BATTERY_PERCENT]`.
- The system step provider only offers SHORT_TEXT, so slot 4 starts with that type and has no ring. The ring still draws for apps that send GOAL_PROGRESS or RANGED_VALUE.
- A slot clips its drawing to its bounds. The bounds of slot 1 now hold the whole disc.

Tap areas (`tap` in `face/kit.py`): the face draws the weather rows and panels itself, so each has its own `Launch`.
Weather rows, Hours, Moon and the Modules date line open the Pixel weather app by its component name, because WFF has no weather shortcut.
Month and Day use the `CALENDAR` shortcut. Steps opens the health app's Today screen, also by component name (read from a Pixel Watch 5). The emulator has neither app: the log showed the right targets. When testing taps, wake the
screen first, and note that HOME or BACK on the face opens the launcher.

System icons on a real Pixel Watch 5 (Wear OS 7.0), which differ from the emulator (that shows them all at 6 o'clock, over the ring):
- Status icons sit at 12 o'clock, one at a time: airplane mode wins over Do Not Disturb. A face can't detect either.
- Unread notifications show a bar at the bottom edge. The ring opens there when `[UNREAD_NOTIFICATION_COUNT]` is above 0. This gap is wanted, as a pointer.
- Battery saver shows no icon, and a face can't detect it. It turns on at 15% on the test watch, so from 15% down, and not while charging, Ring and Hourly show
  "9% low" in the accent colour. Modules and Giant only use the colour.
- At a Glance (Pixel Watch 4 and 5) draws over any face when it has something to say: an icon at x 199-257, y 381-441, or with text a curved
  band along the bottom edge, between radius 153 and 213. Measured on published pictures of the smaller watch, not on a 45 mm one. A face can't detect it.
  It covers Google's own faces too. The layouts don't make room for it, on purpose, because it can't be detected.
- `design/draw_watch_icons.py` draws the face with these icons in place. Use it, not the emulator, to judge them.

Forecast, Rain and Steps were drawn by Google's renderer with fixed values put in place of the sources, because the emulator has no weather.
Confirmed on the watch: Forecast matches the weather app with the right day letters, Steps shows a percentage, the Panel setting works, and the stray
dots after the time have not come back.

Checked on the watch on 2026-12-28, awake: Giant and Hourly draw correctly, with live weather.
When a layout is picked, the watch first sends a stand-in value. Hourly then showed the steps without "steps" until the number changed.
`HASIC` in `face/slots.py` fixes that: the label now shows up by itself (confirmed on the watch).

Live weather and the Hours caption (coldest to warmest) work on the watch. Taps and the rain timing work too. Taps open the front page of the weather app: it
has no other screen that a face can open, and `Launch` can't pass a place within an app.
The watch's screenshots are 480 x 480. The face is designed in 456 units and scales up.

Local setup: SDK in `~/Android/Sdk`, an AVD with the name `dots_wear7`, Python in `.venv`. Start the emulator with
`emulator -avd dots_wear7 -no-window -no-audio -gpu swiftshader_indirect`, then `adb shell dumpsys battery unplug`, or the charging screen hides the face.

## Riskiest assumptions

| Assumption | If it is wrong |
|---|---|
| `complicationSlotIds` hides a slot when its option is not selected | Slots also guard their drawing by layout, so they go blank instead. The editor would still list them. |
| `childSettingIds="panel"` shows Panel for Ring only | Cosmetic. Panel has no effect in Modules. |
| A `0.1 N` dash with round caps draws separate round dots (confirmed on the emulator) | Swap to images, or an arc with `renderMode="MASK"` over a dot image |
| `WEATHER.HOURS.1` is the next hour | Shift the index in the Hours panel |
| `WEATHER.DAYS.1` is tomorrow (confirmed on the watch), and the watch supplies day 5, which only Rain uses | Shift the index in Forecast and Rain. Missing days are left out. |

The watch supplies `[STEP_PERCENT]` (confirmed). The emulator gives 0 for all step sources, so Steps shows "no data" there.

## Design rules

- Digital, dense with data, modern. Black background, never a light one.
- Eight accent colours: red (default), amber, green, blue, white, purple, pink and teal.
- The accent marks "now" only: live second, today, this hour, heart rate, battery gauge, and the step count once the goal is reached (10,000 if the watch
  does not share its goal; only when Row labels is Words, as the face can't tell which app is in the row). Exception, on purpose: Forecast colours each day by its weather
  (yellow sun, blue rain, grey cloud, white snow, purple storm), also in always-on, dimmed. Today is the first column, with its letter in the accent colour.
  Rain uses the same blue and white for later days.
- The watch gives one chance for all precipitation. The word "rain" or "snow" comes from the conditions: whichever is first, now or in the next five hours.
  When it is dry now, the weather row says when it starts, such as "rain 2h", and the row below says "chance".
  When it is wet now, it says when that stops ("dry 2h"). With no rain or snow near, the chance row turns into "7 UV" from UV 6, or today's high at 0%.
  Today's high also takes its place when it is wet now and for the next five hours, because a chance says nothing then.
- Ring's panel (centred on x = 128) and rows (203 to 389) line up with the edges of the time. The watch has sent steps as "6482" and, after
  the December update, with a space ("6 482"). `SV` in `face/slots.py` leaves out a comma or space.
- A Pixel Watch sends steps and heart rate with an icon and no title (the emulator sends titles). A face can't see which app fills a slot, so the setting
  Row labels decides: Words writes "steps" and "bpm" next to any app that sends no title, Icons shows the app's icon.
- The time is always 5 x 7 dot digits. Small values are JetBrains Mono, 20 px or larger, shrinking only when space is tight.
- No large weather icon.
- Always-on: thinner dots, time, date and panel only. Limits are 15% of pixels lit and 10 MB of images.
- One face with four layouts. Ring's panel is Month, Day, Moon, Hours, Forecast (default), Rain, Steps or Complication.

## Slots

WFF allows eight per face in total, and each has one fixed position, so layouts share them. All eight are allocated.

| Slot | x, y, w, h | Ring | Modules | Giant | Hourly | Default |
|---|---|---|---|---|---|---|
| 1 left | 54, 214, 144, 124 | panel | yes | | | HEART_RATE |
| 2 bottom | 104, 350, 248, 72 (Ring draws the gauge 18 lower than Modules) | yes | yes | | yes | WATCH_BATTERY |
| 3 middle | 197, 230, 100, 100 | | yes | | | SUNRISE_SUNSET |
| 4 right | 305, 230, 100, 100 | | yes | yes | | STEP_COUNT |
| 5 lower_row | 203, 313, 186, 36 | yes | | | yes | HEART_RATE |
| 6 upper_row | 203, 278, 186, 36 | yes | | | | STEP_COUNT |
| 7 lower_left | 48, 313, 155, 36 | | | | yes | STEP_COUNT |
| 8 side | 324, 166, 100, 58 | | | yes | | HEART_RATE |

Weather, rain and the hourly chart are drawn by the face, because there is no default weather provider.

Giant and Hourly differ from the first mock-ups in `L.py`:
- Giant: draws its battery itself, because slot 2 would cover the minutes. Rows as in Ring, with the label under the value.
- Hourly: now and eight hours, the most that the watch supplies (the mock-up had ten). Coloured by weather, like Forecast, but clear hours after dark are pale blue.

## Changing the face

`watchface.xml` and the images are generated. Edit the generator (`design/wff.py` and `design/face/`), not the XML, or the next run overwrites your change.

```
cd design
pip install -r requirements.txt
python3 wff.py                 # writes XML, images and strings
python3 draw_layouts.py        # layouts.png
python3 draw_edge_cases.py     # edge_cases.png
```

- `wff.py`: the generator. It joins the parts in `face/` and writes the files. Keep its import order: it numbers the conditions in the XML.
- `face/`: `ring`, `modules`, `giant` and `hourly` are the layouts. `panels` is Ring's panels, `weather` the weather words and rows,
  `slots` the complications, `settings` the options and strings, `images` the dot fonts, `kit` the shared XML helpers.
- A change that should not alter the face: run `wff.py`, then `git status` must show nothing changed under `watchface/`.
- `L.py`: first mock-ups. `face/` still imports the digits, the moon, `path` and the panel names from it.
- `s.py`, `d.py`, `g.py`: dot fonts and helpers inherited from the mock-ups.
- `draw_new.py`: Giant and Hourly with edge cases (new_layouts.png).
- The icons and the preview are drawn by `sim.py` at the end of `wff.py`.
- `draw_watch_icons.py`: preview with the Pixel Watch's own icons.
- `check_fresh.py`: used by `check.sh`. Fails when the generator was changed but not run.
- `sim.py`: approximate renderer. It uses the fonts in `design/fonts`, not the system's. Google's renderer wins any disagreement.

Performance, measured on the emulator on 2026-12-26 (renderer CPU, ms per second, awake):
- Ring redraws the whole screen every second, so what the panel costs counts each time. Dashed lines were the expensive part: with images instead
  (fonts `bar`, `row16`, `row22`, image `track`) Ring went from 21-31 to 8-10. Always-on draws once a minute and keeps the dashes.
- Modules, Giant and Hourly draw nothing between minutes. Layouts that aren't selected cost nothing but load time.
- Long expressions cost load time only: the file is parsed about 11 times when the face is set.
- Always-on: 1.4 to 3% average pixel level, limit 15%. Giant's minutes are dimmed there, as the largest lit area.

The README pictures in `docs/images` are emulator screenshots of builds with fixed weather. Retake them when a layout changes.

XML gotchas already hit:
- Whitespace inside `Font`, `Upper` or `Lower` becomes visible text. The generator strips it.
- In a `Condition` with several cases, the renderer showed the default when an earlier case stopped being true, even if a later case was true. Nest them instead: `cond` in `face/kit.py` does it for you.
- `ListConfiguration` can't sit directly inside `Complication` or `ListOption`. Wrap it in a `Group`.

# Dots

A digital watch face for Wear OS 7, drawn in dots. One face, five layouts, eight colours.

![The five layouts: Ring, Modules, Matrix, Giant and Hourly](docs/images/layouts.png)

It is made with Google's [Watch Face Format](https://developer.android.com/training/wearables/wff) version 5: XML and images, with no app code.

## Layouts

| | |
|---|---|
| **Ring** | Seconds around the edge, a panel of your choice on the left, and weather, steps and heart rate on the right |
| **Modules** | The time in a pill, with four slots for your apps below it |
| **Matrix** | Everything on one grid of dots, with the seconds going round the edge |
| **Giant** | Hours and minutes as large as they fit |
| **Hourly** | Temperatures for this hour and the next eight, coloured by weather |

### Ring's panel

![Ring with each of its eight panels](docs/images/panels.png)

- **Forecast**: today and the next four days. Yellow is sun, blue is rain, grey is cloud, white is snow and purple is a storm.
- **Rain**: the chance of rain or snow, today and the next five days
- **Hours**: the temperature over the next hours
- **Steps**: progress to your step goal
- **Month**, **Day** and **Moon**: how far along each one is
- **Complication**: a value from any app

### Colours

![Giant in red, amber, green, blue, white, purple, pink and teal](docs/images/colours.png)

### Always-on

Thinner, dimmer dots, and only the time, the date and the panel or chart.

![The five layouts in always-on](docs/images/always-on.png)

The pictures are from the Wear OS emulator, with sample weather and activity data.

## Small things it does

- Says when rain or snow starts ("rain 2h") and when it stops ("dry 2h").
- Swaps the rain chance for the UV index or today's high when that tells you more.
- Turns the step count to your colour when you reach your goal.
- Opens the ring at the bottom when you have unread notifications (Ring).
- Shows "9% low" in your colour when the battery is at 15% or less (Ring and Hourly).
- Opens the weather, calendar or health app when you tap the matching part.

## What you need

A watch with **Wear OS 7 (API 37)** or newer. It is designed for the 45 mm Pixel Watch 5, the only watch it has been used on.
Other round watches should scale it, but that is untested. The weather and health taps open the Pixel Watch's own apps.

The face's own words are in English only.

## Install

There is no Play Store version. Build the APK and install it over Wi-Fi.

1. Install JDK 17 or newer and the Android SDK, set `ANDROID_HOME`, then build:

   ```
   ./gradlew assembleDebug
   ```
2. On the watch, open Settings and tap the build number seven times to unlock Developer options.
3. In Developer options, turn on Wireless debugging and choose to pair a new device.
4. On a computer on the same network, use the addresses that the watch shows. The two ports are different numbers.

   ```
   adb pair WATCH_IP:PAIRING_PORT
   adb connect WATCH_IP:CONNECT_PORT
   adb install -r watchface/build/outputs/apk/debug/watchface-debug.apk
   ```
5. Touch and hold the current face, swipe to the end, add a face and pick Dots.
6. To change the layout, panel, colour or apps, touch and hold the face and edit it.

If `adb` says "more than one device", add `-s WATCH_IP:CONNECT_PORT` after `adb`.

## Known limits

- A watch face can't tell which app fills a slot. Slots that start as heart rate (Left and Lower row) keep the accent colour whatever you put in them.
- If the steps and heart rate rows have the wrong words next to another app, set **Row labels** to Icons.
- At a Glance on the Pixel Watch draws over the bottom of any face. A face can't detect it, so Dots doesn't move out of its way.
- The face may stutter for a few seconds while it loads, right after you select it.

## Change it

The XML and images are generated. Edit `design/wff.py` or the parts in `design/face/`, not `watchface.xml`, then run:

```
python3 -m venv .venv
.venv/bin/pip install -r design/requirements.txt
.venv/bin/python design/wff.py
./check.sh
```

`check.sh` checks that the generated files are up to date, builds the APK, and runs Google's format validator and memory check.

| Path | What it is |
|---|---|
| `design/` | The generator, and scripts that draw previews |
| `watchface/` | The generated face |
| `docs/testing.md` | What to check on a watch |
| `CLAUDE.md` | Development notes: design rules, slots, and Watch Face Format quirks |

Debug builds are signed with `dots-test.keystore`, a throwaway key that is public on purpose. Use your own private key to publish anything.

## Licence and credits

Dots is under the [MIT licence](LICENSE). The font is not part of that: the small text is [JetBrains Mono](https://github.com/JetBrains/JetBrainsMono), under the [SIL Open Font License](licences/JetBrainsMono-OFL.txt).

This is a personal project. It is not made or endorsed by Google. Pixel Watch and Wear OS are trademarks of Google LLC.

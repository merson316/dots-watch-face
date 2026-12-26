# Dots watch face

A Watch Face Format 5 face for the 45 mm Pixel Watch 5 (Wear OS 7).
Five layouts: Ring, Modules, Matrix, Giant and Hourly.

## Install the ready-made APK

1. On the watch, open Settings and tap the build number seven times to unlock Developer options.
2. In Developer options, turn on Wireless debugging and choose to pair a new device.
3. On a computer on the same network, using the addresses the watch shows:

   ```
   adb pair WATCH_IP:PAIRING_PORT
   adb connect WATCH_IP:CONNECT_PORT
   adb install -r watchface-debug.apk
   ```

   The pairing port and the connect port are different numbers.
4. Touch and hold the current face, swipe to the end, add a face and pick Dots.

## Build it yourself

Needs JDK 17 or newer and the Android SDK, with `ANDROID_HOME` set.

```
./gradlew assembleDebug
adb install -r watchface/build/outputs/apk/debug/watchface-debug.apk
```

Or run `./check.sh`, which also checks that the generated files are up to date and runs Google's validator and memory check.

Both builds use `dots-test.keystore`, so one installs over the other.
It is a throwaway key with its password in the build file. Make a new, private key before publishing.

## What to check on the watch

- [ ] The face installs and shows the time in dots.
- [ ] Changing Layout switches between all five layouts.
- [ ] Ring offers Upper row, Lower row and Bottom.
- [ ] Panel appears as a setting for Ring only.
- [ ] Ring also lists the Left slot. It only shows when Panel is Complication.
- [ ] Modules and Matrix offer four slots: Left, Middle, Right, Bottom. Giant offers Right and Side. Hourly offers Bottom, Lower row and Lower left.
- [ ] Matrix: a dot goes round the edge with the seconds. The sunset and step numbers are large enough to read.
- [ ] Hourly: nine columns with the right hours below, and pale blue for clear hours after dark.
- [ ] The seconds ring and battery gauge draw as separate round dots.
- [ ] The time, date and panel stay in place, thinner and dimmer, in always-on.
- [ ] The rows are easy enough to tap on the wrist.
- [ ] Weather rows, Hours, Moon and the Modules date line open the weather app. Month and Day open the calendar. Steps opens the health app.

If the face does not appear, or something looks wrong, this log helps:

```
adb logcat -d | grep -iE "watchface|dwf|com.dots"
```

## Known limits

- A complication does not say which app it came from. Slots that start as heart rate
  (Left and Lower row) keep the accent colour whatever you put in them.
- Labels and icons come from each app, so wording may differ from the style guide.

## Where things are

- `watchface/src/main/res/raw/watchface.xml`: the face itself
- `watchface/src/main/res/drawable-nodpi`: dot digits, moon phases, editor icons
- `design`: the generator that writes the XML and images
- `CLAUDE.md`: handover notes for development
- `licences`: JetBrains Mono licence (SIL Open Font License)

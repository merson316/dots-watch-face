# What to check on a watch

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
adb logcat -d | grep -iE "watchface|dwf|merson316.dots"
```

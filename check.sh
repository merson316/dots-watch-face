#!/usr/bin/env bash
# Builds the face and runs Google's own validator and memory check on it.
# Needs: git, JDK 17+, Android SDK with ANDROID_HOME set.
set -euo pipefail
cd "$(dirname "$0")"
root="$PWD"
tools="$root/.wff-tools"
xml="watchface/src/main/res/raw/watchface.xml"
apk="watchface/build/outputs/apk/debug/watchface-debug.apk"

[ -d "$tools" ] || git clone --depth 1 https://github.com/google/watchface "$tools"

echo "== 1/3 Format validator"
(cd "$tools/third_party/wff" && ./gradlew -q :specification:validator:executable-jar)
java -jar "$tools/third_party/wff/specification/validator/build/libs/wff-validator.jar" 5 "$xml"

echo "== 2/3 Build"
./gradlew assembleDebug

echo "== 3/3 Memory footprint"
(cd "$tools/play-validations" && ./gradlew -q :memory-footprint:executable-jar)
java -jar "$tools/play-validations/memory-footprint/build/libs/memory-footprint.jar" \
  --watch-face "$apk" \
  --ambient-limit-mb 10 --active-limit-mb 100 \
  --apply-v1-offload-limitations --estimate-optimization

echo "All checks finished. APK: $apk"

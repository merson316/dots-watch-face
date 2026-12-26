#!/usr/bin/env bash
# Builds the face and runs Google's own validator and memory check on it.
# Needs: git, JDK 17+, Android SDK (ANDROID_HOME, or ~/Android/Sdk), and Python with design/requirements.txt (in .venv, or python3).
set -euo pipefail
cd "$(dirname "$0")"
root="$PWD"
tools="$root/.wff-tools"
# Google's tools ship Gradle 8.9, which does not run on Java 25, so they are built with this project's Gradle.
export ANDROID_HOME="${ANDROID_HOME:-$HOME/Android/Sdk}"
xml="watchface/src/main/res/raw/watchface.xml"
apk="watchface/build/outputs/apk/debug/watchface-debug.apk"

# A fixed version of Google's tools, so that a check gives the same answer everywhere. Raise it on purpose.
tools_commit=766d564fa2e3ae80c6ef3712f1323f08a1cae439
[ -d "$tools" ] || git clone --depth 1 https://github.com/google/watchface "$tools"
if [ "$(git -C "$tools" rev-parse HEAD)" != "$tools_commit" ]; then
  git -C "$tools" fetch --depth 1 origin "$tools_commit"
  git -C "$tools" checkout -q "$tools_commit"
fi

echo "== 0/3 Generated files"
python="$root/.venv/bin/python"; [ -x "$python" ] || python=python3
"$python" design/check_fresh.py

echo "== 1/3 Format validator"
./gradlew -q -p "$tools/third_party/wff" :specification:validator:executable-jar
java -jar "$tools/third_party/wff/specification/validator/build/libs/wff-validator.jar" 5 "$xml"

echo "== 2/3 Build"
./gradlew assembleDebug

echo "== 3/3 Memory footprint"
./gradlew -q -p "$tools/play-validations" :memory-footprint:executable-jar
java -jar "$tools/play-validations/memory-footprint/build/libs/memory-footprint.jar" \
  --watch-face "$apk" \
  --ambient-limit-mb 10 --active-limit-mb 100 \
  --apply-v1-offload-limitations --estimate-optimization

echo "All checks finished. APK: $apk"

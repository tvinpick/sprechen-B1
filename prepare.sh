#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p local
cd local
fetch(){
  if [ ! -f "$1" ]; then
    curl -fsSL --retry 2 -o "$1.part" "$3"
    mv "$1.part" "$1"
  fi
  echo "$2  $1" | sha256sum --check
}
fetch tools.zip bd3a4966912eb8b30ed0d00b0cda6b6543b949d5ffe00bea54c04c81e1561d88 https://dl.google.com/android/repository/build-tools_r35_linux.zip
fetch platform.zip 0988cacad01b38a18a47bac14a0695f246bc76c1b06c0eeb8eb0dc825ab0c8e0 https://dl.google.com/android/repository/platform-35_r02.zip
if [[ "${1:-all}" != text ]]; then
fetch vosk.zip b7e53c90b1f0a38456f4cd62b366ecd58803cd97cd42b06438e2c131713d5e43 https://alphacephei.com/vosk/models/vosk-model-small-de-0.15.zip
fetch vosk.aar e3b82bb877753569f5e5f007807e4bc6165c34ba04e772d1df93552af0d27ffa https://repo.maven.apache.org/maven2/com/alphacephei/vosk-android/0.3.47/vosk-android-0.3.47.aar
fetch jna.aar 3a03daf5a7212201c3a9b44f734dfc9babb3addcb5cbfa639f9f535e887925c0 https://repo.maven.apache.org/maven2/net/java/dev/jna/jna/5.13.0/jna-5.13.0.aar
fi
unzip -qo tools.zip
unzip -qo platform.zip '*/android.jar'
if [[ "${1:-all}" != text ]]; then
for i in vosk jna;do unzip -p "$i.aar" classes.jar >"$i.jar";done
fi
if [ ! -f testkey.p12 ]; then
 keytool -genkeypair -keystore testkey.p12 -alias sprechzeit -keyalg RSA -keysize 2048 -validity 9200 -dname "CN=Sprechzeit Private Test" -storepass localtest -keypass localtest
fi
cd ..
bash study/build.sh "${1:-all}"

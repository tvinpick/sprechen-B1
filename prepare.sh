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
unzip -qo tools.zip
unzip -qo platform.zip '*/android.jar'
if [ ! -f testkey.p12 ]; then
 keytool -genkeypair -keystore testkey.p12 -alias sprechzeit -keyalg RSA -keysize 2048 -validity 9200 -dname "CN=Sprechzeit Private Test" -storepass localtest -keypass localtest
fi
cd ..
bash study/build.sh

#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p local
cd local
fetch(){
  if [ ! -f "$1" ]; then
    curl -fsSL --retry 8 --retry-delay 15 --retry-all-errors -o "$1.part" "$3"
    mv "$1.part" "$1"
  fi
  echo "$2  $1" | sha256sum --check
}
fetch tools.zip bd3a4966912eb8b30ed0d00b0cda6b6543b949d5ffe00bea54c04c81e1561d88 https://dl.google.com/android/repository/build-tools_r35_linux.zip
fetch platform.zip 0988cacad01b38a18a47bac14a0695f246bc76c1b06c0eeb8eb0dc825ab0c8e0 https://dl.google.com/android/repository/platform-35_r02.zip
sherpa=https://github.com/k2-fsa/sherpa-onnx/releases/download
fetch asr.tar.bz2 9e27b783c20e67b0d0f13a258c1861fce199917c969d9176a438bee38df64962 $sherpa/asr-models/sherpa-onnx-streaming-zipformer-de-kroko-2025-08-06.tar.bz2
fetch sherpa.aar b22c3fc1b6a45666d28892bb2f7694beeb77a8362d7ebd77c1a5431ec9435471 $sherpa/v1.13.8/sherpa-onnx-static-link-onnxruntime-1.13.8.aar
fetch kotlin.jar f9cdcdbff1f5de85380ae526977e683726c2aa42db1ed6e6e50ae89e496e95fd https://repo.maven.apache.org/maven2/org/jetbrains/kotlin/kotlin-stdlib/1.9.25/kotlin-stdlib-1.9.25.jar
unzip -p sherpa.aar classes.jar > sherpa.jar
mkdir -p asr && tar -xjf asr.tar.bz2 -C asr --strip-components 1
unzip -qo tools.zip
unzip -qo platform.zip '*/android.jar'
if [ ! -f testkey.p12 ]; then
 keytool -genkeypair -keystore testkey.p12 -alias sprechzeit -keyalg RSA -keysize 2048 -validity 9200 -dname "CN=Sprechzeit Private Test" -storepass localtest -keypass localtest
fi
cd ..
bash study/build.sh

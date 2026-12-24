#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
t=local/android-15
a=local/android-35/android.jar
python3 study/data.py
node study/speech.js
python3 study/voice.py check
mkdir -p final build
# make_apk OUT ABI [aapt2 options]
make_apk(){
  local out="$1" abi="$2" d="build/reader-$2" cp=local/sherpa.jar:local/kotlin.jar
  shift 2
  rm -rf "$d"
  mkdir -p "$d"/{classes,dex}
  "$t/aapt2" compile --dir study/res -o "$d/res.zip"
  "$t/aapt2" link "$@" -I "$a" --manifest study/android/AndroidManifest.xml -o "$d/base.apk" "$d/res.zip"
  java -m jdk.compiler/com.sun.tools.javac.Main -encoding UTF-8 -source 8 -target 8 -bootclasspath "$a:$t/core-lambda-stubs.jar" -cp "$cp" -d "$d/classes" study/android/*.java
  java -m jdk.jartool/sun.tools.jar.Main cf "$d/main.jar" -C "$d/classes" .
  "$t/d8" --min-api 28 --lib "$a" --output "$d/dex" "$d/main.jar" local/sherpa.jar local/kotlin.jar
  python3 - "$d" "$abi" <<'PY'
from pathlib import Path
import sys,zipfile,shutil,json
d,abi=Path(sys.argv[1]),sys.argv[2]
shutil.copy(d/'base.apk',d/'unsigned.apk')
with zipfile.ZipFile(d/'unsigned.apk','a',zipfile.ZIP_DEFLATED) as z:
    z.write(d/'dex/classes.dex','classes.dex')
    z.write('final/B1-Themen.html','assets/reader.html')
    z.write('src/www/OFL.txt','assets/notices/OFL.txt')
    for f in sorted(Path('src/notices').glob('*.txt')):z.write(f,'assets/notices/'+f.name)
    for name in ('encoder.onnx','decoder.onnx','joiner.onnx','tokens.txt'):z.write('local/asr/'+name,'assets/asr/'+name)
    with zipfile.ZipFile('local/sherpa.aar') as lib:
        for item in lib.namelist():
            if item.startswith('jni/'+abi+'/') and item.endswith('.so'):z.writestr('lib/'+item[4:],lib.read(item))
    # MediaPlayer opens recordings by offset, so they must stay uncompressed.
    for k in sorted(json.loads(Path('build/speech.json').read_text())):
        z.write('local/voice/'+k+'.ogg','assets/voice/'+k+'.ogg',compress_type=zipfile.ZIP_STORED)
PY
  "$t/zipalign" -f -p 4 "$d/unsigned.apk" "$d/aligned.apk"
  "$t/apksigner" sign --ks local/testkey.p12 --ks-pass pass:localtest --v4-signing-enabled false --out "$out" "$d/aligned.apk"
  "$t/apksigner" verify --verbose "$out"
}
make_apk final/B1-Themen.apk arm64-v8a
# The same code for the emulator in tests/device.py
if [ -n "${EMULATOR:-}" ]; then make_apk build/emulator.apk x86_64 --debug-mode; fi
"$t/aapt2" dump badging final/B1-Themen.apk | grep -E "^package|uses-permission|application-label:"
ls -lh final build/*.apk 2>/dev/null || true

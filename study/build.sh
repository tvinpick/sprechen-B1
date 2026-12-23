#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
mode=${1:-all}
t=local/android-15
a=local/android-35/android.jar
mkdir -p final
python3 study/data.py
make_reader(){
  local edition="$1" d="build/reader-$1" out=final/B1-Themen.apk
  local jars=() code=(study/android/BookActivity.java) cp=()
  rm -rf "$d"
  mkdir -p "$d"/{classes,dex}
  python3 - "$edition" "$d" <<'PY'
from pathlib import Path
import sys
plus=sys.argv[1]=='plus'
base=Path(sys.argv[2])
text=Path('study/android/AndroidManifest.xml').read_text()
if plus:
    text=text.replace('versionCode="5"','versionCode="6"').replace('versionName="3.2"','versionName="3.2+"').replace('B1 Темы','B1 Темы +')
    text=text.replace('<!--AUDIO-->','<uses-permission android:name="android.permission.RECORD_AUDIO"/><uses-feature android:name="android.hardware.microphone" android:required="false"/>')
    text=text.replace('<!--TRAINING-->','\n'.join('<activity android:name="de.sprechzeit.b1.duo.'+name+'Activity" android:exported="false" android:configChanges="orientation|screenSize|smallestScreenSize|keyboardHidden|uiMode" android:windowSoftInputMode="adjustResize"/>' for name in ('Main','Talk')))
(base/'AndroidManifest.xml').write_text(text)
(base/'BuildMode.java').write_text('package de.sprechzeit.b1.praxis;\nfinal class BuildMode {static final boolean PLUS='+str(plus).lower()+';}\n')
PY
  if [[ "$edition" == plus ]]; then
    jars=(local/vosk.jar local/jna.jar)
    code+=(src/java/*.java)
    cp=(-cp local/vosk.jar:local/jna.jar)
    out=final/B1-Themen-Plus.apk
  fi
  "$t/aapt2" compile --dir study/res -o "$d/res.zip"
  "$t/aapt2" link -I "$a" --manifest "$d/AndroidManifest.xml" -o "$d/base.apk" "$d/res.zip"
  java -m jdk.compiler/com.sun.tools.javac.Main -encoding UTF-8 -source 8 -target 8 -bootclasspath "$a:$t/core-lambda-stubs.jar" "${cp[@]}" -d "$d/classes" "${code[@]}" "$d/BuildMode.java"
  java -m jdk.jartool/sun.tools.jar.Main cf "$d/main.jar" -C "$d/classes" .
  "$t/d8" --min-api 28 --lib "$a" --output "$d/dex" "$d/main.jar" "${jars[@]}"
  python3 - "$edition" "$d" <<'PY'
from pathlib import Path
import sys,zipfile,shutil
plus=sys.argv[1]=='plus'
d=Path(sys.argv[2])
shutil.copy(d/'base.apk',d/'unsigned.apk')
with zipfile.ZipFile(d/'unsigned.apk','a',zipfile.ZIP_DEFLATED) as z:
 z.write(d/'dex/classes.dex','classes.dex')
 z.write('final/B1-Themen.html','assets/reader.html')
 if not plus:
  z.write('src/www/OFL.txt','assets/www/OFL.txt')
  z.writestr('assets/notices/Info.txt','\n'.join(x for i,x in enumerate(Path('src/notices/Info.txt').read_text().splitlines()) if i==0 or i>3))
 else:
  z.write('local/vosk.zip','assets/model.zip',compress_type=zipfile.ZIP_STORED)
  for folder in ['www','notices']:
   for f in sorted(Path('src',folder).rglob('*')):
    if f.is_file(): z.write(f,"assets/"+str(f.relative_to('src')),compress_type=0 if f.suffix in ('.jpg','.mp3') else 8)
  for f in ['vosk','jna']:
   with zipfile.ZipFile('local/'+f+'.aar') as lib:
    for item in lib.namelist():
     if item.startswith(('jni/arm64-v8a/','jni/x86_64/')) and item.endswith('.so'):z.writestr('lib/'+item[4:],lib.read(item))
PY
  "$t/zipalign" -f -p 4 "$d/unsigned.apk" "$d/aligned.apk"
  "$t/apksigner" sign --ks local/testkey.p12 --ks-pass pass:localtest --v4-signing-enabled false --out "$out" "$d/aligned.apk"
  "$t/apksigner" verify --verbose "$out"
  ls -lh "$out"
}
case "$mode" in
 text) make_reader text;;
 plus) make_reader plus;;
 all) make_reader text; make_reader plus;;
 *) echo "Use text, plus or all"; exit 1;;
esac

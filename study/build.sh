#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
t=local/android-15
a=local/android-35/android.jar
d=build/reader
python3 study/data.py
node study/speech.js
python3 study/voice.py check
rm -rf "$d"
mkdir -p final "$d"/{classes,dex}
"$t/aapt2" compile --dir study/res -o "$d/res.zip"
"$t/aapt2" link -I "$a" --manifest study/android/AndroidManifest.xml -o "$d/base.apk" "$d/res.zip"
java -m jdk.compiler/com.sun.tools.javac.Main -encoding UTF-8 -source 8 -target 8 -bootclasspath "$a:$t/core-lambda-stubs.jar" -d "$d/classes" study/android/BookActivity.java
java -m jdk.jartool/sun.tools.jar.Main cf "$d/main.jar" -C "$d/classes" .
"$t/d8" --min-api 28 --lib "$a" --output "$d/dex" "$d/main.jar"
python3 - "$d" <<'PY'
from pathlib import Path
import sys,zipfile,shutil,json
d=Path(sys.argv[1])
shutil.copy(d/'base.apk',d/'unsigned.apk')
with zipfile.ZipFile(d/'unsigned.apk','a',zipfile.ZIP_DEFLATED) as z:
    z.write(d/'dex/classes.dex','classes.dex')
    z.write('final/B1-Themen.html','assets/reader.html')
    z.write('src/www/OFL.txt','assets/notices/OFL.txt')
    z.write('src/notices/Fluent-Emoji-LICENSE.txt','assets/notices/Fluent-Emoji-LICENSE.txt')
    z.writestr('assets/notices/Info.txt','\n'.join(x for x in Path('src/notices/Info.txt').read_text().splitlines() if not x.startswith(('Vosk','Java Native'))))
    # MediaPlayer opens recordings by offset, so they must stay uncompressed.
    for k in sorted(json.loads(Path('build/speech.json').read_text())):
        z.write('local/voice/'+k+'.ogg','assets/voice/'+k+'.ogg',compress_type=zipfile.ZIP_STORED)
PY
"$t/zipalign" -f -p 4 "$d/unsigned.apk" "$d/aligned.apk"
"$t/apksigner" sign --ks local/testkey.p12 --ks-pass pass:localtest --v4-signing-enabled false --out final/B1-Themen.apk "$d/aligned.apk"
"$t/apksigner" verify --verbose final/B1-Themen.apk
"$t/aapt2" dump badging final/B1-Themen.apk | grep -E "^package|uses-permission|application-label:" 
ls -lh final

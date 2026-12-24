#!/bin/bash
set -eu
cp_test=local/jnafull.jar:local/vosk.jar:local/json.jar
mkdir -p build/test
java -m jdk.compiler/com.sun.tools.javac.Main -encoding UTF-8 -cp "$cp_test" -d build/test src/java/{Reply,VoiceGate}.java tests/ConversationTest.java
OPENBLAS_NUM_THREADS=1 java -Djna.library.path=$PWD/local/vosk-pkgs/vosk -cp "build/test:$cp_test" de.sprechzeit.b1.duo.ConversationTest

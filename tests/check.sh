#!/bin/bash
set -eu
mkdir -p build/test
java -m jdk.compiler/com.sun.tools.javac.Main -encoding UTF-8 -d build/test src/java/{Reply,VoiceGate}.java tests/Check.java
java -cp build/test de.sprechzeit.b1.duo.Check

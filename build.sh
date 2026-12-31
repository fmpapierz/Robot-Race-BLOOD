#!/bin/bash
# checks, tests and builds the engine: engine/*.blood -> build/engine.wasm     (BLOOD_BIN: the folder with the blood program)
export PATH=${BLOOD_BIN:-/home/claude/ext/blood-bin}:$PATH; cd "$(dirname "$0")"; python3 tools/io.py; mkdir -p build; cd engine
blood check 2>&1 | head -${1:-60}; [ ${PIPESTATUS[0]} = 0 ] || exit 1
blood build engine.root -o ../build/engine.wasm --emit cdylib --target wasm32-unknown-unknown 2>&1 | tail -4
# the small tests run on the plain sums, without the browser
T=$(mktemp -d); cp vec.blood math.blood trees.blood "$T"; printf 'Package {\n    name: "sums"\n    src: "."\n    deps: []\n    caps: []\n}\n' > "$T/package.blood"; (cd "$T" && blood test 2>&1 | tail -3); rm -rf "$T"

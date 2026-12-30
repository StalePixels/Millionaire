#!/bin/sh
# run.sh SCENARIO [SEED] [CASH]: a scenario of this folder. MILL_BUILD is debug or release.
# HARNESS is the folder of the pinesy harness.
: "${HARNESS:?the folder of the pinesy harness}"
MILL=$(cd "$(dirname "$0")/../.." && pwd); MILL_BUILD=${MILL_BUILD:-release}; export MILL MILL_BUILD
mkdir -p "$MILL/build/next"
[ -f "$MILL/build/next/tape.tzx" ] || cp "${MILL_TAPE:-$MILL/original/Millionaire (Currys).tzx}" "$MILL/build/next/tape.tzx"
export PINESY_HARNESS_PROBE="$MILL/test/next/probe.lua" MILL_MAP="$MILL/build/$MILL_BUILD/tmp/Millionaire.map" MILL_SEED="${2:-1984}" MILL_CASH="$3"
python3 "$HARNESS/run.py" "$MILL/test/next/$1.scn" | grep -v ' MATCH$' | grep -e '^run dir' -e FAIL -e there -e complete -e rror

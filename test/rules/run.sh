#!/bin/sh
# run.sh FIRST LAST: plays a game for each number in the original and in our rules, and
# compares the state at each question. Half of the games start with 500 pounds, and the
# others with more. MILL_ROM is the 16K ROM of a 48K Spectrum, MILL_JOBS how many run at
# the same time.
: "${MILL_ROM:?the ROM of a 48K Spectrum}"
top=$(cd "$(dirname "$0")/../.." && pwd); w="$top/build/test-rules"; mkdir -p "$w"; cd "$top" || exit 2
export MILL_TAPE="${MILL_TAPE:-$top/original/Millionaire (Currys).tzx}"
if [ "$1" = part ]; then
    n=$2; bad=0; asked=0; p="$w/part$2"
    while [ "$n" -le "$3" ]; do
        seed=$((n * 7919 % 65536)); cash=500
        case $((n % 8)) in 1) cash=30000;; 3) cash=90000;; 5) cash=180000;; 7) cash=400000;; esac
        keys=$("$w/replay" $seed auto $cash $((n / 8 % 12)))
        "$w/original" "$MILL_ROM" "$MILL_TAPE" $seed "$keys" $cash 2>&1 | grep -v '^end' > "$p.a"
        # The original goes on with a new game, and ours ends.
        "$w/replay" $seed "$keys" $cash | grep -v -e '^over' -e '^end' > "$p.b"
        asked=$((asked + $(wc -l < "$p.a")))
        if ! cmp -s "$p.a" "$p.b"; then
            bad=$((bad + 1)); echo "game $n differs: seed $seed cash $cash keys $keys"; diff "$p.a" "$p.b" | head -4
        fi
        n=$((n + 1))
    done
    echo "games $2 to $3: $asked questions, $bad differ"
    [ $bad = 0 ]; exit
fi
cc -O2 -Wall -o "$w/original" test/rules/original.c test/rules/z80.c -lm || exit 2
cc -O2 -Wall -o "$w/replay" test/rules/replay.c src/rules/game.c src/rules/month.c src/rules/sums.c || exit 2
cc -O2 -Wall -o "$w/sums" test/rules/sums.c || exit 2
"$w/original" "$MILL_ROM" "$MILL_TAPE" sums > "$w/sums.txt" && "$w/sums" "$w/sums.txt" || exit 1
n=$1
while [ "$n" -le "$2" ]; do
    m=$((n + 9)); [ $m -gt "$2" ] && m=$2
    echo "$n $m"; n=$((m + 1))
done | xargs -P "${MILL_JOBS:-12}" -L 1 "$0" part

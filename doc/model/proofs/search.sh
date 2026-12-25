#!/bin/bash
# Search every history of the two models, sound and with each defect planted.
#   search.sh <java> <tla2tools.jar> <work folder>
# It ran on Java 21 with TLA+ tools 1.8.0. The work folder sits outside the repository.
set -eu
java=$1; jar=$2; work=$3; here=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$work"; cp "$here"/*.tla "$work"; cd "$work"
order() { # name, checked at commit, rechecked, operations that free the unit, a cancelled order returns
  cat > "$1.cfg" <<C
SPECIFICATION Spec
CONSTANTS Units = {u1, u2}
 Orders = {o1, o2, o3}
 Slots = {s1, s2, s3}
 None = None
 Holds = {"ordered","paid","picked","shipped"}
 CheckedAtCommit = $2
 Rechecked = $3
 Frees = $4
 Reopen = $5
INVARIANTS OneOrder UnitIsFree
$6
C
}
twice() { # name, key of the request, note first, misfit outcome, outcome names each change, two changes
  cat > "$1.cfg" <<C
SPECIFICATION Spec
CONSTANTS Tries = 3
 Facts = {0, 1, 2}
 KeyOfRequest = $2
 NoteFirst = $3
 Misfit = $4
 NamesEach = $5
 Two = $6
INVARIANTS NeverTwice NothingHidden Accounted
C
}
both='{"cancel","expire"}'
order order_sound                TRUE  TRUE  "$both" FALSE "PROPERTY EndsStay"
order order_unique_only_at_read  FALSE TRUE  "$both" FALSE ""
order order_no_recheck           TRUE  FALSE "$both" FALSE ""
order order_expiry_keeps_unit    TRUE  TRUE  '{"cancel"}' FALSE ""
order order_shipping_frees_unit  TRUE  TRUE  '{"cancel","expire","ship"}' FALSE ""
order order_cancelled_returns    TRUE  TRUE  "$both" TRUE ""
twice change_two_sound           TRUE  TRUE  TRUE  TRUE  TRUE
twice change_key_per_attempt     FALSE TRUE  TRUE  TRUE  TRUE
twice change_note_after_acting   TRUE  FALSE TRUE  TRUE  TRUE
twice change_two_unnamed         TRUE  TRUE  TRUE  FALSE TRUE
twice change_one_sound           TRUE  TRUE  TRUE  FALSE FALSE
twice change_one_no_misfit       TRUE  TRUE  FALSE FALSE FALSE
for c in *.cfg; do n=${c%.cfg}; m=OneOrder; [[ $n == change_* ]] && m=TwoChanges
  mkdir -p "run_$n"; "$java" -XX:+UseParallelGC -Xmx2g -cp "$jar" tlc2.TLC -config "$c" -metadir "run_$n" -workers 2 -deadlock $m.tla > "$n.out" 2>&1 &
done; wait
for c in *.cfg; do n=${c%.cfg}; steps=$(grep -c '^State ' "$n.out" || true)
  if grep -q 'No error has been found' "$n.out"; then r="holds in all $(grep -E 'distinct states found' "$n.out" | tail -1 | sed -E 's/.*, ([0-9]+) distinct.*/\1/') states"
  else r="broken after $((steps - 1)) steps: $(grep -m1 -oE 'Invariant [A-Za-z]+ is violated' "$n.out" || echo "see $n.out")"; fi
  printf '%-28s %s\n' "$n" "$r"; done

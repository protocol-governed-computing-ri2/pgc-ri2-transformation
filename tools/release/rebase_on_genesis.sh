#!/usr/bin/env bash
# Rebase every later change request onto the current genesis, after a platform policy change.
#
#   bash pgc-ri2-transformation/tools/release/rebase_on_genesis.sh [<scratch folder>]
#
# A change to platform policy (a kind definition, a constitution, a platform ledger answer) reseals the
# genesis, so every release moves. Each CR_<n>_DIFF names its predecessor release by identity, and
# each federation CR_<n>_DIFF_WEB names the manifest version before it, so the next conform.sh run
# refuses them all. This script rebuilds each chain in a scratch store, as conform.sh builds it, and
# rebases each later change onto the release or version the scratch build just made:
#
# 1. the platform's genesis, in the scratch store;
# 2. for each member, release 0 from a copy of its dossier that holds CR_0 alone, then each later
#    release from a copy that holds one CR more, rebasing each diff onto the release before it with
#    check_ledger.py rebase, and projecting the member's last CR last, so its decision log holds
#    every CR. web_contacts, web_mail_client, web_wallet and web_shop build from their rules, which name no release,
#    so their releases only seal;
# 3. the federation, rebasing each version's diff onto the version before it.
#
# It changes only the header lines of the diffs and the ledgers projected from them, and the files
# the federation build regenerates. No approval moves: the package digests stay the same. Run it from
# the workspace root, on clean repositories, and never while conform.sh runs. Then run
# conform.sh --clean, and commit what it lists.
set -u
W=$(cd "$(dirname "$0")/../../.." && pwd)
S=${1:-$(mktemp -d "${TMPDIR:-/tmp}/rebase.XXXXXX")}
T=$W/pgc-ri2-transformation/tools
PL=$W/pgc-ri2-platforms/platforms/signed_federated
C=$W/pgc-ri2-conformance
MEMBERS=(web_fun)
rm -rf "$S"
mkdir -p "$S"
echo "scratch: $S"
python3 -I "$T/build.py" platform "$PL" --workspace "$W" --into "$S/into" | grep '^genesis' || { echo "the genesis does not seal"; exit 1; }

# a copy of a member that holds its dossier up to CR_<keep>, as conform.sh's cr_copy makes it
copy() {
  local into=$1 dom=$2 keep=$3 up k
  up=$(printf '%s' "$dom" | tr a-z A-Z)
  mkdir -p "$into"
  cp -R "$C/$dom" "$into/"
  rm -rf "$into/$dom"/implementation/*/target
  for k in 1 2 3 4 5 6 7 8 9; do
    [ $k -gt $keep ] && rm -rf "$into/$dom/dossier/change_requests/cr_$k" "$into/$dom"/dossier/CR_${k}_*
  done
  rm -rf "$into/$dom/registry" "$into/$dom/construction_proposals"
  mkdir -p "$into/$dom/registry" "$into/$dom/construction_proposals"
  sed -i.bak "/^  - cr: $((keep + 1))\$/,\$d" "$into/$dom/dossier/MANIFEST_$up.yaml"
  rm -f "$into/$dom/dossier/MANIFEST_$up.yaml.bak"
}

# one member's chain. It writes only its own dossier and its own scratch folders, so the members
# rebuild side by side, into one scratch store, as conform.sh builds them
rebase_member() {
  local dom=$1 up D last prev n extra out
  up=$(printf '%s' "$dom" | tr a-z A-Z)
  D=$C/$dom/dossier
  last=0
  for n in 1 2 3 4 5 6 7 8 9; do [ -d "$D/change_requests/cr_$n" ] && last=$n; done
  prev=""
  for n in $(seq 0 $last); do
    if [ $n -gt 0 ]; then
      python3 -I "$T/ledger/check_ledger.py" rebase "$D/CR_${n}_DIFF_$up.md" "$D/CR_$((n - 1))_FULL_DOMAIN_LEDGER_$up.md" "$prev" | tail -1
    fi
    python3 -I "$T/change_request/package_to_ledger.py" "$D/change_requests/cr_$n/CR_${n}_PARENT_$up.md" "$W/pgc-ri2-transformation" > /dev/null || exit 1
    copy "$S/$dom$n" "$dom" $n
    python3 -I "$T/change_request/package_to_ledger.py" "$S/$dom$n/$dom/dossier/change_requests/cr_$n/CR_${n}_PARENT_$up.md" "$W/pgc-ri2-transformation" > /dev/null || exit 1
    extra=()
    [ $n -gt 0 ] && extra=(--change "$S/$dom$n/$dom/dossier/CR_${n}_DIFF_$up.md" --predecessor "$prev")
    out=$(python3 -I "$T/build.py" domain "$S/$dom$n/$dom" --platform "$PL" --workspace "$W" --into "$S/into" --package "$S/r_$dom$n" ${extra[@]+"${extra[@]}"} 2>&1) || { printf '%s\n' "$out" | tail -8; exit 1; }
    prev=$S/r_$dom$n/$(ls "$S/r_$dom$n")
    echo "$dom release $n: $(printf '%s\n' "$out" | tail -1)"
  done
  # the last CR projects last, so the decision log holds every CR
  python3 -I "$T/change_request/package_to_ledger.py" "$D/change_requests/cr_$last/CR_${last}_PARENT_$up.md" "$W/pgc-ri2-transformation" > /dev/null || exit 1
}
pids=()
export PGC_MACHINES_BUILT=1
for dom in "${MEMBERS[@]}"; do
  (rebase_member "$dom") > "$S/$dom.log" 2>&1 &
  pids+=($!)
done
RULES=$T/rules
by_rules() {
  local dom=$1 n built=()
  shift
  for n in "$@"; do
    python3 -I "$RULES/generate.py" build "$C/$dom/dossier/change_requests/cr_$n" --ri2 "$W" --into "$S/$dom$n" > "$S/$dom.log" 2>&1 || { cat "$S/$dom.log"; exit 1; }
    built+=("$S/$dom$n")
  done
  python3 -I "$RULES/checks/seal_and_run.py" "$W" "$S/$dom" "${built[@]}" --store "$S/into" || { echo "$dom does not seal"; exit 1; }
}
by_rules web_contacts 0 1
by_rules web_mail_client 0
by_rules web_wallet 0
by_rules web_shop 0
bad=0
for k in "${!pids[@]}"; do
  wait "${pids[$k]}" || bad=1
  cat "$S/${MEMBERS[$k]}.log"
done
[ $bad = 0 ] || { echo "a member's chain does not rebuild"; exit 1; }

# the federation: each version's diff onto the version before it
F=$C/web/dossier
for _ in 1 2 3 4 5 6 7 8 9; do
  out=$(python3 -I "$T/build.py" federation "$C/web" --workspace "$W" --into "$S/into" 2>&1)
  d=$(printf '%s\n' "$out" | grep -o "CR_[0-9]*_DIFF_WEB.md" | head -1)
  if [ -z "$d" ]; then
    printf '%s\n' "$out" | grep -E "^manifest|so it is|refused"
    break
  fi
  k=${d#CR_}
  k=${k%%_*}
  v=$(python3 -I -c 'import json,sys; print(next(n["identity"] for n in json.load(open(sys.argv[1])) if n["name"] == f"web.{int(sys.argv[2]) - 1}@signed_federated.0:manifest"))' "$S/into/snapshots/names.json" "$k")
  python3 -I "$T/ledger/check_ledger.py" rebase "$F/$d" "$F/CR_$((k - 1))_FULL_FEDERATION_LEDGER_WEB.md" "$v" | tail -1
done
echo "rebased; now run: bash pgc-ri2-conformance/conform.sh --clean"

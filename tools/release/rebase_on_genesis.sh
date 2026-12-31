#!/usr/bin/env bash
# Rebase the federation's later change requests onto the current genesis, after a platform policy change.
#
#   bash pgc-ri2-transformation/tools/release/rebase_on_genesis.sh [<scratch folder>]
#
# A change to platform policy (a kind definition, a constitution, a platform ledger answer) reseals the
# genesis, so every release moves. Each federation CR_<n>_DIFF_WEB names the manifest version before it by
# identity, so the next conform.sh run refuses it. This script rebuilds the chain in a scratch store, as conform.sh
# builds it, and rebases each diff onto the version that the scratch build just made:
#
# 1. the platform's genesis, in the scratch store;
# 2. each domain's releases. They build from their rules, which name no release, so they only seal;
# 3. the federation, rebasing each version's diff onto the version before it.
#
# It changes only the header lines of the federation's diffs and the ledgers projected from them, and the files
# the federation build regenerates. No approval of a domain moves. Run it from
# the workspace root, on clean repositories, and never while conform.sh runs. Then run
# conform.sh --clean, and commit what it lists.
set -u
W=$(cd "$(dirname "$0")/../../.." && pwd)
S=${1:-$(mktemp -d "${TMPDIR:-/tmp}/rebase.XXXXXX")}
T=$W/pgc-ri2-transformation/tools
PL=$W/pgc-ri2-platforms/platforms/signed_federated
C=$W/pgc-ri2-conformance
rm -rf "$S"
mkdir -p "$S"
echo "scratch: $S"
python3 -I "$T/build.py" platform "$PL" --workspace "$W" --into "$S/into" | grep '^genesis' || { echo "the genesis does not seal"; exit 1; }

export PGC_MACHINES_BUILT=1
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
by_rules web_fun 0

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

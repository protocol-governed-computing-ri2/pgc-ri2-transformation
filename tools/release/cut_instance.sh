#!/usr/bin/env bash
# Cut instance N of RI-2: one release commit on main per repository, the tag instance-N, and the next
# development branch dev/N+1. Requires Bash 3.2 or newer. Give the same message to every mode.
# Add --new-root to every mode to start main again: the release commit then has no parent, and replaces main
# on origin. The earlier instances keep their tags, and dev/N+1 keeps the development history.
#   bash pgc-ri2-transformation/tools/release/cut_instance.sh <N> check "<message>"     preflight: every repository clean, on dev/N, in step with origin
#   bash pgc-ri2-transformation/tools/release/cut_instance.sh <N> publish "<message>"   one release commit on instance-(N-1) per repository, the tag and dev/N+1
#   bash pgc-ri2-transformation/tools/release/cut_instance.sh <N> retire "<message>"    after verification: delete dev/N, locally and on origin
set -euo pipefail
usage() { echo "Usage: bash pgc-ri2-transformation/tools/release/cut_instance.sh <N> [check|publish|retire] \"<message>\" [--new-root]" >&2; exit 2; }
root=no
if test $# = 4 && test "$4" = --new-root; then root=yes; else test $# = 3 || usage; fi
N=$1 mode=$2 message=$3
case "$N" in ''|*[!0-9]*) usage ;; esac
# git commit-tree takes an empty message as a sign to read one from the terminal, and waits
case "$message" in *[![:space:]]*) ;; *) echo "The release message is empty." >&2; usage ;; esac
case "$mode" in
  check|publish|retire) ;;
  *) usage ;;
esac
P=$((N - 1)) Q=$((N + 1))
cd "$(dirname "$0")/../../.."
repos=(pgc-ri2-transformation pgc-ri2-platforms pgc-ri2-conformance
       pgc-ri2-construction pgc-ri2-snapshot pgc-ri2-execution .github)
fail() { echo "$repo: $*" >&2; exit 1; }
repo_git() { git -C "$repo" "$@"; }
oid() { repo_git rev-parse --verify "$1"; }
has_ref() { repo_git show-ref --verify --quiet "$1"; }
parent() { if test $root = no; then oid "instance-$P^{}"; fi; }
remote_oid() { awk -v ref="$1" 'NF == 2 && $2 == ref {print $1}' <<< "$remote"; }
read_remote() {
  remote=$(repo_git ls-remote --symref origin HEAD refs/heads/main refs/heads/dev/$N refs/heads/dev/$Q \
    refs/tags/instance-$N "refs/tags/instance-$N^{}")
}
verify_history() {
  local expected
  if test $root = yes; then expected=1; else expected=$(( $(repo_git rev-list --count "instance-$P^{}") + 1 )); fi
  test "$(repo_git rev-list --count main)" = "$expected" || fail "unexpected main history length"
  test "$(repo_git rev-list --count --merges main)" = 0 || fail "merge in main history"
  test "$(repo_git show -s --format=%P main)" = "$(parent)" || fail "main has an unexpected parent"
  test -z "$(repo_git log --format=%b main)" || fail "main contains a multiline message"
  test "$(oid 'main^{tree}')" = "$(oid "dev/$Q^{tree}")" || fail "release trees differ"
  if has_ref refs/heads/dev/$N; then
    test "$(oid dev/$N)" = "$(oid dev/$Q)" || fail "dev/$Q must preserve the exact dev/$N tip"
  fi
}
verify_release() {
  verify_history
  read_remote
  test "$(remote_oid refs/heads/main)" = "$(oid main)" || fail "remote main differs"
  test "$(remote_oid refs/tags/instance-$N)" = "$(oid refs/tags/instance-$N)" || fail "remote tag differs"
  test "$(remote_oid "refs/tags/instance-$N^{}")" = "$(oid main)" || fail "tag does not resolve to main"
  test "$(remote_oid refs/heads/dev/$Q)" = "$(oid dev/$Q)" || fail "remote dev/$Q differs"
  echo "$repo verified main $(oid main) and dev/$Q $(oid dev/$Q)"
}

# Check all repositories before preparing commits or publishing anything.
old_tips=()
for repo in "${repos[@]}"; do
  echo "Checking $repo"
  dirty=$(repo_git status --porcelain)
  test -z "$dirty" || fail "commit or preserve outstanding changes first"
  branch=$(repo_git branch --show-current)
  case "$branch" in
    dev/$N|dev/$Q) ;;
    *) fail "unexpected branch $branch" ;;
  esac
  repo_git fetch origin --tags
  read_remote
  if has_ref refs/heads/dev/$N; then
    base=$(oid dev/$N)
  else
    test "$mode" = retire || fail "missing local dev/$N"
    base=$(oid dev/$Q)
  fi
  old=$(remote_oid refs/heads/dev/$N)
  if test -n "$old"; then
    repo_git merge-base --is-ancestor "$old" "$base" || fail "remote dev/$N has work the local branch lacks"
  elif test "$mode" != retire; then
    fail "missing remote dev/$N"
  fi
  tree=$(oid "$base^{tree}")
  main=$(oid main)
  upstream=$(remote_oid refs/heads/main)
  previous=$(oid "instance-$P^{}")
  if test "$main" != "$previous"; then
    test "$(repo_git show -s --format=%P main)" = "$(parent)" &&
      test "$(repo_git show -s --format=%s main)" = "$message" &&
      test "$(oid 'main^{tree}')" = "$tree" || fail "unexpected local main"
  fi
  test "$upstream" = "$previous" || test "$upstream" = "$main" || fail "remote main changed"
  if has_ref refs/heads/dev/$Q; then
    test "$(oid dev/$Q)" = "$base" || fail "local dev/$Q diverged"
  fi
  next=$(remote_oid refs/heads/dev/$Q)
  test -z "$next" || test "$next" = "$base" || fail "remote dev/$Q diverged"
  if has_ref refs/tags/instance-$N; then
    test "$(repo_git cat-file -t refs/tags/instance-$N)" = tag &&
      test "$(oid "instance-$N^{}")" = "$main" &&
      test "$(oid 'main^{tree}')" = "$tree" || fail "unexpected instance-$N tag"
  fi
  if test "$mode" = retire; then
    verify_release
    test "$(awk '$1=="ref:" && $3=="HEAD" {print $2}' <<< "$remote")" = refs/heads/main ||
      fail "set the GitHub default branch to main before retirement"
    test "$(remote_oid refs/heads/dev/$N)" = "$old" || fail "dev/$N changed"
    old_tips+=("$old")
  fi
done

if test "$mode" = check; then
  echo "Preflight passed for all seven repositories."
  exit 0
fi

if test "$mode" = retire; then
  index=0
  for repo in "${repos[@]}"; do
    old=${old_tips[$index]}
    index=$((index+1))
    repo_git switch dev/$Q
    if test -n "$old"; then
      repo_git push --force-with-lease="refs/heads/dev/$N:$old" origin :refs/heads/dev/$N
    fi
    if has_ref refs/heads/dev/$N; then
      test "$(oid dev/$N)" = "$(oid dev/$Q)" || fail "dev/$N changed"
      if repo_git config --get branch.dev/$N.remote >/dev/null; then
        repo_git branch --unset-upstream dev/$N
      fi
      repo_git branch -d dev/$N
    fi
    repo_git remote set-head origin main
  done
  exit 0
fi

# Prepare all commits and tags locally without checking out the old main trees.
for repo in "${repos[@]}"; do
  echo "Preparing $repo"
  previous=$(oid "instance-$P^{}")
  if test "$(oid main)" = "$previous"; then
    if test $root = yes; then
      release=$(repo_git commit-tree "$(oid "dev/$N^{tree}")" -m "$message")
    else
      release=$(repo_git commit-tree "$(oid "dev/$N^{tree}")" -p "$previous" -m "$message")
    fi
    repo_git update-ref refs/heads/main "$release" "$previous"
  fi
  test "$(oid 'main^{tree}')" = "$(oid "dev/$N^{tree}")" || fail "main tree differs"
  if ! has_ref refs/tags/instance-$N; then
    repo_git tag -a instance-$N main -m "$message" -m "See .github/INSTANCES.md"
  fi
  if ! has_ref refs/heads/dev/$Q; then
    repo_git branch --no-track dev/$Q dev/$N
  fi
  verify_history
done

for repo in "${repos[@]}"; do
  echo "Publishing $repo"
  if test $root = yes; then
    # the preflight showed that origin's main is the previous instance or this release. The lease refuses any other
    read_remote
    repo_git push --atomic --force-with-lease="refs/heads/main:$(remote_oid refs/heads/main)" origin \
      +refs/heads/main refs/tags/instance-$N refs/heads/dev/$Q
  else
    repo_git push --atomic origin refs/heads/main refs/tags/instance-$N refs/heads/dev/$Q
  fi
done
for repo in "${repos[@]}"; do
  verify_release
done
for repo in "${repos[@]}"; do
  repo_git branch --set-upstream-to=origin/dev/$Q dev/$Q
  repo_git switch dev/$Q
done
echo "Instance $N verified. Keep dev/$N until every repository is checked, then run retire."

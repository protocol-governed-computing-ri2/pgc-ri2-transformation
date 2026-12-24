"""Draft a proposal from the artifacts in a registry folder.

A proposal tells construction exactly what to consider. This tool helps the proposer write one:
it lists every artifact under the registry, with the identity its machine block declares and the
sha256 of its bytes. The registry holds one folder per lane, and inside it one folder per kind,
named by the kind's full name in capitals, such as `platform-policy/PLATFORM_CONSTITUTION/`. The
tool refuses a file whose kind folder differs from the kind it declares, so nobody files an artifact
where people will not look for it. Construction ignores folders entirely (ID-1). Artifacts from the policy folders go into the closure, the policy that judges.
All others become candidates, the behavior being judged. The proposer reviews the draft, removes
what they do not propose, and then hands it to construction. Construction never runs this tool, and
never looks in a folder (GC-4).

The draft lists candidates in identity order, so the same registry always gives the same draft. A file
with no readable identity is listed as `undeclared`, and construction refuses it.

It uses only the Python standard library.

A proposal against a baseline lists only what changes. With `--baseline`, the tool writes an empty
closure, because the baseline's admitted policy is the closure, and lists only the files named
after the identity as candidates. `--removes` lists the identities the change removes from the
baseline (SU-8). Construction drops each one, and judges the whole package again.

Every platform shares one registry, `pgc-ri2-platforms/registry/`, for the artifacts no platform
owns alone: the kind contracts, projection contracts, constitutions, read operations, authorities
and defaults. `--shared <dir>` names it as a second root, and the draft lists its artifacts beside
the platform's own.

Usage: registry_to_proposal.py <registry-dir> <proposal-name> <claimed-profile> <proposed-by> <out.yaml> --name <release>
                         [--shared <registry-dir>] [--baseline <snapshot-identity> <file>... [--removes <identity>...]]
"""

from __future__ import annotations

import hashlib
import os
import re
import sys
from pathlib import Path

IDENTITY_LINE = re.compile(r"^  identity: (\S+)$", re.M)
KIND_LINE = re.compile(r"^  kind: (\S+)$", re.M)


def declared(text: str, line: re.Pattern, generated: bool = False) -> str:
    blocks = [text] if generated else re.findall(r"^```yaml\n(.*?)^```", text, re.S | re.M)
    if len(blocks) != 1:
        return "undeclared"
    # the envelope declares the identity and the kind; a declaration may hold fields of the same names
    found = line.findall(re.split(r"^declaration:$", blocks[0], maxsplit=1, flags=re.M)[0])
    return found[0] if len(found) == 1 else "undeclared"


POLICY_FOLDERS = ("platform-policy", "domain-policy")


def main(registry: Path | list, name: str, profile: str, proposer: str, out: Path, baseline: str = "none", only: list | None = None,
         removes: list | None = None, release: str = "") -> int:
    roots = registry if isinstance(registry, list) else [registry]
    policy, candidates = [], []
    stray = sorted(f for root in roots for f in [*root.rglob("*.md"), *root.rglob("*.yaml")] if f.parent.parent.parent != root)
    if stray:
        print(f"refused: these files sit outside a <lane>/<KIND>/ folder: {', '.join(map(str, stray))}")
        return 1
    chosen = [Path(x).resolve() for x in only] if only is not None else None
    for f in sorted(f for root in roots for f in [*root.glob("*/*/*.md"), *root.glob("*/*/*.yaml")]):
        if chosen is not None and f.resolve() not in chosen:
            continue
        data = f.read_bytes()
        text = data.decode()
        kind = declared(text, KIND_LINE, f.suffix == ".yaml")
        if kind.upper() != f.parent.name:
            print(f"refused: {f} declares kind {kind}, so it belongs in {f.parent.parent / kind.upper()}/")
            return 1
        rel = os.path.relpath(f.resolve(), out.parent.resolve())
        row = (declared(text, IDENTITY_LINE, f.suffix == ".yaml"), rel, hashlib.sha256(data).hexdigest())
        (policy if f.parent.parent.name in POLICY_FOLDERS and chosen is None else candidates).append(row)
    if chosen is not None and len(candidates) != len(chosen):
        print("refused: each file after --baseline must be a registry file under <lane>/<KIND>/")
        return 1
    entry = "{{identity: {}, file: {}, sha256: {}}}"
    lines = [
        "# Drafted by tools/proposal/registry_to_proposal.py. The proposer reviews it before construction reads it.",
        f"proposal: {name}",
        f"name: {release}",
        f"baseline: {baseline}",
        f"proposed_by: {proposer}",
        "closure:",
        f"  claimed_profile: {profile}",
        "  policy:",
    ]
    lines += ["    - " + entry.format(*r) for r in sorted(policy)]
    lines += ["candidates:"] + ["  - " + entry.format(*r) for r in sorted(candidates)] if candidates else ["candidates: []"]
    if removes:
        lines += ["removes:"] + [f"  - {r}" for r in sorted(removes)]
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines) + "\n")
    print(f"wrote {out}: closure of {len(policy)} policy artifacts, {len(candidates)} candidates")
    return 0


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "lib"))
    from ledger import guarded  # noqa: E402
    a = list(sys.argv)
    roots = []
    if "--name" not in a or a.index("--name") + 1 >= len(a):
        print("refused: give --name <release>, such as address_book.0@local_unsigned.0 (D42)")
        sys.exit(2)
    i = a.index("--name")
    release = a[i + 1]
    del a[i:i + 2]
    while "--shared" in a:
        i = a.index("--shared")
        if i + 1 >= len(a):
            break
        roots.append(Path(a[i + 1]))
        del a[i:i + 2]
    if len(a) == 6:
        sys.exit(guarded("tools/proposal/registry_to_proposal.py", main, [Path(a[1])] + roots, a[2], a[3], a[4], Path(a[5]), "none", None, None, release))
    if len(a) >= 8 and a[6] == "--baseline":
        files, removes = (a[8:a.index("--removes")], a[a.index("--removes") + 1:]) if "--removes" in a else (a[8:], [])
        if files or removes:
            sys.exit(guarded("tools/proposal/registry_to_proposal.py", main, [Path(a[1])] + roots, a[2], a[3], a[4], Path(a[5]), a[7], files, removes, release))
    print(__doc__)
    sys.exit(2)

"""Check that the platform's conditions and their plain explanations match, one to one.

    python3 -I tools/lanes/check_explained.py <registry> <CONDITIONS.md> [--stamp]

`CONDITIONS.md` explains each condition of the platform in one sentence, with one example that the
condition refuses. An entry carries the first 12 digits of its condition's digest, so the inspector
shows an explanation only beside the exact condition it was written for.

The tool finds a condition that no entry explains, an entry whose condition changed or left, and an
entry without its sentence or its example. A refusal that construction's own code reports has no condition
to digest, so its entry goes by name. `--stamp` writes the digests in, after somebody read each
sentence against its condition again.

It prints one line per finding, then `<n> conditions explained, <m> findings`. Uses only the Python
standard library.
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_lanes  # noqa: E402

ENTRY = re.compile(r"^### (.+)\n\n(.*)\n\n(.*)$", re.M)


def digest(condition: dict) -> str:
    text = json.dumps(condition, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return hashlib.sha256(text.encode()).hexdigest()[:12]


def main(registry: Path, file: Path, stamp: bool) -> int:
    declared: dict[str, str] = {}
    for f in sorted((registry / "platform-policy").rglob("*.md")):
        for block in check_lanes.blocks_in(f):
            read = check_lanes.read_block(block)
            for n, c in enumerate(read["declaration"].get("conditions") or [], 1):
                declared[f"{read['envelope']['identity'].split('::')[1]} · {n} · {c['condition']}"] = digest(c)
    text, findings = file.read_text(), []
    if stamp:
        text = re.sub(r"^### (.+? · \d+ · \w+)(?: · `\w*`)?$",
                      lambda m: f"### {m[1]} · `{declared[m[1]]}`" if m[1] in declared else m[0], text, flags=re.M)
        file.write_text(text)
    entries = {m[1]: (m[2], m[3]) for m in ENTRY.finditer(text)}
    heads = re.findall(r"^### (.+)$", text, re.M)
    wanted = {f"{at} · `{d}`" for at, d in declared.items()} | set(check_lanes.BUILT_IN)
    findings += [f"{h}: explained twice" for h in sorted({h for h in heads if heads.count(h) > 1})]
    findings += [f"{h}: no entry explains it as it stands" for h in sorted(wanted - set(heads))]
    findings += [f"{h}: explains a condition that changed or left" for h in sorted(set(heads) - wanted)]
    for h in heads:
        says, refuses = entries.get(h, ("", ""))
        if not says.endswith(".") or not re.fullmatch(r"Refuses: .+\.", refuses):
            findings.append(f"{h}: give one line that says the rule, then one line `Refuses: <example>`")
    for f in findings:
        print(f)
    print(f"{len(set(heads) & wanted)} conditions explained, {len(findings)} findings")
    return 1 if findings else 0


if __name__ == "__main__":
    if len(sys.argv) not in (3, 4) or sys.argv[3:] not in ([], ["--stamp"]):
        print(__doc__)
        sys.exit(2)
    sys.exit(main(Path(sys.argv[1]), Path(sys.argv[2]), len(sys.argv) == 4))

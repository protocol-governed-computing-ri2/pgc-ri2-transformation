"""Check that every record a domain's store keeps carries its State Atom envelope (paper 03, section 4.5).

    python3 -I tools/evidence/check_envelopes.py <records.json> <namespace> <snapshot identity>

The runtime keeps each record's fields in `records` and its envelope beside them in `envelopes`, by
the same type and identifier. The check holds when:

- every record has an envelope, and every envelope has its record;
- each envelope holds `revision`, a whole number from 1; `state`, a word; `written_by`, with the
  `workflow`, a workflow of the namespace, and the `run`, an interaction digest; and `snapshot`;
- each envelope names the snapshot given, the one every run of the store executed under;
- no record holds an envelope field among its own fields.

It prints one line per problem and `<n> records, <m> problems`, and exits 1 when any problem shows.
Uses only the Python standard library.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

DIGEST = re.compile(r"^[0-9a-f]{64}$")
ENVELOPE = {"revision", "state", "written_by", "snapshot"}


def main(argv: list[str]) -> int:
    if len(argv) != 4:
        print(__doc__)
        return 2
    store = json.loads(Path(argv[1]).read_bytes())
    ns, snapshot = argv[2], argv[3]
    records, envelopes = store.get("records", {}), store.get("envelopes", {})
    problems, n = [], 0
    for kind in sorted(set(records) | set(envelopes)):
        for rid in sorted(set(records.get(kind, {})) | set(envelopes.get(kind, {}))):
            name = f"{kind}/{rid}"
            fields, env = records.get(kind, {}).get(rid), envelopes.get(kind, {}).get(rid)
            if fields is None:
                problems.append(f"{name}: an envelope with no record")
                continue
            n += 1
            if env is None:
                problems.append(f"{name}: no envelope")
                continue
            if set(env) != ENVELOPE:
                problems.append(f"{name}: the envelope holds {sorted(env)}, not {sorted(ENVELOPE)}")
                continue
            if not isinstance(env["revision"], int) or env["revision"] < 1:
                problems.append(f"{name}: revision {env['revision']!r} is no whole number from 1")
            if not isinstance(env["state"], str):
                problems.append(f"{name}: state {env['state']!r} is no word")
            by = env["written_by"]
            if not str(by.get("workflow", "")).startswith(f"{ns}::DBWF_"):
                problems.append(f"{name}: written by {by.get('workflow')!r}, no workflow of {ns}")
            if not DIGEST.match(str(by.get("run", ""))):
                problems.append(f"{name}: run {by.get('run')!r} is no interaction digest")
            if env["snapshot"] != snapshot:
                problems.append(f"{name}: written under {env['snapshot']}, not {snapshot}")
            leaked = ENVELOPE & set(fields)
            if leaked:
                problems.append(f"{name}: its fields hold {sorted(leaked)}")
    for p in problems:
        print(p)
    print(f"{n} records, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

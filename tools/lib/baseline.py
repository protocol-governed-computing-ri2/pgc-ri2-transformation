"""Read what a sealed baseline offers, through the inspector's declared reads.

A domain's tools read the platform only from the sealed snapshot the domain arrives on, never from
the platform's files (Architecture §21). The inspector checks the snapshot before it answers, and
answers each declared read as canonical JSON. This module asks those reads, and records each one
with the sha256 of its answer, so the derivation record names every read a design rests on.

Every read names the operator token and the evidence folder (SM-13, AI-18): the inspector refuses a
reader the profile gives no standing, and records each read. The environment carries both,
`RI2_READER_TOKEN` and `RI2_READER_EVIDENCE`, so every generator reads the same way without new
arguments. `tools/build.py` sets them. A read without them refuses.

It uses only the Python standard library.
"""

from __future__ import annotations

import hashlib
import json
import os
import subprocess
from pathlib import Path

# The inspection read surface every RI-2 platform declares.
SELF = "platform::PBRO_SNAPSHOT_SELF"
BY_KIND = "platform::PBRO_ARTIFACTS_BY_KIND"
BY_IDENTITY = "platform::PBRO_ARTIFACT_BY_IDENTITY"


class Baseline:
    def __init__(self, inspect: Path, snapshot: Path):
        self.inspect, self.snapshot = Path(inspect), Path(snapshot)
        self.identity = self.snapshot.name
        self.asked: list[dict] = []

    def ask(self, read: str, **inputs: str) -> dict:
        token, evidence = os.environ.get("RI2_READER_TOKEN"), os.environ.get("RI2_READER_EVIDENCE")
        if not token or not evidence:
            raise SystemExit("refused: a read names the operator token and the evidence folder: set RI2_READER_TOKEN and RI2_READER_EVIDENCE")
        args = [str(self.inspect), str(self.snapshot), "--evidence", evidence, "--token", token, read] + [f"{k}={v}" for k, v in sorted(inputs.items())]
        done = subprocess.run(args, capture_output=True)
        if done.returncode != 0:
            why = (done.stderr or done.stdout).decode().strip()
            raise SystemExit(f"refused: the inspector did not answer {read} on {self.identity}: {why}")
        entry = {"read": read, "inputs": dict(sorted(inputs.items())), "answer_sha256": hashlib.sha256(done.stdout).hexdigest()}
        if entry not in self.asked:
            self.asked.append(entry)
        return json.loads(done.stdout)

    def profile(self) -> str:
        """The platform profile the baseline claims."""
        return self.ask(SELF)["claimed_profile"]

    def only(self, kind: str) -> str:
        """The one artifact of `kind` the baseline holds. Several are a choice the designer makes, so
        the tool refuses and the ledger must ask."""
        found = self.ask(BY_KIND, kind=kind)["identities"]
        if len(found) != 1:
            raise SystemExit(f"refused: the baseline {self.identity} offers {len(found)} artifacts of kind {kind}; "
                             "the ledger must say which one")
        return found[0]

    def declaration(self, identity: str) -> dict:
        return self.ask(BY_IDENTITY, identity=identity)["declaration"]

    def serving(self, name: str) -> str | None:
        """The door of the baseline that serves the import `name`, such as `keyed_hash` (D40, D48), or
        None when the platform offers no such door."""
        return next((identity for identity in self.ask(BY_KIND, kind="door")["identities"]
                     if self.declaration(identity).get("serves") == name), None)

    def checking(self) -> str:
        """The one door of the baseline that realizes a workflow's check step: the condition evaluator."""
        found = [identity for identity in self.ask(BY_KIND, kind="door")["identities"]
                 if (self.declaration(identity).get("realizes") or {}).get("form") == "check"]
        if len(found) != 1:
            raise SystemExit(f"refused: the baseline {self.identity} offers {len(found)} doors that realize a check, and a check step names one")
        return found[0]

    def serves(self, name: str) -> bool:
        """True when the platform offers a door that serves the import `name`."""
        return self.serving(name) is not None

    def door(self, asks: str) -> tuple[str, dict, dict]:
        """The one door whose `asks` declares the request `asks`: its identity, its declaration and
        that request. The door says how the request falls under the blocks, whether it repeats safely,
        and which of its outcomes are failures."""
        found = []
        for identity in self.ask(BY_KIND, kind="door")["identities"]:
            d = self.declaration(identity)
            found += [(identity, d, r) for r in d.get("asks") or [] if r["ask"] == asks]
        if len(found) != 1:
            raise SystemExit(f"refused: C-6 asks {asks!r}, and {len(found)} doors of the baseline {self.identity} "
                             "declare it; exactly one must")
        return found[0]

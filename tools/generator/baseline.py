"""Read what a sealed baseline offers, through the inspector's declared reads.

A domain's tools read the platform only from the sealed snapshot the domain arrives on, never from
the platform's files (Architecture §21). The inspector checks the snapshot before it answers, and
answers each declared read as canonical JSON. This module asks those reads, and records each one
with the sha256 of its answer, so the derivation record names every read a design rests on.

It uses only the Python standard library.
"""

from __future__ import annotations

import hashlib
import json
import subprocess
from pathlib import Path

# The inspection read surface every RI-2 platform declares.
SELF = "platform::PBRO_SNAPSHOT_SELF_V0"
BY_KIND = "platform::PBRO_ARTIFACTS_BY_KIND_V0"
BY_IDENTITY = "platform::PBRO_ARTIFACT_BY_IDENTITY_V0"


class Baseline:
    def __init__(self, inspect: Path, snapshot: Path):
        self.inspect, self.snapshot = Path(inspect), Path(snapshot)
        self.identity = self.snapshot.name
        self.asked: list[dict] = []

    def ask(self, read: str, **inputs: str) -> dict:
        args = [str(self.inspect), str(self.snapshot), read] + [f"{k}={v}" for k, v in sorted(inputs.items())]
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

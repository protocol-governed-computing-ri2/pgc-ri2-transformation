"""Read what a sealed baseline offers, through the inspector's declared reads.

The federation's generator reads the platform and each member only from their sealed snapshots, never
from their files. The inspector checks the snapshot before it answers, and answers each declared read
as canonical JSON.

Every read names the operator token and the evidence folder (SM-13, AI-18): the inspector refuses a
reader the profile gives no standing, and records each read. The environment carries both,
`RI2_READER_TOKEN` and `RI2_READER_EVIDENCE`, so a generator needs no argument for them. `tools/build.py` sets them. A read without them refuses.

It uses only the Python standard library.
"""

from __future__ import annotations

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

    def ask(self, read: str, **inputs: str) -> dict:
        token, evidence = os.environ.get("RI2_READER_TOKEN"), os.environ.get("RI2_READER_EVIDENCE")
        if not token or not evidence:
            raise SystemExit("refused: a read names the operator token and the evidence folder: set RI2_READER_TOKEN and RI2_READER_EVIDENCE")
        args = [str(self.inspect), str(self.snapshot), "--evidence", evidence, "--token", token, read] + [f"{k}={v}" for k, v in sorted(inputs.items())]
        done = subprocess.run(args, capture_output=True)
        if done.returncode != 0:
            why = (done.stderr or done.stdout).decode().strip()
            raise SystemExit(f"refused: the inspector did not answer {read} on {self.identity}: {why}")
        return json.loads(done.stdout)

    def profile(self) -> str:
        """The platform profile the baseline claims."""
        return self.ask(SELF)["claimed_profile"]

    def declaration(self, identity: str) -> dict:
        return self.ask(BY_IDENTITY, identity=identity)["declaration"]

"""Give a scratch store its operator key, as the build gives a workspace's store its own.

A platform whose profile asks for signed snapshots seals only where construction finds the operator's
key, in `signer/` beside the store. `make(construct, base, profile)` makes that key for a store that
sits in `base`, and its public key in `base/data/keys/`. A platform that signs nothing never reads
either. Uses only the Python standard library.
"""

from __future__ import annotations

import subprocess
from pathlib import Path


def make(construct: str | Path, base: Path, profile: str) -> None:
    platform = profile.removeprefix("platform::PPNP_").lower()
    done = subprocess.run([str(construct), "--operator-key", str(base), platform], capture_output=True, text=True)
    if done.returncode != 0:
        raise SystemExit(f"no operator key for the scratch store: {(done.stdout + done.stderr).strip()}")


def trusted(base: Path, platform: str) -> Path:
    """The public key file each node of a store in `base` trusts for the platform."""
    return base / "data" / "keys" / f"{platform}.pub"

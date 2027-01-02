"""Make a test's person the owner and the stakeholder of a domain, in a store of the test's own.

A running platform has an operator who names the owner, and an owner who appoints each stakeholder. A test has
neither, so the person who acts as the stakeholder first takes both places. It uses only the Python standard library.
"""
import subprocess
from pathlib import Path


def seat(bin_: Path, snapshot: Path, domain: str, data: Path, evidence: Path, who: str) -> None:
    for by, authority in ((None, "platform::PPAU_OWNER"), (who, f"{domain}::DPAU_{domain.upper()}")):
        done = subprocess.run([str(a) for a in (Path(bin_) / "roles", "appoint", snapshot, "--data", data, "--evidence", evidence, *(["--by", by] if by else []), authority, who)],
                              capture_output=True, text=True)
        if done.returncode:
            raise SystemExit(f"refused: {who} takes no place in {authority}: {(done.stdout + done.stderr).strip()}")

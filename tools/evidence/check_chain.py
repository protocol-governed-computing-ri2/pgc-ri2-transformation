"""Walk a chain of execution records, so a removed or altered record shows (D52).

    python3 -I tools/evidence/check_chain.py <state> <chain> <evidence>

Each subdomain that keeps records has a chain of its own, and the domain's own place keeps one more.
The runtime keeps the head of each in `<state>/platform/heads/<chain>.head`, where `<chain>` is
`<domain>.<subdomain>` or `<domain>`: the digest of the chain's newest execution record. Each
execution record names the one before it in its observational part, `previous`; the chain's first
record leaves the field out. The checker
starts at the head and follows `previous` until a record names none. It refuses the chain when a
record is missing, when a record's file does not hash to its name, when a record is not an
execution record, or when a record appears twice.
It prints the length of the chain and exits 0, or prints what broke and exits 1.
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path


def walk(state: Path, chain: str, evidence: Path) -> tuple[int, str | None]:
    """The number of records in the chain, and what broke it, or None."""
    head = state / "platform" / "heads" / f"{chain}.head"
    if not head.is_file():
        return 0, f"{chain} has no chain head at {head}"
    at, seen = head.read_text().strip(), set()
    while at is not None:
        if at in seen:
            return len(seen), f"the record {at} appears twice in the chain"
        seen.add(at)
        path = evidence / f"{at}.json"
        if not path.is_file():
            return len(seen) - 1, f"the record {at} is missing from {evidence}"
        data = path.read_bytes()
        if hashlib.sha256(data).hexdigest() != at:
            return len(seen) - 1, f"the record {at} does not hash to its name"
        record = json.loads(data)
        if record.get("determinative", {}).get("record_type") != "execution":
            return len(seen) - 1, f"the record {at} is not an execution record"
        at = record.get("observational", {}).get("previous")
        if at is not None and not isinstance(at, str):
            return len(seen), f"the record {path.stem} names its previous record as no digest"
    return len(seen), None


def main(argv: list[str]) -> int:
    if len(argv) != 4:
        print(__doc__.split("\n\n")[1])
        return 2
    n, broke = walk(Path(argv[1]), argv[2], Path(argv[3]))
    if broke:
        print(f"broken after {n} records: {broke}")
        return 1
    print(f"{n} execution records chained, none missing")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

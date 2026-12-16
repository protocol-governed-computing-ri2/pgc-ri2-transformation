"""Check the checker's YAML reader against the fixtures construction's reader also passes (H15).
    python3 -I tools/tests/yaml_cases.py
Each fixture holds YAML text and the canonical JSON both readers must read it as: the integer range,
the identifier alphabet and quoting. Uses only the Python standard library.
"""
from __future__ import annotations
import json
import sys
from pathlib import Path
sys.path[:0] = [str(Path(__file__).resolve().parent.parent / "lanes")]
import check_lanes  # noqa: E402


def main() -> int:
    cases = json.loads((Path(__file__).resolve().parent / "YAML_FIXTURES.json").read_text())
    failed = 0
    for c in cases:
        got = json.dumps(check_lanes.read_block(c["yaml"]), sort_keys=True, separators=(",", ":"), ensure_ascii=False)
        if got != c["reads"]:
            failed += 1
            print(f"FAILED   {c['yaml']!r} reads {got}, and the fixture says {c['reads']}")
    print(f"{len(cases)} fixtures read alike, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

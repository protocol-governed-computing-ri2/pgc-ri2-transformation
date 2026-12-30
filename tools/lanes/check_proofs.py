"""Check that each proof a constitution cites is a test that exists.

Run: python3 -I tools/lanes/check_proofs.py <workspace> <constitution folder>

A row that holds by construction names its proof, as `<suite>: <case>`, and a semicolon parts two
proofs. The tool looks the case up among the names its suite gives its tests: a Rust test's function,
a case's `name` in a case file, a fault's heading in a file of planted mistakes, a check's title in the regression, or a text in a test tool. It
compares words alone, so `a run writes only its subdomain's place` finds the Rust test
`a_run_writes_only_its_subdomain_s_place`.

`none needed` stands alone, for a row whose reason says why no violation can be written down.

The tool prints each proof it cannot find, and exits 1. It uses only the Python standard library.
"""
from __future__ import annotations

import ast
import json
import re
import sys
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent)]
import check_lanes as lanes  # noqa: E402

TESTS = "pgc-ri2-transformation/tools/tests"
DEFECTS = "pgc-ri2-platforms/platforms/*/verification/defects"
SUITES = {
    "acceptance": [f"{DEFECTS}/ACCEPTANCE_CASES.json"],
    "baseline": [f"{DEFECTS}/BASELINE_CASES.json"],
    "component check": ["pgc-ri2-execution/crates/checks/src/main.rs"],
    "construction": [f"{TESTS}/construction_cases.py"],
    "contract": [f"{TESTS}/contract_cases.py"],
    "coverage": [f"{TESTS}/refusal_coverage.py"],
    "format": ["pgc-ri2-snapshot/crates/format/src/*.rs"],
    "inspector": [f"{TESTS}/inspector_cases.py"],
    "ledger": [f"{DEFECTS}/LEDGER_DEFECTS.json"],
    "parity": [f"{DEFECTS}/PARITY_CASES.json", "pgc-ri2-transformation/tools/evidence/check_parity.py"],
    "regression": ["pgc-ri2-conformance/conform.sh", "pgc-ri2-conformance/*/verification/*CASES*.json", "pgc-ri2-conformance/*/verification/defects/*.json", "pgc-ri2-conformance/*/verification/defects/*.yaml"],
    "release": [f"{TESTS}/release_cases.py"],
    "runtime": ["pgc-ri2-execution/crates/*/src/*.rs"],
}


def plain(text: str) -> str:
    return " " + " ".join(re.findall(r"[a-z0-9]+", text.lower())) + " "


def named(value) -> list[str]:
    """Every `name` in a case file, at any depth."""
    if isinstance(value, list):
        return [n for v in value for n in named(v)]
    if isinstance(value, dict):
        return [v for k, v in value.items() if k == "name" and isinstance(v, str)] + [n for v in value.values() for n in named(v)]
    return []


def tests_in(file: Path) -> list[str]:
    text = file.read_text()
    if file.suffix == ".json":
        return named(json.loads(text))
    if file.suffix == ".yaml":
        return re.findall(r'^  "?([^" ].*?)"?:$', text, re.M)
    if file.suffix == ".sh":
        return re.findall(r'^\s*check "([^"]+)"', text, re.M)
    if file.suffix == ".rs":
        checks = re.search(r"^const CHECKS: \[&str; \d+\] = \[(.*?)\];", text, re.M)
        return re.findall(r"#\[test\]\s*fn (\w+)", text) + (re.findall(r'"(\w+)"', checks.group(1)) if checks else [])
    return [n.value for n in ast.walk(ast.parse(text)) if isinstance(n, ast.Constant) and isinstance(n.value, str)]


def known_tests(workspace: Path) -> dict[str, list[str]]:
    """The names each suite gives its tests."""
    return {suite: [plain(t) for g in globs for f in sorted(workspace.glob(g)) for t in tests_in(f)] for suite, globs in SUITES.items()}


def main(workspace: Path, constitutions: Path) -> int:
    known = known_tests(workspace)
    missing, cited = [], 0
    for file in sorted(constitutions.glob("*.md")):
        for row in lanes.read_block(lanes.blocks_in(file)[0])["declaration"].get("enforcement") or []:
            if row.get("proof") in (None, "none needed"):
                continue
            for proof in row["proof"].split("; "):
                cited += 1
                suite, _, case = proof.partition(": ")
                if not case or not any(plain(case) in t for t in known.get(suite, [])):
                    missing.append(f"{file.stem}#{row['requirement']} cites `{proof}`, and " +
                                   (f"no test of {suite} has that name" if suite in SUITES else f"{suite} is no suite"))
    print("\n".join(missing + [f"{cited} proofs cited, {len(missing)} name no test"]))
    return 1 if missing else 0


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(Path(sys.argv[1]), Path(sys.argv[2])))

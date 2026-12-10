"""Plant one defect at a time in a copy of a domain's registry and dossier, and check that
`tools/evidence/registry_to_derivation.py` refuses each one for the right reason. The clean copy must pass.

    python3 -I tools/tests/derivation_cases.py <template> <ledger> <decisions> <registry> <inspect> <baseline> <cases.json> --cases <run cases.json> [--checks <check.json>...] [--runs <run_cases.json>]

The case file belongs to the domain. Each case lists steps (`tools/tests/plant.py`) whose files start with
`registry/`, `dossier/` (the folder that holds the ledger) or `verification/` (the folder that
holds the run cases), or name `check/<n>`, a copy of the n-th
component-check record, and the text the refusal must hold, or
nothing for a case that must pass. Uses only the Python standard library.
"""

from __future__ import annotations

import io
import json
import shutil
import sys
import tempfile
from contextlib import redirect_stdout
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent.parent / role) for role in ("ledger", "lanes", "proposal", "evidence", "lib", "tests")]
import registry_to_derivation  # noqa: E402
import plant  # noqa: E402


def main(argv: list[str]) -> int:
    lists = registry_to_derivation.options(argv[8:])
    if lists is None:
        print(__doc__)
        return 1
    checks, runs = lists.get("--checks", []), lists.get("--runs", [])
    if len(lists.get("--cases", [])) != 1:
        print("refused: name the domain's run cases with --cases <file>")
        return 1
    run_cases = Path(lists["--cases"][0])
    template, led, dec, registry, inspect, base, cases_file = (argv[1], Path(argv[2]), Path(argv[3]), Path(argv[4]),
                                                                 argv[5], argv[6], Path(argv[7]))
    cases = json.loads(cases_file.read_text())
    named = sorted({s["file"] for c in cases for s in c["steps"] if s["file"].startswith("check/")})
    missing = [n for n in named if int(n.split("/")[1]) > len(checks)]
    if missing:
        print(f"refused: the cases plant defects in {', '.join(missing)}; give that many records with --checks")
        return 1
    failed = 0
    for case in cases:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            shutil.copytree(registry, root / "registry")
            shutil.copytree(led.parent, root / "dossier")
            (root / "verification").mkdir()
            shutil.copy(run_cases, root / "verification" / run_cases.name)
            (root / "checks").mkdir()
            copies = {f"check/{i}": Path(shutil.copy(c, root / "checks")) for i, c in enumerate(checks, 1)}
            for c in checks:  # each check's captured inputs sit beside it (3e §5.3)
                for d in json.loads(Path(c).read_bytes())["determinative"]["captured_inputs"]:
                    shutil.copy(Path(c).parent / f"{d}.json", root / "checks")
            for step in case["steps"]:
                plant.apply(step, lambda f: copies.get(f, root / f))
            out = io.StringIO()
            with redirect_stdout(out):
                code = registry_to_derivation.main(["derivation", template, str(root / "dossier" / led.name), str(root / "dossier" / dec.name),
                                        str(root / "registry"), inspect, base, str(root / "record.json"),
                                        "--cases", str(root / "verification" / run_cases.name)]
                                       + (["--checks", *map(str, copies.values())] if copies else [])
                                       + (["--runs", *runs] if runs else []))
            said, expect = out.getvalue(), case["expect"]
            ok = code == 0 if expect is None else (code == 1 and expect in said)
            failed += not ok
            print(f"{'ok  ' if ok else 'FAIL'} {case['name']}")
            if not ok:
                print("     " + said.replace("\n", "\n     "))
    print(f"\n{len(cases)} cases, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

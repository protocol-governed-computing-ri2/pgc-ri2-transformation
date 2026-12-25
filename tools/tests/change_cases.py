"""Plant one defect at a time in a copy of a domain's registry, propose the change against a sealed
baseline, and check that construction admits or refuses it as each case says.

    python3 -I tools/tests/change_cases.py <construct> <registry> <snapshots> <baseline> <cases.json>

The case file belongs to the domain or the federation. It names the proposal (`proposal`, `profile`,
`proposed_by`, and `name`, the release it proposes, `change.0` unless given; a case may name
another release in `release`),
the lane folder the change lists (`lists`), and any kind folders it leaves out (`leaves_out`). Each
case lists steps (`tools/tests/plant.py`) whose files start with `registry/`, and names `null` for a
change construction must admit, or a text its refusal must hold. A refused case may give `rule`, the
condition that refuses it, and the output must hold a refusal under that condition's rows. A step's
text may hold `${<name>}`, which stands for the identity the store's names index binds to that seal
name. Construction judges each change against <baseline> without sealing it, and writes its records
into a scratch folder. Four cases run at once. The Python checker reads genesis proposals only, so
these cases have one reader. Uses only the Python standard library.
"""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).parent
sys.path[:0] = [str(Path(__file__).resolve().parent.parent / role) for role in ("ledger", "lanes", "proposal", "evidence", "lib", "tests")]
import plant  # noqa: E402

WORKERS = 4


def run(case: dict, spec: dict, construct: str, registry: Path, snapshots: Path, baseline: str, names: dict) -> tuple[bool, str]:
    """Plant one case in its own scratch copy and propose it. Give whether construction did what the
    case expects, and the lines that report it."""
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        shutil.copytree(registry, root / "registry")
        for step in json.loads(re.sub(r"\$\{([^}]+)\}", lambda m: names[m.group(1)], json.dumps(case["steps"]))):
            plant.apply(step, lambda f: root / f)
        files = sorted(str(f.relative_to(root)) for f in (root / "registry" / spec["lists"]).glob("*/*.*")
                       if f.parent.name not in spec.get("leaves_out", []))
        proposal = root / "proposal.yaml"
        drafted = subprocess.run([sys.executable, "-I", str(HERE.parent / "proposal" / "registry_to_proposal.py"), "registry", spec["proposal"], spec["profile"],
                                  spec["proposed_by"], str(proposal), "--name", case.get("release", spec.get("name", "change.0")), "--baseline", baseline, *files],
                                 cwd=root, capture_output=True, text=True)
        if drafted.returncode != 0:
            said, code = drafted.stdout + drafted.stderr, 1
        else:
            ran = subprocess.run([construct, str(proposal), "--snapshots", str(snapshots), "--evidence", str(root / "evidence")],
                                 cwd=root, capture_output=True, text=True)
            said, code = ran.stdout + ran.stderr, ran.returncode
    expect = case["expect"]
    ok = code == 0 if expect is None else (code != 0 and expect in said)
    lacks = "" if "rule" not in case or plant.refused_under(case["rule"], said) else f", and no row refuses it under {case['rule']!r}"
    if ok and not lacks:
        return True, f"ok   {case['name']}"
    return False, f"FAIL {case['name']}{lacks}\n     " + said.strip().replace("\n", "\n     ")


def main(argv: list[str]) -> int:
    if len(argv) != 6:
        print(__doc__)
        return 1
    construct, registry, snapshots, baseline, cases_file = str(Path(argv[1]).resolve()), Path(argv[2]), Path(argv[3]).resolve(), argv[4], Path(argv[5])
    spec = json.loads(cases_file.read_text())
    names = {n["name"]: n["identity"] for n in json.loads((snapshots / "names.json").read_text())}
    with ThreadPoolExecutor(WORKERS) as pool:
        done = list(pool.map(lambda c: run(c, spec, construct, registry, snapshots, baseline, names), spec["cases"]))
    for _, said in done:
        print(said)
    return plant.report(spec["cases"], [ok for ok, _ in done])


if __name__ == "__main__":
    sys.exit(main(sys.argv))

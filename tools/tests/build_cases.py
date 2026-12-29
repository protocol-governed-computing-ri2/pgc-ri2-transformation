"""Plant one mistake at a time in a copy of a domain, or of the tools, and check that the build stops at
the right stage and names the right cause.

    python3 -I tools/tests/build_cases.py <domain folder> <platform folder> <workspace> <cases.json>

Each case copies the domain folder, and the transformation's `tools/` and `catalogs/`, into a scratch
folder. It applies its steps there (`tools/tests/plant.py`), and runs the copied build against the
real platform. A step's `file` starts with `domain/`, `tools/` or `platforms/`, the platforms repository, which the case
then copies and builds on. Each case names the refusal line
the build must print, `refused at stage <n>, <step>: the cause is <cause>`, or `null` for a copy the
build must finish. A case construction refuses gives `rule`, the condition that refuses it, and the
output must hold a refusal under that condition's rows, so each refusal is seen to name its rule. A
case may also give `names`, a line the build's output must hold, such as the ledger questions behind a
candidate construction refuses. A case that plants a mistake in a change request gives `project`, the
domain's owner: before the steps, the copied tools write the copy's translations in full, so a step edits
an answer where it stands. After the steps they project the domain's latest change request again and
record the owner's approval of it, so the build judges the planted answer itself. Snapshots and records go to the scratch folder, and components to the workspace's
component store, under their digests. Four cases build at once. Uses only the Python standard library.
"""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE)]
import plant  # noqa: E402

TRANSFORMATION = HERE.parent.parent
WORKERS = 4


def in_full(domain: Path, transformation: Path) -> None:
    """Write each translation of the copy in full, the latest first, since it reads what the earlier ones share."""
    parents = sorted(domain.glob("dossier/change_requests/cr_*/CR_*_PARENT_*.md"), key=lambda p: -int(p.parent.name.removeprefix("cr_")))
    for parent in parents:
        subprocess.run([sys.executable, "-I", transformation / "tools" / "change_request" / "translation_to_package.py", "full", parent, transformation, "--write"],
                       capture_output=True, text=True, check=True)


def project(domain: Path, transformation: Path, owner: str) -> None:
    """Project the domain's latest change request and record its owner's approval. A projection
    that refuses leaves the ledger as it was, and the build then names the cause."""
    parent = sorted(domain.glob("dossier/change_requests/cr_*/CR_*_PARENT_*.md"),
                    key=lambda p: int(p.parent.name.removeprefix("cr_")))[-1]
    tool = transformation / "tools" / "change_request" / "package_to_ledger.py"
    for extra in ([], ["--approve", owner]):
        subprocess.run([sys.executable, "-I", tool, parent, transformation, *extra], capture_output=True, text=True)


def run(case: dict, domain: Path, platform: Path, workspace: Path) -> tuple[bool, str]:
    """Plant one case in its own scratch copy and build it. Give whether the build did what the case
    expects, and the lines that report it."""
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        copy = root / domain.name
        shutil.copytree(domain, copy)
        for part in ("tools", "catalogs"):
            shutil.copytree(TRANSFORMATION / part, root / "transformation" / part,
                            ignore=shutil.ignore_patterns("__pycache__"))
        places = {"domain": copy, "tools": root / "transformation" / "tools"}
        # a step in `platforms/` plants in a copy of the platforms repository, and the case builds on that copy
        if any(step["file"].startswith("platforms/") for step in case["steps"]):
            repo = platform.parents[1]
            shutil.copytree(repo, root / "platforms", ignore=shutil.ignore_patterns(".git", "target", "__pycache__"))
            places["platforms"] = root / "platforms"
            platform = root / "platforms" / platform.relative_to(repo)
        if "project" in case:
            in_full(copy, root / "transformation")
        for step in case["steps"]:
            head, _, rest = step["file"].partition("/")
            plant.apply(step, lambda f, h=head, r=rest: places[h] / r)
        if "project" in case:
            project(copy, root / "transformation", case["project"])
        r = subprocess.run([sys.executable, "-I", root / "transformation" / "tools" / "build.py", "domain", copy,
                            "--platform", platform, "--workspace", workspace, "--into", root / "into"],
                           capture_output=True, text=True)
    out = r.stdout + r.stderr
    want = case["expect"]
    refusal = next((line for line in out.splitlines() if line.startswith("refused")), None)
    ok = (r.returncode == 0 and refusal is None) if want is None else (r.returncode == 1 and refusal == want)
    if "names" in case and case["names"] not in [line.strip() for line in out.splitlines()]:
        ok, refusal = False, f"{refusal}, without the line {case['names']!r}"
    if "rule" in case and not plant.refused_under(case["rule"], out):
        ok, refusal = False, f"{refusal}, and no row refuses it under {case['rule']!r}"
    if ok:
        return True, f"ok       {case['name']}" + (f" → {refusal}" if refusal else " → builds")
    return False, (f"FAILED   {case['name']}: expected {want or 'a build'}, got {refusal or f'exit {r.returncode}'}\n"
                   + "\n".join(f"         {line}" for line in out.strip().splitlines()[-8:]))


def main(argv: list[str]) -> int:
    if len(argv) != 5:
        print(__doc__)
        return 2
    domain, platform, workspace = Path(argv[1]).resolve(), Path(argv[2]).resolve(), Path(argv[3]).resolve()
    cases = json.loads(Path(argv[4]).read_text())
    # each case builds in its own scratch folder, so WORKERS cases build at once; the report keeps the cases' order
    with ThreadPoolExecutor(WORKERS) as pool:
        done = list(pool.map(lambda c: run(c, domain, platform, workspace), cases))
    for _, said in done:
        print(said)
    return plant.report(cases, [ok for ok, _ in done])


if __name__ == "__main__":
    sys.exit(main(sys.argv))

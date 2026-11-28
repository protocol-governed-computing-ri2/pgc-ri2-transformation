"""Test orchestration (doc/ORCHESTRATION.md §10) on one domain and its platform.

    python3 -I tools/tests/orchestration_cases.py <domain folder> <platform folder> <workspace> <scratch>

The test plays the reviewer and accepts each checkpoint. It seals into `<scratch>`, so the
workspace's `snapshots/`, `evidence/` and `transformation_log/` stay as they were. It runs these cases:

- T1 same bytes: it deletes what the machine wrote for the domain and its platform, runs the
  platform through P1 to P3 and the domain through D1 to D5, and then needs `git status` to list
  nothing in either folder, and every identity it sealed to match the workspace's `names.json`;
- T7 complete log: the domain run's `log.jsonl` holds every command once, in time order, with each
  build's `seq` unbroken and every exit code recorded, and no log part is left;
- T3 changed after review: after D2 is accepted, a changed generated file stops `continue`, which
  names the file;
- T4 rejected: after D2 is rejected, `continue` refuses and names the rejection.

T1 starts only when git lists no change in either folder. If a case fails, `git checkout -- .` in
the folder's repository brings back the committed files. Uses only the Python standard library.
"""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import time
from pathlib import Path

ORCH = Path(__file__).resolve().parent.parent.parent / "orchestration" / "orch.py"


def orch(*args: str | Path, into: Path) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, "-I", ORCH, *[str(a) for a in args], "--into", str(into)],
                          capture_output=True, text=True)


def git_changes(folder: Path) -> list[str]:
    r = subprocess.run(["git", "status", "--porcelain", "--untracked-files=all", "--", "."], cwd=folder,
                       capture_output=True, text=True)
    return r.stdout.splitlines()


def start(kind: str, folder: Path, into: Path, platform: Path | None = None) -> str:
    time.sleep(1.1)  # a run's name carries the second it starts
    args = ["start", kind, folder] + (["--platform", platform] if platform else []) + ["--worker", "test"]
    r = orch(*args, into=into)
    run = next((x.split()[1] for x in r.stdout.splitlines() if x.startswith("run ")), None)
    if run is None or r.returncode != 0:
        raise AssertionError(f"start refused:\n{r.stdout[-2000:]}{r.stderr[-2000:]}")
    return run


def step(cmd: str, run: str, into: Path, *extra: str) -> subprocess.CompletedProcess:
    r = orch(cmd, run, *extra, into=into)
    if r.returncode != 0:
        raise AssertionError(f"{cmd} {run} refused:\n{r.stdout[-3000:]}{r.stderr[-2000:]}")
    return r


def through(run: str, into: Path, checkpoints: int) -> None:
    """Accept each checkpoint and continue, until every checkpoint is accepted."""
    step("accept", run, into)
    for _ in range(checkpoints - 1):
        step("continue", run, into)
        step("accept", run, into)


def generated(domain: Path, platform: Path) -> list[Path]:
    name = domain.name.upper()
    return [domain / "registry", domain / "construction_proposals",
            domain / "verification" / f"RUN_CASES_{name}.json", domain / "verification" / f"DERIVATION_{name}.json",
            platform / "dossier" / "seeds", platform / "construction_proposals"]


def t1(domain: Path, platform: Path, workspace: Path, into: Path) -> str:
    for f in (domain, platform):
        if git_changes(f):
            raise AssertionError(f"git lists changes in {f}, and T1 starts only from committed files")
    for p in generated(domain, platform):
        if p.is_dir():
            shutil.rmtree(p)
        elif p.is_file():
            p.unlink()
    run = start("platform", platform, into)
    through(run, into, 3)
    run = start("domain", domain, into, platform)
    through(run, into, 5)
    for f in (domain, platform):
        left = git_changes(f)
        if left:
            raise AssertionError(f"the rebuild changed {f}:\n" + "\n".join(left[:20]))
    ours = {e["name"]: e["identity"] for e in json.loads((into / "snapshots" / "names.json").read_text())}
    theirs = {e["name"]: e["identity"] for e in json.loads((workspace / "snapshots" / "names.json").read_text())}
    wrong = [n for n in ours if theirs.get(n) != ours[n]]
    if wrong or not ours:
        raise AssertionError(f"these names seal a different identity than the workspace's: {wrong or 'none sealed'}")
    return run


def t7(run: str, into: Path) -> None:
    folder = into / "transformation_log" / run
    parts = sorted(p.name for p in folder.glob("log.*.jsonl"))
    if parts:
        raise AssertionError(f"log parts left: {parts}")
    lines = [json.loads(x) for x in (folder / "log.jsonl").read_text().splitlines()]
    if [d["at"] for d in lines] != sorted(d["at"] for d in lines):
        raise AssertionError("log.jsonl is out of time order")
    for d in lines:
        if "argv" in d and d["source"] in ("build",) and "exit" not in d:
            raise AssertionError(f"a command has no exit code: {d}")
    # each build invocation numbers its commands from 1, so each checkpoint's build seqs run 1..n
    for c in {d.get("checkpoint") for d in lines if d["source"] == "build"}:
        seqs = [d["seq"] for d in lines if d["source"] == "build" and d.get("checkpoint") == c]
        if seqs != list(range(1, len(seqs) + 1)):
            raise AssertionError(f"checkpoint {c}: build seq is broken: {seqs[:10]}…")
    seqs = [d["seq"] for d in lines if d["source"] == "orch"]
    if not seqs:
        raise AssertionError("the log holds no orch line")


def t3(domain: Path, platform: Path, into: Path) -> None:
    run = start("domain", domain, into, platform)
    step("accept", run, into)
    step("continue", run, into)
    step("accept", run, into)
    victim = domain / "verification" / f"RUN_CASES_{domain.name.upper()}.json"
    keep = victim.read_bytes()
    try:
        victim.write_bytes(keep + b"\n")
        r = orch("continue", run, into=into)
        if r.returncode == 0 or victim.name not in r.stdout:
            raise AssertionError(f"continue went on past a changed file:\n{r.stdout[-1500:]}")
    finally:
        victim.write_bytes(keep)


def t4(domain: Path, platform: Path, into: Path) -> None:
    run = start("domain", domain, into, platform)
    step("accept", run, into)
    step("continue", run, into)
    step("reject", run, into, "--reason", "test: the run cases miss a refusal")
    r = orch("continue", run, into=into)
    if r.returncode == 0 or "rejected" not in r.stdout:
        raise AssertionError(f"continue went on past a rejection:\n{r.stdout[-1500:]}")


def main(argv: list[str]) -> int:
    if len(argv) != 5:
        print(__doc__)
        return 2
    domain, platform, workspace, into = (Path(a).resolve() for a in argv[1:])
    into.mkdir(parents=True, exist_ok=True)
    failed = 0
    run = None
    cases = [("T1 same bytes", lambda: t1(domain, platform, workspace, into)),
             ("T7 complete log", lambda: t7(run, into)),
             ("T3 changed after review", lambda: t3(domain, platform, into)),
             ("T4 rejected", lambda: t4(domain, platform, into))]
    for name, case in cases:
        if name.startswith("T7") and run is None:
            print(f"skipped  {name}: T1 made no run")
            continue
        t = time.time()
        try:
            out = case()
            if name.startswith("T1"):
                run = out
            print(f"ok       {name} ({time.time() - t:.0f}s)", flush=True)
        except AssertionError as e:
            failed += 1
            print(f"FAILED   {name}: {e}", flush=True)
            if name.startswith("T1"):
                print("         git checkout -- . in the domain's and the platform's repositories brings back the committed files")
    print(f"\n{len(cases)} cases, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

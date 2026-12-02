"""Run a system's ledger through the build, one checkpoint at a time (doc/ORCHESTRATION.md).

    python3 -I orchestration/orch.py start platform <platform folder> [--into <dir>] [--worker <name>]
    python3 -I orchestration/orch.py start domain <domain folder> --platform <platform folder> [--into <dir>] [--worker <name>]
    python3 -I orchestration/orch.py continue <run>
    python3 -I orchestration/orch.py status <run>
    python3 -I orchestration/orch.py accept <run> [--reason <text>]
    python3 -I orchestration/orch.py reject <run> --reason <text>
    python3 -I orchestration/orch.py log <run>
    python3 -I orchestration/orch.py analyze [--into <dir>]

The workspace is the folder that holds this repository. A run seals into `<into>/snapshots` and
records into `<into>/evidence`, and keeps its own records in `<into>/transformation_log/<run>/`. `<into>` is the
workspace unless given. A run is named `<system>.CR_<n>.<UTC time>`, so its name says which change
request produced it.

Each checkpoint runs `tools/build/build.py` from stage 1 through the checkpoint's last stage. The
build is deterministic, so the stages a person already accepted come back byte for byte, and the
run refuses to go on if they do not. A checkpoint covers the bytes of every file the system's
generated folders hold and every file the build wrote, and acceptance names their digest. The next
checkpoint starts only when those bytes are unchanged.

At each checkpoint the run writes a review sheet, `<checkpoint>.md`, from the build's log and the
sheet template `orchestration/sheets/<checkpoint>.md`. Only a person accepts or rejects one.

Every source of log lines writes its own part, `log.<source>.jsonl`: `orch` for this command,
`build` for the build, and one per worker hook, such as `claude` from
`orchestration/hooks/claude_log.py`. While a run is open, `transformation_log/ACTIVE` names it, so a
hook knows where to log. The run clears it once its last checkpoint is accepted, a person rejects
one, or the build refuses. At the end of each command the run merges every
part into `log.jsonl`, in time order, and deletes the parts.

Uses only the Python standard library.
"""

from __future__ import annotations

import datetime
import hashlib
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

ORCH = Path(__file__).resolve().parent
REPO = ORCH.parent
WORKSPACE = REPO.parent
BUILD = REPO / "tools" / "build" / "build.py"
SHEETS = ORCH / "sheets"
CR = 0
LOG_DIR = "transformation_log"
# the run a worker's hook logs into: `<into>/transformation_log/ACTIVE` names it while the run is open
ACTIVE = "ACTIVE"
# each checkpoint and the last build stage it runs (doc/ORCHESTRATION.md §3)
CHECKPOINTS = {
    "platform": [("P1", 2), ("P2", 3), ("P3", 5)],
    "domain": [("D1", 1), ("D2", 2), ("D3", 4), ("D4", 6), ("D5", 7)],
}


class Refused(Exception):
    pass


def now() -> str:
    return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="milliseconds").replace("+00:00", "Z")


class Run:
    def __init__(self, folder: Path):
        self.folder = folder
        if not (folder / "run.json").is_file():
            raise Refused(f"refused: {folder} holds no run.json")
        self.meta = json.loads((folder / "run.json").read_text())
        self.seq = 0

    @property
    def name(self) -> str:
        return self.meta["run"]

    @property
    def checkpoints(self) -> list[tuple[str, int]]:
        return [tuple(c) for c in self.meta["checkpoints"]]

    def log(self, line: dict) -> None:
        self.seq += 1
        line = {"at": now(), "source": "orch", "seq": self.seq, "worker": self.meta["worker"], **line}
        with (self.folder / "log.orch.jsonl").open("a") as f:
            f.write(json.dumps(line) + "\n")

    def sh(self, argv: list, cwd: Path, checkpoint: str | None = None) -> subprocess.CompletedProcess:
        """Run one command and log it."""
        argv = [str(a) for a in argv]
        at, t = now(), time.time()
        r = subprocess.run(argv, cwd=cwd, capture_output=True, text=True)
        # a command is logged at the time it started, as the build logs its own
        self.log({"at": at, "checkpoint": checkpoint, "argv": argv, "cwd": str(cwd), "exit": r.returncode,
                  "ms": round((time.time() - t) * 1000)})
        return r

    def merge(self, checkpoint: str | None = None) -> None:
        """Merge every log part into log.jsonl, in time order, and delete the parts. A line from the
        build takes the checkpoint it ran for."""
        merged = self.folder / "log.jsonl"
        lines = [json.loads(x) for x in merged.read_text().splitlines()] if merged.is_file() else []
        parts = sorted(self.folder.glob("log.*.jsonl"))
        for p in parts:
            for x in p.read_text().splitlines():
                line = json.loads(x)
                line.setdefault("worker", self.meta["worker"])
                if line.get("checkpoint") is None and checkpoint is not None:
                    line["checkpoint"] = checkpoint
                lines.append(line)
        lines.sort(key=lambda d: (d["at"], d["source"], d["seq"]))
        merged.write_text("".join(json.dumps(d) + "\n" for d in lines))
        for p in parts:
            p.unlink()

    def done(self) -> list[str]:
        """The checkpoints this run has built, in order."""
        return [c for c, _ in self.checkpoints if (self.folder / f"{c}.json").is_file()]

    def decision(self, c: str) -> str | None:
        for d in ("accept", "reject"):
            if (self.folder / f"{c}.{d}.json").is_file():
                return d
        return None


def close(run: Run) -> None:
    """The run ends: clear the marker that names it as open, if it still does."""
    marker = Path(run.meta["into"]) / LOG_DIR / ACTIVE
    if marker.is_file() and marker.read_text().strip() == run.name:
        marker.unlink()


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def generated(meta: dict) -> list[Path]:
    """The folders and files that hold the system's generated set, by the system's name."""
    folder = Path(meta["folder"])
    if meta["kind"] == "platform":
        return [folder / "dossier" / "seeds", folder / "registry", folder / "construction_proposals"]
    name = folder.name.upper()
    return [folder / "registry", folder / "construction_proposals",
            folder / "verification" / f"RUN_CASES_{name}.json", folder / "verification" / f"DERIVATION_{name}.json"]


def files_under(p: Path) -> list[Path]:
    if p.is_file():
        return [p]
    if not p.is_dir():
        return []
    return sorted(f for f in p.rglob("*") if f.is_file() and "target" not in f.relative_to(p).parts and f.name != ".DS_Store")


def manifest(meta: dict, wrote: list[str]) -> dict:
    """The digest of every file the checkpoint covers, by its path relative to the workspace."""
    out = {}
    for p in generated(meta) + [Path(w) for w in wrote]:
        for f in files_under(p):
            out[str(f.relative_to(WORKSPACE))] = digest(f)
    return dict(sorted(out.items()))


def changed(m: dict) -> list[str]:
    """The files of a manifest whose bytes differ now, or that are gone."""
    return [p for p, d in m.items() if not (WORKSPACE / p).is_file() or digest(WORKSPACE / p) != d]


def build_cmd(meta: dict, through: int, log: Path) -> list:
    cmd = [sys.executable, "-I", BUILD, meta["kind"], meta["folder"]]
    if meta["kind"] == "domain":
        cmd += ["--platform", meta["platform"]]
    return cmd + ["--workspace", WORKSPACE, "--into", meta["into"], "--through", str(through), "--log", log]


def run_checkpoint(run: Run, c: str, through: int, first: int) -> int:
    """Build through the checkpoint's last stage, then record what it covers and write its sheet."""
    meta = run.meta
    part = run.folder / "log.build.jsonl"
    # the bytes before the build, so the sheet can tell a rewrite from a change
    done = run.done()
    earlier = list(json.loads((run.folder / f"{done[-1]}.json").read_text())["manifest"]) if done else []
    before = manifest(meta, [str(WORKSPACE / p) for p in earlier])
    r = run.sh(build_cmd(meta, through, part), Path(meta["folder"]), c)
    out = r.stdout + r.stderr
    (run.folder / f"{c}.build.txt").write_text(out)
    lines = [json.loads(x) for x in part.read_text().splitlines()] if part.is_file() else []
    folder = meta["folder"]
    mine = [d for d in lines if (d["cwd"] == folder or d["cwd"].startswith(folder + os.sep)) and first <= d["stage"] <= through]
    wrote = sorted({w for d in lines if d["cwd"] == folder or d["cwd"].startswith(folder + os.sep) for w in d["wrote"]})
    # every stage a person already accepted comes back byte for byte
    drift = []
    for earlier in run.done():
        if run.decision(earlier) == "accept":
            prior = json.loads((run.folder / f"{earlier}.json").read_text())
            drift += [p for p in changed({p: prior["manifest"][p] for p in prior["wrote_here"] if p in prior["manifest"]})]
    here = sorted({str(Path(w).relative_to(WORKSPACE)) for d in mine for w in d["wrote"]})
    # a file this checkpoint's own stages rewrote is theirs to change
    drift = [p for p in drift if p not in here]
    record = {
        "checkpoint": c, "stages": [first, through], "exit": r.returncode,
        "wrote_here": here,
        "new_bytes": [p for p in here if (WORKSPACE / p).is_file() and before.get(p) != digest(WORKSPACE / p)],
        "reports": [x for d in mine for x in d.get("report", [])],
        "sealed": [s for d in mine for s in d["sealed"]],
        "records": [x for d in mine for x in d["record"]],
        "commands": [{"stage": d["stage"], "name": d["name"], "exit": d["exit"], "record": d["record"]} for d in mine],
        "regenerated_differently": sorted(set(drift)),
        "manifest": manifest(meta, wrote),
    }
    (run.folder / f"{c}.json").write_text(json.dumps(record, indent=1) + "\n")
    status = sh_git_status(run, c)
    (run.folder / f"{c}.md").write_text(sheet(run, c, record, out, status))
    run.merge(c)
    return 1 if r.returncode != 0 or drift else 0


def sh_git_status(run: Run, c: str) -> list[str]:
    """What git reports changed in the system's folder, against the last commit."""
    folder = Path(run.meta["folder"])
    top = run.sh(["git", "rev-parse", "--show-toplevel"], folder, c)
    if top.returncode != 0:
        return [f"(git reports no repository for {folder})"]
    r = run.sh(["git", "status", "--porcelain", "--untracked-files=all", "--", "."], folder, c)
    return r.stdout.splitlines()


def template(c: str) -> tuple[str, str]:
    """The two parts of a checkpoint's sheet template: what the stages did, and the questions."""
    text = (SHEETS / f"{c}.md").read_text()
    m = re.search(r"^## What this checkpoint did\n(.*?)^## What only a person can judge\n(.*)\Z", text, re.M | re.S)
    if not m:
        raise Refused(f"refused: {SHEETS / (c + '.md')} lacks its two sections")
    return m.group(1).strip(), m.group(2).strip()


def group(paths: list[str], folder: Path, names: bool = True) -> list[str]:
    """Paths grouped by the folder that holds them, relative to the system folder, with counts, and
    each file's name unless `names` is false."""
    by: dict[str, list[str]] = {}
    for p in paths:
        rel = (WORKSPACE / p).relative_to(folder) if (WORKSPACE / p).is_relative_to(folder) else Path(p)
        by.setdefault(str(rel.parent), []).append(rel.name)
    out = []
    for k in sorted(by):
        out.append(f"- `{k}/`: {len(by[k])} file{'s' if len(by[k]) > 1 else ''}")
        if names:
            out += [f"  - `{n}`" for n in sorted(by[k])]
    return out


def determinative(record: dict) -> str:
    """The digest of a record's determinative part, the part a binding names (D20, D30)."""
    return hashlib.sha256(json.dumps(record["determinative"], sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def look_first(run: Run, c: str, rec: dict) -> list[str]:
    """The facts a reviewer of this checkpoint needs first, read from the files its stages wrote and
    the records they made."""
    meta = run.meta
    if meta["kind"] != "domain":
        return []
    folder = Path(meta["folder"])
    name = folder.name.upper()
    evidence = Path(meta["into"]) / "evidence"
    cases_file = folder / "verification" / f"RUN_CASES_{name}.json"
    out: list[str] = []
    if c == "D2" and cases_file.is_file():
        cases = json.loads(cases_file.read_text())
        outcomes: dict[str, int] = {}
        for k in cases.get("run_cases", []):
            o = (k.get("expect") or {}).get("outcome", "?")
            outcomes[o] = outcomes.get(o, 0) + 1
        out += [f"The run cases hold {sum(outcomes.values())} cases, by the outcome each expects:", "",
                "| Outcome | Cases |", "|---|---|", *[f"| `{o}` | {n} |" for o, n in sorted(outcomes.items(), key=lambda kv: -kv[1])], ""]
        intents = [p for p in rec["wrote_here"] if "/INTENT/" in p]
        if intents:
            out += ["Each intent, and the ledger answers its provenance names:", ""]
            for p in intents:
                qs = list(dict.fromkeys(re.findall(r"question: ([A-Z]+-\d+)", (WORKSPACE / p).read_text())))
                out.append(f"- `{Path(p).stem}`: {', '.join(qs) or 'no answer'}")
            out.append("")
    if c == "D4":
        checks = {}
        for d in rec["commands"]:
            if d["name"].startswith("check ") and d["record"]:
                f = evidence / f"{d['record'][-1]}.json"
                if f.is_file():
                    r = json.loads(f.read_text())
                    checks[determinative(r)] = (d["record"][-1], r["determinative"])
        bindings = [p for p in rec["wrote_here"] if "/DERB_" in p]
        if bindings:
            out += ["Each binding names a module and a check record. Its `check.record` is the digest of the record's",
                    "determinative part, not the record file's name: the file's name also covers the record's observational",
                    "part, such as times, which changes with every run. So a rerun of the same check gives the same binding.", "",
                    "| Binding | Module | `check.record` | Record file | The check tested | State |", "|---|---|---|---|---|---|"]
            for p in bindings:
                text = (WORKSPACE / p).read_text()
                mod = re.search(r"^\s+digest: ([0-9a-f]{64})$", text, re.M)
                chk = re.search(r"^\s+record: ([0-9a-f]{64})$", text, re.M)
                mod, chk = (mod.group(1) if mod else "?"), (chk.group(1) if chk else "?")
                file, det = checks.get(chk, ("none of this run's", {}))
                tested = det.get("subject_ref", "?")
                mark = "same module" if tested == mod else "**a different module**"
                out.append(f"| `{Path(p).stem}` | `{mod[:12]}…` | `{chk[:12]}…` | `{file[:12]}…` | `{tested[:12]}…`, {mark} | `{det.get('resulting_state', '?')}` |")
            out.append("")
    if c == "D5":
        derivation = folder / "verification" / f"DERIVATION_{name}.json"
        if derivation.is_file():
            m = json.loads(derivation.read_text()).get("measures", {})
            dec, der, ver = m.get("declaration", {}), m.get("derivation", {}), m.get("verification", {})
            out += ["The three measures of completeness, from the derivation record:", "",
                    "| Measure | Full | Result |", "|---|---|---|",
                    f"| Declaration | {dec.get('full')} | {dec.get('answered')} of {dec.get('of')} questions answered, open: {', '.join(dec.get('open') or []) or 'none'} |",
                    f"| Derivation | {der.get('full')} | {der.get('match_regeneration')} of {der.get('of')} elements match their regeneration, blocked: {', '.join(der.get('blocked') or []) or 'none'} |",
                    f"| Verification | {ver.get('full')} | {ver.get('components_pass')} of {ver.get('of')} components pass, {ver.get('cases_pass')} of {ver.get('cases')} cases pass |", ""]
        if cases_file.is_file():
            cases = json.loads(cases_file.read_text())
            coverage = {r["rule"]: r.get("refuses_in", []) for r in cases.get("rule_coverage", [])}
            planted = cases.get("planted_defects", [])
            if planted:
                out += ["The planted defects. D4's component check runs a planted outcome's case against the planted module.",
                        "A removed rule names the cases that catch it, which should be cases where the rule refuses:", "",
                        "| Defect | In | Result |", "|---|---|---|"]
                for d in planted:
                    where_ = d.get("in", "?")
                    if d.get("kind") == "capability_outcome":
                        # the component check at D4 runs the case against the planted module
                        result = "D4 ran no check of it"
                        d4 = run.folder / "D4.json"
                        for cmd in (json.loads(d4.read_text())["commands"] if d4.is_file() else []):
                            if cmd["name"] == f"check {where_}" and cmd["record"]:
                                r = json.loads((evidence / f"{cmd['record'][-1]}.json").read_text())["determinative"]
                                held = [x.get("result") for x in r.get("results", []) if x.get("rule") == "cases"]
                                result = (f"case {d.get('for_case')} ran against the planted module in D4's check, record "
                                          f"`{cmd['record'][-1][:12]}…`: its `cases` rule {held[0] if held else 'is missing'}")
                        out.append(f"| planted outcome `{d.get('outcome')}` | `{where_}` | {result} |")
                    else:
                        killed, refuses = d.get("killed_by", []), coverage.get(where_, [])
                        inside = "each one refuses there" if set(killed) <= set(refuses) else f"**not all refuse there**: refuses in {refuses}"
                        out.append(f"| removed rule | `{where_}` | caught by cases {killed}, {inside} |")
                out.append("")
    return out


def where(meta: dict, identity: str) -> str:
    """The snapshot folder an identity names, through the store's names index (D42)."""
    store = Path(meta["into"]) / "snapshots"
    for e in json.loads((store / "names.json").read_bytes()):
        if e["identity"] == identity:
            release, part = e["name"].rsplit(":", 1)
            own, _, platform = release.partition("@")
            return str((store / (Path(platform, own, part) if platform else Path(own, "genesis", part))))
    return f"(no folder: {store / 'names.json'} names no {identity})"


def key_lines(out: str, rec: dict, meta: dict) -> list[str]:
    """The build's own report for this checkpoint's stages: every line it printed that is no
    progress line, from the system's header on."""
    lines = out.splitlines()
    if meta["kind"] == "domain":
        head = [i for i, x in enumerate(lines) if x == f"domain {Path(meta['folder']).name}"]
        lines = lines[head[-1] + 1:] if head else []
    progress = {f"{d['stage']}. {d['name']}" for d in rec["commands"]}
    first, last = rec["stages"]
    keep, stage = [], 0
    for x in lines:
        m = re.match(r"^(\d+)\. ", x)
        if m:
            stage = int(m.group(1))
        if x in progress or not x.strip() or x.startswith(("platform ", "stopped after")) or re.match(r"^\d+\. (build|check) ", x):
            continue
        if first <= stage <= last or stage == 0:
            keep.append(x)
    return keep


def sheet(run: Run, c: str, rec: dict, out: str, status: list[str]) -> str:
    meta = run.meta
    folder = Path(meta["folder"])
    did, questions = template(c)
    orch = f"python3 -I {ORCH / 'orch.py'}"
    inspect = WORKSPACE / "pgc-ri2-snapshot" / "target" / "release" / "inspect"
    evidence = Path(meta["into"]) / "evidence"
    s = [f"# Review sheet {c}: {folder.name}, CR_{meta['cr']}", "",
         f"Run `{run.name}`, stages {rec['stages'][0]} to {rec['stages'][1]}.", ""]
    if rec["exit"] != 0:
        refusal = [line for line in out.splitlines() if line.startswith("refused")]
        s += ["## The build refused", "",
              "The build stopped, and this checkpoint has nothing to accept. The build names the stage and the cause:", "",
              "```text", *out.strip().splitlines()[-14:], "```", "",
              "## What to do", "",
              "- A cause of *the designer's ledger*: the designer changes the ledger, and a worker records it.",
              "- A cause of *a generator*, *the baseline* or *construction or a check*: a machine is at fault. Report it to the machine's owner.",
              f"- Then start a new run: `{orch} start {meta['kind']} {folder}"
              + (f" --platform {meta['platform']}" if meta["kind"] == "domain" else "") + "`.", ""]
        if not refusal:
            s += ["The build's output holds no refusal line. Read the whole output:", f"`{run.folder / (c + '.build.txt')}`.", ""]
        return "\n".join(s)
    s += ["## What this checkpoint did", "", did, ""]
    report = key_lines(out, rec, meta)
    if report:
        s += ["## What the build reported", "", "```text", *report, "```", ""]
    first = look_first(run, c, rec)
    if first:
        s += ["## What to look at first", "", *first, ""]
    s += ["## What changed", ""]
    wrote, new = rec["wrote_here"], rec.get("new_bytes", [])
    same = [p for p in wrote if p not in new]
    if new:
        s += [f"These stages wrote {len(wrote)} files. {len(new)} have new bytes:", "", *group(new, folder), ""]
        if same:
            s += [f"The other {len(same)} came back with the bytes they had before this checkpoint:", "", *group(same, folder, names=False), ""]
    elif wrote:
        s += [f"These stages wrote {len(wrote)} files. Each came back with the bytes it had before this checkpoint:", "",
              *group(same, folder, names=False), ""]
    else:
        s += ["These stages wrote no file the build names.", ""]
    s += ["Against the last commit, git reports in the system's folder:", ""]
    s += ([f"- `{x}`" for x in status] if status else ["- no change: every generated file came back byte for byte."]) + [""]
    if rec["regenerated_differently"]:
        s += ["**An accepted file came back different.** Rebuilding the earlier stages changed:", "",
              *[f"- `{p}`" for p in rec["regenerated_differently"]], "",
              "The build is not deterministic for these files. Reject this checkpoint.", ""]
    s += ["## What was sealed", ""]
    if rec["sealed"]:
        for i in rec["sealed"]:
            s += [f"- `{i}`", f"  - `{inspect} {where(meta, i)} --evidence {evidence} --token {evidence.parent / 'state' / 'platform' / 'operator.token'} --reads`"]
        s += [""]
    else:
        s += ["These stages seal nothing.", ""]
    s += ["## What the machine already checked", "",
          "Each command below ran and passed. A record names its evidence file.", ""]
    s += [f"- stage {d['stage']}, {d['name']}" + (f": record `{d['record'][-1]}`" if d["record"] else "") for d in rec["commands"] if d["exit"] == 0]
    other = [d for d in rec["commands"] if d["exit"] != 0]
    if other:
        s += ["", "These commands ended with a nonzero exit that the build reads as an answer, not a refusal:", ""]
        s += [f"- stage {d['stage']}, {d['name']}: exit {d['exit']}" for d in other]
    s += ["", f"The build's full output: `{run.folder / (c + '.build.txt')}`.", ""]
    s += ["## What only a person can judge", "", questions, ""]
    s += ["## How to decide", "",
          f"- Accept: `{orch} accept {run.name}`. The run records the digest of every file this checkpoint covers"
          + (", and the next checkpoint can start." if c != run.checkpoints[-1][0] else ", and the run is complete."),
          f"- Reject: `{orch} reject {run.name} --reason \"<what is wrong>\"`. The run ends. The designer fixes the ledger, and a new run starts.",
          "- A file changed after this sheet was written blocks acceptance, and the next checkpoint names it.", "",
          "## The worker's reading", "",
          "A worker may explain the changes here in plain words. This section only explains: the facts above and the decision stay with the machine and the reviewer.", ""]
    return "\n".join(s)


def start(args: list[str], flags: dict) -> int:
    if len(args) != 2 or args[0] not in CHECKPOINTS or (args[0] == "domain") != ("--platform" in flags):
        print(__doc__)
        return 2
    kind, folder = args[0], Path(args[1]).resolve()
    name = folder.name.upper()
    led = folder / "dossier" / f"CR_{CR}_FULL_{kind.upper()}_LEDGER_{name}.md"
    if not led.is_file():
        raise Refused(f"refused: {led} is missing")
    into = Path(flags.get("--into", WORKSPACE)).resolve()
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    run_name = f"{folder.name}.CR_{CR}.{stamp}"
    rf = into / LOG_DIR / run_name
    if rf.exists():
        raise Refused(f"refused: {rf} exists. Wait one second and start again")
    rf.mkdir(parents=True)
    meta = {"run": run_name, "kind": kind, "cr": CR, "folder": str(folder),
            "platform": str(Path(flags["--platform"]).resolve()) if kind == "domain" else None,
            "into": str(into), "worker": flags.get("--worker", os.environ.get("ORCH_WORKER", "human")),
            "ledger": str(led), "ledger_digest": digest(led), "checkpoints": CHECKPOINTS[kind]}
    (rf / "run.json").write_text(json.dumps(meta, indent=1) + "\n")
    (into / LOG_DIR / ACTIVE).write_text(run_name + "\n")
    run = Run(rf)
    run.log({"checkpoint": None, "argv": ["orch.py", "start", *args, *[x for kv in flags.items() for x in kv]], "cwd": os.getcwd()})
    print(f"run {run_name}")
    return advance(run)


def advance(run: Run) -> int:
    """Run the next checkpoint, and print its sheet."""
    done = run.done()
    cps = run.checkpoints
    if done:
        last = done[-1]
        rec = json.loads((run.folder / f"{last}.json").read_text())
        if rec["exit"] != 0:
            raise Refused(f"refused: the build refused at {last}, so the run ends. Start a new run once the cause is fixed")
        d = run.decision(last)
        if d is None:
            raise Refused(f"refused: {last} waits for a person to accept or reject it: {run.folder / (last + '.md')}")
        if d == "reject":
            raise Refused(f"refused: a person rejected {last}, so the run ends. Start a new run once the ledger is fixed")
        acc = json.loads((run.folder / f"{last}.accept.json").read_text())
        moved = changed(acc["manifest"])
        if moved:
            raise Refused("refused: these files changed after a person accepted " + last + ":\n"
                          + "\n".join(f"  {p}" for p in moved) + "\nRestore them, or start a new run")
        if len(done) == len(cps):
            raise Refused("refused: the run is complete. Every checkpoint is accepted")
    if digest(Path(run.meta["ledger"])) != run.meta["ledger_digest"]:
        raise Refused(f"refused: {run.meta['ledger']} changed after the run started. Start a new run")
    i = len(done)
    c, through = cps[i]
    first = cps[i - 1][1] + 1 if i else 1
    print(f"checkpoint {c}: stages {first} to {through}", flush=True)
    code = run_checkpoint(run, c, through, first)
    if code != 0:
        close(run)
    print((run.folder / f"{c}.md").read_text())
    print(f"sheet {run.folder / (c + '.md')}")
    return code


def decide(run: Run, verdict: str, reason: str | None) -> int:
    done = run.done()
    if not done:
        raise Refused("refused: the run has no checkpoint to decide")
    c = done[-1]
    if run.decision(c):
        raise Refused(f"refused: {c} is already decided")
    rec = json.loads((run.folder / f"{c}.json").read_text())
    if verdict == "accept":
        if rec["exit"] != 0:
            raise Refused(f"refused: the build refused at {c}, and a refusal has nothing to accept")
        if rec["regenerated_differently"]:
            raise Refused(f"refused: {c} regenerated accepted files differently, and only a rejection fits")
        moved = changed(rec["manifest"])
        if moved:
            raise Refused(f"refused: these files changed after the sheet for {c} was written:\n"
                          + "\n".join(f"  {p}" for p in moved) + "\nRestore them, or start a new run")
    m = json.dumps(rec["manifest"], sort_keys=True).encode()
    out = {"checkpoint": c, "verdict": verdict, "at": now(), "by": "person", "reason": reason,
           "sheet_digest": digest(run.folder / f"{c}.md"), "manifest_digest": hashlib.sha256(m).hexdigest(),
           "manifest": rec["manifest"]}
    (run.folder / f"{c}.{verdict}.json").write_text(json.dumps(out, indent=1) + "\n")
    if verdict == "reject" or c == run.checkpoints[-1][0]:
        close(run)
    print(f"{verdict}ed {c} of {run.name}")
    return 0


def status(run: Run) -> int:
    print(f"run {run.name}: {run.meta['kind']} {Path(run.meta['folder']).name}, CR_{run.meta['cr']}, worker {run.meta['worker']}")
    for c, through in run.checkpoints:
        f = run.folder / f"{c}.json"
        if not f.is_file():
            print(f"  {c}  not built")
            continue
        rec = json.loads(f.read_text())
        state = "refused" if rec["exit"] != 0 else (run.decision(c) + "ed" if run.decision(c) else "waits for a person")
        print(f"  {c}  {state}  {run.folder / (c + '.md')}")
    return 0


def show_log(run: Run) -> int:
    for x in (run.folder / "log.jsonl").read_text().splitlines():
        d = json.loads(x)
        argv = (f"[{d['tool']}] " if d.get("tool") else "") + (" ".join(d["argv"]) if d.get("argv") else d.get("file") or "")
        print(f"{d['at']}  {d['source']:<6} {d.get('checkpoint') or '-':<3} {str(d.get('exit', '')):>3}  {argv}")
    return 0


def kind_of(argv: list[str]) -> str:
    """A command's kind: its program, and its subcommand or script."""
    argv = [a for a in argv]
    while len(argv) > 1 and re.match(r"^[A-Za-z_][A-Za-z0-9_]*=", argv[0]):
        argv = argv[1:]  # a shell assignment before the command
    prog = Path(argv[0].rstrip(";")).name
    rest = [a for a in argv[1:] if not a.startswith("-")]
    if prog.startswith("python") and rest:
        return f"python {Path(rest[0]).name}" + (f" {rest[1]}" if Path(rest[0]).name in ("build.py", "orch.py", "ledger.py") and len(rest) > 1 else "")
    if prog in ("git", "cargo") and rest:
        return f"{prog} {rest[0]}"
    return prog


def analyze(flags: dict) -> int:
    root = Path(flags.get("--into", WORKSPACE)).resolve() / LOG_DIR
    counts: dict[str, int] = {}
    runs = sorted(p for p in root.iterdir() if (p / "log.jsonl").is_file()) if root.is_dir() else []
    for r in runs:
        for x in (r / "log.jsonl").read_text().splitlines():
            d = json.loads(x)
            k = kind_of(d["argv"]) if d.get("argv") else f"{d['source']} {d.get('tool', '?')}"
            counts[k] = counts.get(k, 0) + 1
    print(f"{len(runs)} runs in {root}")
    for k, n in sorted(counts.items(), key=lambda kv: (-kv[1], kv[0])):
        print(f"{n:>6}  {k}")
    return 0


def main(argv: list[str]) -> int:
    a = list(argv[1:])
    flags = {}
    for flag in ("--into", "--platform", "--worker", "--reason"):
        if flag in a:
            i = a.index(flag)
            if i + 1 >= len(a):
                print(__doc__)
                return 2
            flags[flag] = a[i + 1]
            del a[i:i + 2]
    if not a:
        print(__doc__)
        return 2
    try:
        if a[0] == "start":
            return start(a[1:], flags)
        if a[0] == "analyze":
            return analyze(flags)
        if len(a) != 2:
            print(__doc__)
            return 2
        run = Run(find(a[1], flags))
        cmd = a[0]
        if cmd not in ("continue", "status", "accept", "reject", "log"):
            print(__doc__)
            return 2
        if cmd in ("continue", "accept", "reject"):
            run.log({"checkpoint": None, "argv": ["orch.py", *a[:2], *[x for kv in flags.items() for x in kv]], "cwd": os.getcwd()})
        try:
            if cmd == "continue":
                return advance(run)
            if cmd == "status":
                return status(run)
            if cmd == "accept":
                return decide(run, "accept", flags.get("--reason"))
            if cmd == "reject":
                if "--reason" not in flags:
                    raise Refused("refused: a rejection gives its reason with --reason")
                return decide(run, "reject", flags["--reason"])
            return show_log(run)
        finally:
            run.merge()
    except Refused as r:
        print(r)
        return 1


def find(run: str, flags: dict) -> Path:
    """A run by its name, in `<into>/transformation_log/`, or by its folder."""
    p = Path(run)
    if p.is_dir():
        return p.resolve()
    return Path(flags.get("--into", WORKSPACE)).resolve() / LOG_DIR / run


if __name__ == "__main__":
    sys.exit(main(sys.argv))

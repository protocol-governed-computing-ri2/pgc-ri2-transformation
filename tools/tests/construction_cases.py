"""Prove the construction rows that hold by construction's own code, on a real genesis proposal.

    python3 -I tools/tests/construction_cases.py <construct> <genesis proposal> --components <dir>

Each case runs construction in a scratch folder, and compares what it seals and what it decides. A record's
observational part holds the run's duration, so the cases compare the determinative part:

| Case | Rows |
|---|---|
| the same proposal twice builds the same snapshot, byte for byte | GC-9, SM-10 |
| a full evidence folder changes nothing: the same snapshot and the same decisions | AI-15, EN-13, EV-4 |
| shuffled candidates give the same report, the same decisions and the same snapshot | GS-8 |
| moved files give the same snapshot | ID-7, ID-8, ID-9, MB-6 |
| acceptance passes the snapshot right after sealing | GC-13 |
| a closure failure and a rule refusal leave different consequences | CA-12, EE-7, SM-4 |
| judging seals nothing, and acceptance writes nothing | AI-3 |
| authority comes only from the authority field, never from another field or a category | CA-1, GS-9 |
| construction takes no input but a proposal and its declared flags | DP-5 |
| a record's observational part changes no answer, and its determinative part does | EV-7 |
| snapshot, record, artifact and actor identities take different forms | EV-15 |
| construction's code opens no network connection | IB-15 |

A rewritten proposal names each file by its absolute path, so it can sit anywhere. The tool never
writes inside the repository. It prints one line per case, then `<n> cases, <m> failed`, and exits 1
on any failure. Uses only the Python standard library.
"""

from __future__ import annotations

import filecmp
import hashlib
import json
import random
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "lib"))
import operator_key  # noqa: E402
import store as snapshot_store  # noqa: E402

ENTRY = re.compile(r"^(\s*- \{identity: \S+, file: )(\S+)(, sha256: \w+\})$", re.M)



def where(store: Path, identity: str) -> Path:
    """The folder of the snapshot an identity names, through the store's names index (D42), or the
    identity under the store when the index lists none."""
    try:
        return snapshot_store.where(store, identity)
    except FileNotFoundError:
        return store / identity


def run(cmd: list) -> subprocess.CompletedProcess:
    return subprocess.run([str(c) for c in cmd], capture_output=True, text=True)


def sealed(out: str) -> str | None:
    m = re.search(r"^sealed snapshot (\w+)", out, re.M)
    return m.group(1) if m else None


def recorded(out: str) -> str | None:
    m = re.search(r"^recorded (\w+)", out, re.M)
    return m.group(1) if m else None


def report(out: str) -> str:
    """What construction decided, without the lines that name where it wrote."""
    return "\n".join(l for l in out.splitlines() if not l.startswith(("recorded ", "sealed snapshot ", "sealed the ", "named ", "proposal ")))


def same_tree(a: Path, b: Path) -> bool:
    c = filecmp.dircmp(a, b)
    if c.left_only or c.right_only or c.funny_files:
        return False
    if any(not filecmp.cmp(a / f, b / f, shallow=False) for f in c.common_files):
        return False
    return all(same_tree(a / d, b / d) for d in c.common_dirs)


def rewrite(proposal: Path, out: Path, place=None, shuffle: bool = False, spoil: str | None = None,
            edit: tuple[str, str, str] | None = None) -> Path:
    """Write the proposal again at `out`, each file by its absolute path. `place` moves each file
    first; `shuffle` reorders each list; `spoil` replaces one text in the result; `edit` is a file
    name, an old text and a new one: the file is copied beside `out` with the change, and the
    proposal lists the copy's digest, so construction reads the changed bytes."""
    text = proposal.read_text()

    def absolute(m: re.Match) -> str:
        src = (proposal.parent / m.group(2)).resolve()
        dst = place(src) if place else src
        if edit and src.name == edit[0]:
            body = src.read_text()
            assert edit[1] in body, edit[1]
            dst = out.parent / f"edited_{src.name}"
            dst.write_text(body.replace(edit[1], edit[2], 1))
            return f"{m.group(1)}{dst}, sha256: {hashlib.sha256(dst.read_bytes()).hexdigest()}}}"
        return f"{m.group(1)}{dst}{m.group(3)}"

    text = ENTRY.sub(absolute, text)
    if shuffle:
        lines = text.split("\n")
        runs, i = [], 0
        while i < len(lines):
            if ENTRY.match(lines[i]):
                j = i
                while j < len(lines) and ENTRY.match(lines[j]):
                    j += 1
                runs.append((i, j))
                i = j
            else:
                i += 1
        rng = random.Random(7)
        for i, j in runs:
            part = lines[i:j]
            rng.shuffle(part)
            lines[i:j] = part
        text = "\n".join(lines)
    if spoil:
        old, new = spoil.split("=>")
        at = text.index("candidates:") if old.startswith("sha256") else 0
        assert old in text[at:], old
        text = text[:at] + text[at:].replace(old, new, 1)
    out.write_text(text)
    return out


def determined(evidence: Path, out: str) -> dict:
    """The record's determinative part, without the proposal's own digest."""
    r = recorded(out)
    if not r:
        return {}
    d = json.loads((evidence / f"{r}.json").read_text())["determinative"]
    return {k: v for k, v in d.items() if k != "subject_ref"}


def plain_profile(proposal: Path) -> str:
    """The profile a proposal claims."""
    return re.search(r"^\s*claimed_profile: (\S+)", proposal.read_text(), re.M).group(1)


def consequence(evidence: Path, out: str) -> str | None:
    return determined(evidence, out).get("consequence")


def main(argv: list[str]) -> int:
    if len(argv) != 5 or argv[3] != "--components":
        print(__doc__)
        return 2
    construct, proposal, cache = Path(argv[1]).resolve(), Path(argv[2]).resolve(), Path(argv[4]).resolve()
    results: list[tuple[str, bool, str]] = []
    with tempfile.TemporaryDirectory() as tmp:
        t = Path(tmp)
        plain = rewrite(proposal, t / "plain.yaml")
        profile = plain_profile(proposal)
        shape = f"PBSH_{profile.removeprefix('platform::PPNP_')}.yaml"
        operator_key.make(construct, t, profile)

        def seal(p: Path, name: str, evidence: str | None = None) -> tuple[subprocess.CompletedProcess, Path]:
            snaps = t / f"snaps_{name}"
            ev = t / (evidence or f"ev_{name}")
            return run([construct, p, "--evidence", ev, "--seal", snaps, "--components", cache]), snaps

        r1, s1 = seal(plain, "one")
        r2, s2 = seal(plain, "two")
        id1, id2 = sealed(r1.stdout), sealed(r2.stdout)
        ok = bool(id1) and id1 == id2 and same_tree(where(s1, id1).parents[2], where(s2, id2).parents[2]) \
            and determined(t / "ev_one", r1.stdout) == determined(t / "ev_two", r2.stdout)
        results.append(("the same proposal twice builds the same snapshot, byte for byte", ok, f"{id1} and {id2}"))

        r3, _ = seal(plain, "three", evidence="ev_one")
        ok = sealed(r3.stdout) == id1 and determined(t / "ev_one", r3.stdout) == determined(t / "ev_one", r1.stdout)
        results.append(("a full evidence folder changes nothing: the same snapshot and the same decisions", ok, sealed(r3.stdout) or r3.stdout[-300:]))

        r4, _ = seal(rewrite(proposal, t / "shuffled.yaml", shuffle=True), "shuffled")
        ok = sealed(r4.stdout) == id1 and sorted(report(r4.stdout).splitlines()) == sorted(report(r1.stdout).splitlines()) \
            and determined(t / "ev_shuffled", r4.stdout) == determined(t / "ev_one", r1.stdout)
        results.append(("shuffled candidates give the same report, the same decisions and the same snapshot", ok, sealed(r4.stdout) or r4.stdout[-300:]))

        moved = t / "moved"

        def place(src: Path) -> Path:
            dst = moved / f"elsewhere_{len(list(moved.rglob('*.*'))) if moved.exists() else 0}" / f"renamed{src.suffix}"
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, dst)
            return dst

        r5, _ = seal(rewrite(proposal, t / "moved.yaml", place=place), "moved")
        results.append(("moved files give the same snapshot", sealed(r5.stdout) == id1, sealed(r5.stdout) or r5.stdout[-300:]))

        acc = run([construct, "--accept", where(s1, id1)]) if id1 else None
        results.append(("acceptance passes the snapshot right after sealing", bool(acc) and acc.returncode == 0,
                         (acc.stdout + acc.stderr)[-200:] if acc else "nothing sealed"))

        nobase = rewrite(proposal, t / "nobase.yaml", spoil="baseline: none=>baseline: " + "a" * 64)
        (t / "empty").mkdir()
        rc = run([construct, nobase, "--evidence", t / "ev_closure", "--snapshots", t / "empty"])
        bad = rewrite(proposal, t / "bad.yaml", spoil="sha256: =>sha256: 0")
        rr = run([construct, bad, "--evidence", t / "ev_rule"])
        c1, c2 = consequence(t / "ev_closure", rc.stdout), consequence(t / "ev_rule", rr.stdout)
        ok = c1 == "refused_closure_failure" and c2 == "refused_by_rule"
        results.append(("a closure failure and a rule refusal leave different consequences", ok, f"{c1} and {c2}"))
        lacked = [json.loads(f.read_bytes())["determinative"].get("missing") for d in ("ev_closure", "ev_rule") for f in (t / d).glob("*.json")]
        ok = len(lacked) == 2 and lacked[0] is not None and lacked[0]["prerequisite"] == "a" * 64 and "names no snapshot" in lacked[0]["basis"] \
            and str(t) not in lacked[0]["basis"] and lacked[1] is None
        results.append(("a closure failure names what was missing and why", ok, str(lacked)))

        workspace = construct.parents[3]
        inspect = workspace / "pgc-ri2-snapshot" / "target" / "release" / "inspect"

        # AI-3: construction, sealing and acceptance are separate commands, and none runs another
        judged = run([construct, plain, "--evidence", t / "ev_judge"])
        before = sorted(str(f.relative_to(s1)) for f in s1.rglob("*"))
        acc2 = run([construct, "--accept", where(s1, id1)]) if id1 else None
        after = sorted(str(f.relative_to(s1)) for f in s1.rglob("*"))
        ok = judged.returncode == 0 and not sealed(judged.stdout) and not any(t.glob("snaps_judge*")) \
            and bool(acc2) and acc2.returncode == 0 and before == after and "recorded " not in acc2.stdout
        results.append(("judging seals nothing, and acceptance writes nothing", ok, judged.stdout[-200:]))

        # CA-1, GS-9: the authority field alone names the authority. A constituted authority in another
        # field grants nothing, and an unconstituted one in the authority field refuses, whatever the
        # artifact's namespace or kind says
        moved_auth = rewrite(proposal, t / "moved_auth.yaml", edit=(shape, "    authority: platform::PPAU_PLATFORM\n", ""))
        ma = run([construct, moved_auth, "--evidence", t / "ev_moved_auth"])
        nobody = rewrite(proposal, t / "nobody.yaml", edit=(shape, "    authority: platform::PPAU_PLATFORM\n", f"    authority: {profile}\n"))
        nb = run([construct, nobody, "--evidence", t / "ev_nobody"])
        ok = ma.returncode != 0 and f"refused edited_{shape}" in ma.stdout and "#MB-7" in ma.stdout \
            and nb.returncode != 0 and f"refused edited_{shape}" in nb.stdout and "#MB-7" in nb.stdout
        results.append(("authority comes only from the authority field, never from another field or a category", ok, (ma.stdout + nb.stdout)[-400:]))

        # DP-5: no private way in. Construction takes a proposal and its declared flags, and refuses anything else
        extra = run([construct, plain, "--domain", "web_mail", "--evidence", t / "ev_extra"])
        ok = extra.returncode == 2 and not (t / "ev_extra").exists() and "usage: construct" in extra.stdout + extra.stderr
        results.append(("construction takes no input but a proposal and its declared flags", ok, (extra.stdout + extra.stderr)[-200:]))

        # EV-7: only the determinative part decides, from the reading side
        ok, detail = False, "nothing sealed"
        if id1 and inspect.exists():
            run([inspect, "--new-token", t / "operator.token"])
            ask = lambda ev: run([inspect, where(s1, id1), "--evidence", ev, "--token", t / "operator.token", "platform::PBRO_DETERMINATIONS_ABOUT", f"identity={plain_profile(proposal)}"]).stdout
            first = ask(t / "ev_one")
            record = t / "ev_one" / f"{recorded(r1.stdout)}.json"
            d = json.loads(record.read_bytes())
            d["observational"]["duration"] = "999999ms"
            changed = json.dumps(d, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()
            record.unlink()
            (t / "ev_one" / f"{hashlib.sha256(changed).hexdigest()}.json").write_bytes(changed)
            second = ask(t / "ev_one")
            d["determinative"]["consequence"] = "refused_by_rule"
            spoiled = json.dumps(d, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()
            (t / "ev_one" / f"{hashlib.sha256(changed).hexdigest()}.json").unlink()
            (t / "ev_one" / f"{hashlib.sha256(spoiled).hexdigest()}.json").write_bytes(spoiled)
            third = ask(t / "ev_one")
            ok = bool(first) and first == second and third != first
            detail = f"{first[:120]} | {second[:120]} | {third[:120]}"
        results.append(("a record's observational part changes no answer, and its determinative part does", ok, detail))

        # EV-15: four identities stay apart
        root = json.loads((where(s1, id1) / "root.json").read_text()) if id1 else {}
        names = [l.get("name", "") for m in root.get("members", []) for pt in m["parts"] for l in pt["leaves"] if l.get("type") == "artifact"]
        leaves = "".join(f.read_text() for f in where(s1, id1).parents[2].rglob("*.json")) if id1 else ""
        actors = {a for x in re.findall(r'"accepted_by":\[([^\]]*)\]', leaves) for a in re.findall(r'"([^"]+)"', x)}
        hexed = re.compile(r"^[0-9a-f]{64}$")
        rid = recorded(r1.stdout) or ""
        ok = bool(id1) and hexed.match(id1) and hexed.match(rid) and id1 != rid and bool(names) \
            and all(re.match(r"^[a-z_]+::[A-Z0-9_]+$", n) for n in names) and bool(actors) \
            and all(re.match(r"^[a-z_]+$", a) for a in actors)
        results.append(("snapshot, record, artifact and actor identities take different forms", bool(ok), f"{id1} {rid} {names[:3]} {sorted(actors)[:3]}"))

        # IB-15: no system builds itself through its own boundary; construction opens no port
        source = construct.parents[2]
        net = [str(f.relative_to(source)) for f in (source / "src").rglob("*.rs") if re.search(r"std::net|TcpListener|TcpStream|UdpSocket", f.read_text())]
        deps = re.findall(r"^(\w[\w-]*)\s*=", (source / "Cargo.toml").read_text().split("[dependencies]")[-1], re.M)
        risky = [d for d in deps if re.search(r"http|net|tokio|hyper|reqwest|socket", d)]
        results.append(("construction's code opens no network connection", not net and not risky, f"{net} {risky}"))

    failed = 0
    for name, ok, detail in results:
        print(f"{'ok    ' if ok else 'FAILED'} {name}")
        if not ok:
            failed += 1
            print(f"       {detail}")
    print(f"\n{len(results)} cases, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

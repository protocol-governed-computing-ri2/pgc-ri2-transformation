"""Ask a sealed snapshot what it declares, and check that the inspector answers that and nothing else.

    python3 -I tools/tests/inspector_cases.py <inspect> <domain's executable snapshot> <the platform's CONDITIONS.md> <PLATFORM_CONCERNS.md>

The tool copies the snapshot's store to a temporary folder, with a token and an evidence folder of
its own. It asks every read the snapshot declares, about the domain's first record type, then asks
what the inspector must refuse. It forges three stores: one with a changed leaf, one whose snapshot
lacks a projection, and a folder nobody sealed. It opens the web page on the genesis too, where each
explanation of a condition must stand beside that condition, and nowhere else. The page of the platform's
concerns must link every artifact of the platform, and name whatever its catalog leaves out.

It prints one line per case and `<n> cases, <failed> failed`. Uses only the Python standard library.
"""
from __future__ import annotations

import hashlib
import html
import json
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.request
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent)]
from acceptance_cases import drop_projection, reseal  # noqa: E402

READS = "platform::PBRO_"


def tree(folder: Path) -> dict[str, str]:
    return {str(f.relative_to(folder)): hashlib.sha256(f.read_bytes()).hexdigest() for f in sorted(folder.rglob("*")) if f.is_file()}


def rules_page(binary: str, seal: Path, evidence: Path, token: Path, *explain: str, page: str = "rules") -> str:
    """One page of one seal, the rules page unless named, as a browser gets it."""
    server = subprocess.Popen([binary, str(seal), "--evidence", str(evidence), "--token", str(token), *explain, "--serve", "--port", "0"],
                              stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)
    try:
        base, key = server.stdout.readline().split(" at ")[1].strip().split("?")
        with urllib.request.urlopen(f"{base}{page}?{key}") as got:
            return got.read().decode()
    finally:
        server.terminate()
        server.wait()


def explanations(binary: str, seal: Path, t: Path, evidence: Path, file: Path) -> list[tuple[str, bool, str]]:
    text = file.read_text()
    says = [html.escape(s) for s in re.findall(r"^### .+\n\n(.+)\n\nRefuses: ", text, re.M)]
    page = html.unescape(rules_page(binary, seal, evidence, t / "token", "--explain", str(file)))
    absent = [s for s in says if html.unescape(s) not in page]
    bare = html.unescape(rules_page(binary, seal, evidence, t / "token"))
    # an entry whose condition changed since: its digest no longer matches, so its sentence must not show
    head, own = re.search(r"^### (.+ · `(\w+)`)$", text, re.M).groups()
    (t / "stale.md").write_text(text.replace(head, head.replace(own, "0" * 12)).replace(html.unescape(says[0]), "A sentence that went stale."))
    stale = html.unescape(rules_page(binary, seal, evidence, t / "token", "--explain", str(t / "stale.md")))
    return [("the page shows each explanation of the platform's conditions", bool(says) and not absent, "; ".join(absent[:3])),
            ("the page explains nothing when nobody gives it the explanations", "An explanation from outside the seal" not in bare, "it explains"),
            ("an explanation of a condition that changed never shows", "A sentence that went stale." not in stale and "An explanation from outside the seal" in stale, "it shows")]


def concerns(binary: str, seal: Path, t: Path, evidence: Path, file: Path, held: dict[str, list[str]]) -> list[tuple[str, bool, str]]:
    """The page of concerns: it links all that the platform holds, and it says where its catalog falls short."""
    def page(*given: str) -> str:
        return html.unescape(rules_page(binary, seal, evidence, t / "token", *given, page="concerns" if given else ""))

    text, apart = file.read_text(), "The catalog and this seal disagree"
    whole = page("--concerns", str(file))
    links = re.findall(r'href="./artifact/(platform::\w+)"', whole)
    absent = sorted({i for ids in held.values() for i in ids} - set(links))
    kind = next(k for k, ids in held.items() if k == "storage" and ids)
    (t / "short.md").write_text(text.replace(f", {kind}]", "]", 1))
    short = page("--concerns", str(t / "short.md"))
    # the store of every release has a menu of its own
    store, given = next(p for p in seal.parents if (p / "names.json").is_file()), ("--concerns", str(file))
    home, every = (html.unescape(rules_page(binary, store, evidence, t / "token", *given, page=p)) for p in ("", "all/latest/concerns"))
    missing = sorted({i for ids in held.values() for i in ids} - set(re.findall(r'href="/s/\w+/artifact/(platform::\w+)"', every)))
    (t / "broken.md").write_text(text.replace("    asks: ", "    says: ", 1))
    broken = subprocess.run([binary, str(seal), "--evidence", str(evidence), "--token", str(t / "token"), "--concerns", str(t / "broken.md"), "--serve", "--port", "0"],
                            capture_output=True, text=True, timeout=30)
    return [("the page of concerns links every artifact of the platform", len(links) > 100 and not absent and apart not in whole, "; ".join(absent[:3]) or "it disagrees"),
            ("a kind that the catalog leaves out is named on the page", apart in short and f"the kind {kind} has no home" in short, "it stays silent"),
            ("a server without the catalog offers no page of concerns", 'href="./concerns"' not in page() and 'href="./concerns"' in whole, "it offers one"),
            ("the menu and the page of all systems offer the concerns too", 'href="./concerns"' in home and not missing and apart not in every, "; ".join(missing[:3]) or "no entry"),
            ("a catalog in another layout stops the start", broken.returncode == 1 and "no catalog of concerns holds the line" in broken.stdout, broken.stdout[:200])]


def main(binary: str, snapshot: Path, conditions: Path, catalog: Path) -> int:
    binary, snapshot = str(Path(binary).resolve()), snapshot.resolve()
    results: list[tuple[str, bool, str]] = []
    with tempfile.TemporaryDirectory() as tmp:
        t = Path(tmp)
        store = snapshot.parents[4]
        system, within = snapshot.relative_to(store).parts[1], snapshot.relative_to(store)

        def copy(name: str) -> Path:
            for part in ("genesis", system):
                shutil.copytree(store / within.parts[0] / part, t / name / within.parts[0] / part)
            shutil.copyfile(store / "names.json", t / name / "names.json")
            return t / name

        def ask(*asked: str, at: Path, token: bool = True) -> tuple[int, str, list[dict]]:
            """The exit code, what the inspector said, and the records this read left."""
            before = set(evidence.glob("*.json"))
            done = subprocess.run([binary, str(at), "--evidence", str(evidence), *(["--token", str(t / "token")] if token else []), *asked],
                                  capture_output=True, text=True)
            left = [json.loads(f.read_bytes())["determinative"] for f in sorted(set(evidence.glob("*.json")) - before)]
            return done.returncode, (done.stdout + done.stderr).strip(), left

        evidence = t / "evidence"
        evidence.mkdir()
        subprocess.run([binary, "--new-token", str(t / "token")], capture_output=True, check=True)
        clean = copy("clean")
        snap, genesis = clean / within, clean / within.parts[0] / "genesis" / "releases" / "0" / "binding"
        untouched = tree(clean)

        code, said, _ = ask("--reads", at=snap)
        declared = {m[0]: (m[1].split(", ") if m[1] else [], m[2].split(", ")) for m in re.findall(r"^(\S+)\n  inputs: (.*)\n  answer: (.*)$", said, re.M)}
        types = json.loads(ask(f"{READS}ARTIFACTS_BY_KIND", "kind=record_type", at=snap)[1])["identities"]
        given = {"kind": "record_type", "identity": types[0], "system": system}

        shapes, classes, records = [], [], []
        for read, (inputs, fields) in declared.items():
            code, said, left = ask(read, *(f"{i}={given[i]}" for i in inputs), at=snap)
            answer = json.loads(said) if code == 0 else {}
            if not answer or not set(answer) <= set(fields):
                shapes.append(f"{read}: {said[:120]}")
            shown = ask("--show", read, at=snap)[1]
            if not re.search(r'"class": ("read"|\{\s+"follows": \[\s+")', shown):
                classes.append(f"{read}: {shown[:120]}")
            if [r["consequence"] for r in left] != ["admitted"] or left[0]["subject_ref"] != read:
                records.append(f"{read}: {left}")
        results.append(("every declared read answers in its declared shape", bool(declared) and not shapes, "; ".join(shapes)))
        results.append(("every declared read says whether it reads or queries", bool(declared) and not classes, "; ".join(classes)))

        def refused(name: str, says: str, *asked: str, at: Path = snap, token: bool = True, leaves: int = 1) -> None:
            code, said, left = ask(*asked, at=at, token=token)
            ok = code == 1 and says in said and len(left) == leaves and all(r["consequence"].startswith("refused") for r in left)
            results.append((name, ok, f"{said[:200]} | {[r['consequence'] for r in left]}"))

        by_kind, by_identity = f"{READS}ARTIFACTS_BY_KIND", f"{READS}ARTIFACT_BY_IDENTITY"
        refused("a question nobody declared is refused", "", f"{READS}SECRETS", f"identity={types[0]}")
        refused("an input of the wrong form is refused", "does not fit what the input holds", by_kind, "kind=Not A Kind")
        refused("an identity nobody declared is refused", "", by_identity, f"identity={system}::DPRT_NOBODY")
        refused("a read without the operator token is refused", "no standing", by_kind, "kind=record_type", token=False)
        results.append(("every read and every refusal writes a record", not records and all(ok for _, ok, _ in results[2:]), "; ".join(records)))
        # a role change names its subject as `<snapshot>#<role>`, and the read still answers with an identity
        about = "a" * 64
        change = json.dumps({"determinative": {"record_type": "role_change", "consequence": "admitted", "governing_ref": types[0], "subject_ref": f"{about}#keeper"}},
                            sort_keys=True, separators=(",", ":")).encode()
        (evidence / f"{hashlib.sha256(change).hexdigest()}.json").write_bytes(change)
        code, said, _ = ask(f"{READS}DETERMINATIONS_ABOUT", f"identity={types[0]}", at=snap)
        found = [r["subject_ref"] for r in json.loads(said)["records"]] if code == 0 else []
        results.append(("a read about an artifact that a role change names still answers", found == [about], said[:200]))
        results += explanations(binary, genesis, t, evidence, conditions)
        vocabulary = json.loads(ask(f"{READS}ARTIFACT_BY_IDENTITY", "identity=platform::PPKV", at=genesis)[1])["declaration"]["vocabulary"]
        held = {v["kind"]: json.loads(ask(by_kind, f"kind={v['kind']}", at=genesis)[1])["identities"] for v in vocabulary if v["road"] == "platform" and v.get("track")}
        results += concerns(binary, genesis, t, evidence, catalog, held)
        results.append(("every declared read leaves the snapshot as it was", tree(clean) == untouched, "the store changed"))

        # nothing answers from what nobody sealed. The inspector stops before it knows the platform's
        # readers, so these leave no record
        changed = copy("changed")
        leaf = sorted((changed / within.parts[0] / system / "artifacts").rglob("*.json"))[0]
        leaf.write_bytes(leaf.read_bytes().replace(b'"kind"', b'"kine"', 1))
        refused("a changed leaf is refused", "snapshot ", by_kind, "kind=record_type", at=changed / within, leaves=0)
        (t / "unsealed").mkdir()
        shutil.copytree(clean / within.parts[0] / system / "artifacts", t / "unsealed" / "artifacts")
        refused("a folder nobody sealed is refused", "snapshot ", by_kind, "kind=record_type", at=t / "unsealed", leaves=0)
        lacking = copy("lacking") / genesis.relative_to(clean)
        drop_projection(lacking, "kind_index")
        refused("a snapshot without a projection the read needs is refused", "holds no kind_index projection", by_kind, "kind=door", at=reseal(lacking))

    # the inspector reads, so it holds nothing that could run a component
    crate = (Path(binary).parents[2] / "crates" / "inspector" / "Cargo.toml").read_text()
    needs = re.findall(r"^([\w-]+)\s*=\s*\{", crate.split("[dependencies]")[-1], re.M)
    results.append(("the inspector links no component host", needs == ["pgc-ri2-snapshot-format"], f"it links {', '.join(needs)}"))

    failed = 0
    for name, ok, detail in results:
        print(f"{'ok    ' if ok else 'FAILED'} {name}")
        if not ok:
            failed += 1
            print(f"       {detail}")
    print(f"\n{len(results)} cases, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    if len(sys.argv) != 5:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1], *map(Path, sys.argv[2:])))

"""A dossier's manifest: the one list of the files that define a system (plan step 4c).

Each dossier holds `MANIFEST_<SYSTEM>.yaml`. It lists the decision log, the other files a release
carries, and every change request in order, each with the files that make it:

    system: web_mail
    decisions: DOMAIN_DECISIONS_WEB_MAIL.md
    also: []
    changes:
      - cr: 0
        request: change_requests/cr_0/CR_0_CONTRACT_WEB_MAIL.md
        ledger: CR_0_FULL_DOMAIN_LEDGER_WEB_MAIL.md
      - cr: 1
        request: change_requests/cr_1/CR_1_CONTRACT_WEB_MAIL.md
        diff: CR_1_DIFF_WEB_MAIL.md
        ledger: CR_1_FULL_DOMAIN_LEDGER_WEB_MAIL.md

Every path is relative to the dossier. The tools read a system's requirement files only through
this module, so a file's name decides nothing: the manifest says which file plays which part. The
manifest names files, and the evidence keeps their digests: the derivation record and the release
package record each file's sha256.

`package_to_ledger.py` writes the entry of each change request it projects. A system whose ledger a
worker keeps by hand writes its manifest once, by hand. Check a dossier with

    python3 -I tools/lib/manifest.py check <dossier>

It refuses a listed file that is missing, a change request out of order, and a dossier file the
manifest does not list. Uses only the Python standard library.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ledger  # noqa: E402

ROLES = ("request", "diff", "ledger")
# what a dossier holds that a machine writes from the listed files: the CR tools' output beside each
# request, and a platform's seeds
UNLISTED = ("carry", "diagrams", "package.yaml", "seeds")


class ManifestError(Exception):
    pass


def path_of(dossier: Path) -> Path:
    """The dossier's manifest. A dossier holds exactly one."""
    found = [p for p in dossier.iterdir() if p.name.startswith("MANIFEST_") and p.suffix == ".yaml"]
    if len(found) != 1:
        raise ManifestError(f"{dossier} holds {len(found)} manifests, and a dossier holds exactly one, MANIFEST_<SYSTEM>.yaml")
    return found[0]


def read(dossier: Path) -> dict:
    """The manifest, read and checked for shape: its system, its decision log, its other files, and
    its change requests numbered 0, 1, 2 and on, each with a ledger, and a diff from 1 on."""
    p = path_of(dossier)
    m = ledger.read_yaml(p.read_text())
    if not isinstance(m, dict) or not m.get("system") or not m.get("decisions"):
        raise ManifestError(f"{p.name} names no system or no decision log")
    if p.name != f"MANIFEST_{str(m['system']).upper()}.yaml":
        raise ManifestError(f"{p.name} lists system {m['system']}, so it is MANIFEST_{str(m['system']).upper()}.yaml")
    changes = m.get("changes") or []
    if not changes:
        raise ManifestError(f"{p.name} lists no change request")
    for k, c in enumerate(changes):
        if c.get("cr") != k:
            raise ManifestError(f"{p.name}: change request {k} is listed as {c.get('cr')!r}; they run 0, 1, 2 and on")
        if not c.get("ledger"):
            raise ManifestError(f"{p.name}: change request {k} names no full ledger")
        if (k > 0) != bool(c.get("diff")):
            raise ManifestError(f"{p.name}: change request {k} " + ("names no diff" if k else "names a diff, and the first has none"))
        unknown = set(c) - {"cr", "approval", *ROLES}
        if unknown:
            raise ManifestError(f"{p.name}: change request {k} names {', '.join(sorted(unknown))}, which is none of {', '.join(ROLES)}, approval")
        # the owner's approval of the request's package: who approved it, and the digest of the package
        # the request composes to. It stays here, outside the bytes it covers
        a = c.get("approval")
        if a is not None and (not isinstance(a, dict) or set(a) != {"by", "package"} or not re.fullmatch(r"[0-9a-f]{64}", str(a["package"]))):
            raise ManifestError(f"{p.name}: change request {k} gives an approval that is not `by` and `package`, a digest")
    m["also"] = m.get("also") or []
    m["changes"] = changes
    return m


def change(dossier: Path, n: int | None = None) -> dict:
    """One change request's entry, by number; the last one when `n` is None."""
    changes = read(dossier)["changes"]
    if n is None:
        return changes[-1]
    if not 0 <= n < len(changes):
        raise ManifestError(f"{path_of(dossier).name} lists no change request {n}")
    return changes[n]


def ledger_of(dossier: Path, n: int | None = None) -> Path:
    """The full ledger of change request `n`, or of the last one."""
    return dossier / change(dossier, n)["ledger"]


def diff_of(dossier: Path, n: int) -> Path:
    """The diff of change request `n`, for `n` above 0."""
    d = change(dossier, n).get("diff")
    if not d:
        raise ManifestError(f"change request {n} has no diff")
    return dossier / d


def decisions_of(dossier: Path) -> Path:
    return dossier / read(dossier)["decisions"]


def through(dossier: Path, n: int) -> list[Path]:
    """Every file a release at change request `n` carries, in the manifest's order: the other files,
    the decision log, then each change request up to `n`."""
    m = read(dossier)
    out = [dossier / a for a in m["also"]] + [dossier / m["decisions"]]
    for c in m["changes"][: n + 1]:
        out += [dossier / c[r] for r in ROLES if c.get(r)]
    return out


def number_of(dossier: Path, ledger_file: Path) -> int:
    """The change request whose full ledger `ledger_file` is."""
    for c in read(dossier)["changes"]:
        if (dossier / c["ledger"]).resolve() == ledger_file.resolve():
            return c["cr"]
    raise ManifestError(f"{path_of(dossier).name} lists no full ledger {ledger_file.name}")


def render(m: dict) -> str:
    """The manifest's text, in one fixed form, so the same entries always give the same bytes."""
    out = [f"system: {m['system']}", f"decisions: {m['decisions']}"]
    out.append("also: []" if not m["also"] else "also:\n" + "\n".join(f"  - {a}" for a in m["also"]))
    out.append("changes:")
    for c in m["changes"]:
        out.append(f"  - cr: {c['cr']}")
        out += [f"    {r}: {c[r]}" for r in ROLES if c.get(r)]
        if c.get("approval"):
            out += ["    approval:", f"      by: {c['approval']['by']}", f"      package: {c['approval']['package']}"]
    return "\n".join(out) + "\n"


def record(dossier: Path, system: str, decisions: str, entry: dict) -> Path:
    """Add or replace one change request's entry, as `package_to_ledger.py` projects it. A new entry
    must be the next number. Return the manifest's path."""
    try:
        m = read(dossier)
    except ManifestError:
        if any(p.name.startswith("MANIFEST_") for p in dossier.iterdir()) or entry["cr"] != 0:
            raise
        m = {"system": system, "decisions": decisions, "also": [], "changes": []}
    n = entry["cr"]
    clean = {"cr": n, **{r: entry[r] for r in ROLES if entry.get(r)}}
    # a projection keeps the owner's approval; the build checks it against the package again
    kept = entry.get("approval") or (m["changes"][n].get("approval") if n < len(m["changes"]) else None)
    if kept:
        clean["approval"] = kept
    if n < len(m["changes"]):
        m["changes"][n] = clean
    elif n == len(m["changes"]):
        m["changes"].append(clean)
    else:
        raise ManifestError(f"change request {n} follows {len(m['changes']) - 1}; the manifest lists them in order")
    p = dossier / f"MANIFEST_{system.upper()}.yaml"
    p.write_text(render(m))
    return p


def check(dossier: Path) -> list[str]:
    """What is wrong with a dossier's manifest: a listed file that is missing, and a dossier file the
    manifest does not list. The CR tools' own output beside each request is no requirement file."""
    m = read(dossier)
    listed = {f.resolve() for f in through(dossier, len(m["changes"]) - 1)} | {path_of(dossier).resolve()}
    problems = [f"{f.relative_to(dossier)} is listed, and the dossier does not hold it" for f in through(dossier, len(m["changes"]) - 1) if not f.is_file()]
    for f in sorted(dossier.rglob("*")):
        rel = f.relative_to(dossier)
        if not f.is_file() or any(part.startswith(".") for part in rel.parts) or any(part in UNLISTED for part in rel.parts):
            continue
        if f.resolve() not in listed:
            problems.append(f"{rel} sits in the dossier, and the manifest does not list it")
    return problems


def main(argv: list[str]) -> int:
    if len(argv) == 3 and argv[1] == "check":
        dossier = Path(argv[2])
        try:
            problems = check(dossier)
        except ManifestError as e:
            print(f"refused: {e}")
            return 1
        m = read(dossier)
        for p in problems:
            print(f"refused: {p}")
        if not problems:
            n = len(m["changes"])
            print(f"{path_of(dossier).name}: {n} change request{'' if n == 1 else 's'}, every file listed and present")
        return 1 if problems else 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))

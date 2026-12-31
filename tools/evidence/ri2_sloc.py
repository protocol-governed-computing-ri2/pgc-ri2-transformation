"""How much of RI-2 is declared behavior, and how much is implementation, per repository and layer.

    python3 -I pgc-ri2-transformation/tools/evidence/ri2_sloc.py

**Behavior** is the YAML machine block of every lane artifact in a `registry/` folder: the block of a `.md` that
a person wrote, and the whole of a `.yaml` that a tool wrote. The tool counts the artifacts, and the block's lines without blanks
and comments.

**Implementation** is code, counted without blank lines and comments:

- `rs_impl`: Rust in the machine crates, without its test modules;
- `rs_component`: Rust in each platform's and domain's `implementation/` folder, the capability code
  that builds to WebAssembly;
- `rs_test`: Rust test modules (`#[cfg(test)]`) and `tests/` folders;
- `py_impl`: the Python tools that generate, check and seal;
- `py_test`: the Python tools that plant defects and compare readers (`*_cases.py`, `check_parity.py`).
  Docstrings do not count.

The rest is counted apart: `dossier` (change requests, ledgers, decision logs and seeds, non-blank
lines), `proposals` (proposal YAML), `cases_json` (planted defects and run cases, non-blank lines)
and `design_md` (the documents in `doc/`, non-blank lines). Machine output is left out: `target/`,
`views/`, snapshots and evidence. Rust counts are close, not exact: the tool
finds the end of a test module by counting braces.

A last table counts every source file in every repository by its type: Rust, Python, Markdown,
YAML, JSON, TOML and text. For each type it gives the files, all non-blank lines, and the lines that
carry code or data. Lock files are left out, because Cargo writes them. Uses only the Python
standard library.
"""

from __future__ import annotations

import io
import os
import re
import tokenize
from collections import defaultdict
from pathlib import Path

W = Path(__file__).resolve().parents[3]
SKIP = {".git", "target", "views", "__pycache__", ".venv", "node_modules", ".idea"}
COLUMNS = ["artifacts", "yaml_artifact", "dossier", "proposals", "cases_json", "rs_impl", "rs_component",
           "rs_test", "py_impl", "py_test", "design_md"]
MACHINE_BLOCK = re.compile(r"^```yaml\n(.*?)^```", re.M | re.S)
MACHINES = ["pgc-ri2-snapshot", "pgc-ri2-construction", "pgc-ri2-execution"]


def nonblank(text: str) -> int:
    return sum(1 for line in text.splitlines() if line.strip())


def yaml_sloc(text: str) -> int:
    return sum(1 for line in text.splitlines() if line.strip() and not line.strip().startswith("#"))


def py_sloc(path: Path) -> int:
    """Lines carrying code. Comments, blank lines and docstrings do not count."""
    source = path.read_text(errors="ignore")
    code: set[int] = set()
    docs: set[int] = set()
    structural = (tokenize.NEWLINE, tokenize.INDENT, tokenize.DEDENT, tokenize.ENCODING)
    previous = None
    for tok in tokenize.generate_tokens(io.StringIO(source).readline):
        if tok.type in (tokenize.COMMENT, tokenize.NL, tokenize.ENDMARKER):
            continue
        if tok.type in structural:
            previous = tok
            continue
        span = range(tok.start[0], tok.end[0] + 1)
        is_doc = tok.type == tokenize.STRING and (previous is None or previous.type in structural)
        (docs if is_doc else code).update(span)
        previous = tok
    return len(code - docs)


def rs_sloc(text: str) -> tuple[int, int]:
    """Lines carrying Rust code, split into (code, test code). Line comments, doc comments, block
    comments and blank lines do not count. A `#[cfg(test)]` module counts as test code up to the
    brace that closes it."""
    code = tests = 0
    in_block = False
    depth = 0
    pending = in_test = False
    for raw in text.splitlines():
        line = raw.strip()
        if in_block:
            if "*/" in line:
                in_block = False
                line = line.split("*/", 1)[1].strip()
            else:
                continue
        if line.startswith("/*"):
            if "*/" not in line:
                in_block = True
            continue
        if not line or line.startswith("//"):
            continue
        if line.startswith("#[cfg(test)]"):
            pending = True
            tests += 1
            continue
        if pending and not in_test:
            in_test, depth, pending = True, 0, False
        if in_test:
            tests += 1
            depth += line.count("{") - line.count("}")
            if depth <= 0 and "}" in line:
                in_test = False
            continue
        code += 1
    return code, tests


def measure(root: Path) -> dict[str, int]:
    out: dict[str, int] = defaultdict(int)
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP]
        for name in filenames:
            path = Path(dirpath) / name
            parts = path.relative_to(W).parts
            if name.endswith(".rs"):
                code, tests = rs_sloc(path.read_text(errors="ignore"))
                if "tests" in parts:
                    out["rs_test"] += code + tests
                else:
                    out["rs_component" if "implementation" in parts else "rs_impl"] += code
                    out["rs_test"] += tests
            elif name.endswith(".py"):
                kind = "py_test" if name.endswith("_cases.py") or name == "check_parity.py" or "tests" in parts else "py_impl"
                out[kind] += py_sloc(path)
            elif name.endswith(".md"):
                text = path.read_text(errors="ignore")
                if "registry" in parts:
                    blocks = [b for b in MACHINE_BLOCK.findall(text) if b.lstrip().startswith("envelope:")]
                    if blocks:
                        out["artifacts"] += 1
                        out["yaml_artifact"] += sum(yaml_sloc(b) for b in blocks)
                elif "dossier" in parts:
                    out["dossier"] += nonblank(text)
                elif "doc" in parts:
                    out["design_md"] += nonblank(text)
            elif name.endswith((".yaml", ".yml")):
                text = path.read_text(errors="ignore")
                if "registry" in parts:
                    out["artifacts"] += 1
                    out["yaml_artifact"] += yaml_sloc(text)
                elif "dossier" in parts:
                    out["dossier"] += yaml_sloc(text)
                elif "construction_proposals" in parts:
                    out["proposals"] += yaml_sloc(text)
            elif name.endswith(".json") and "verification" in parts:
                out["cases_json"] += nonblank(path.read_text(errors="ignore"))
    return out


TYPES = {".rs": "Rust", ".py": "Python", ".md": "Markdown", ".yaml": "YAML", ".yml": "YAML", ".json": "JSON",
         ".toml": "TOML", ".txt": "text"}


def by_type(roots: list[Path]) -> dict[str, list[int]]:
    """Every source file by type: [files, non-blank lines, lines that carry code or data]."""
    out: dict[str, list[int]] = defaultdict(lambda: [0, 0, 0])
    for root in roots:
        for dirpath, dirnames, filenames in os.walk(root):
            dirnames[:] = [d for d in dirnames if d not in SKIP]
            for name in filenames:
                path = Path(dirpath) / name
                kind = TYPES.get(path.suffix)
                if kind is None:
                    continue
                text = path.read_text(errors="ignore")
                carried = (sum(rs_sloc(text)) if kind == "Rust" else py_sloc(path) if kind == "Python"
                           else yaml_sloc(text) if kind in ("YAML", "TOML") else nonblank(text))
                row = out[kind]
                row[0] += 1
                row[1] += nonblank(text)
                row[2] += carried
    return out


def systems(repo: str) -> list[tuple[str, Path]]:
    base = W / repo
    return [(f"{base.name.removeprefix('pgc-ri2-')}/{d}", base / d) for d in sorted(os.listdir(base))
            if (base / d / "dossier").is_dir()]


def main() -> int:
    platforms = [("platforms/shared", W / "pgc-ri2-platforms/registry")] + systems("pgc-ri2-platforms/platforms")
    domains = systems("pgc-ri2-conformance")
    rows = [(r.removeprefix("pgc-ri2-"), measure(W / r)) for r in ["pgc-ri2-transformation", *MACHINES]]
    rows += [(name, measure(path)) for name, path in platforms + domains]
    rows.append((".github", measure(W / ".github")))

    width = 14
    print(f"{'repo':<26}" + "".join(f"{c:>{width}}" for c in COLUMNS))
    total: dict[str, int] = defaultdict(int)
    for repo, counts in rows:
        print(f"{repo:<26}" + "".join(f"{counts[c]:>{width},}" for c in COLUMNS))
        for c in COLUMNS:
            total[c] += counts[c]
    print(f"{'TOTAL':<26}" + "".join(f"{total[c]:>{width},}" for c in COLUMNS))

    by_repo = dict(rows)
    layers = {
        "platform": [by_repo[n] for n, _ in platforms],
        "machines": [by_repo[m.removeprefix("pgc-ri2-")] for m in MACHINES],
        "transformation": [by_repo["transformation"]],
        "domains": [by_repo[n] for n, _ in domains],
    }
    print(f"\n{'layer':<22}{'behavior':>12}{'implementation':>16}   ratio")
    for name, parts in layers.items():
        yaml = sum(p["yaml_artifact"] for p in parts)
        code = sum(p["rs_impl"] + p["rs_component"] + p["py_impl"] for p in parts)
        ratio = f"{yaml / code:.1f} : 1" if yaml >= code and code else f"1 : {code / yaml:.1f}" if yaml else "—"
        print(f"{name:<22}{yaml:>12,}{code:>16,}   {ratio}")
    yaml = total["yaml_artifact"]
    code = total["rs_impl"] + total["rs_component"] + total["py_impl"]
    print(f"{'all of RI-2':<22}{yaml:>12,}{code:>16,}   1 : {code / yaml:.1f}")

    roots = [W / ".github"] + sorted(p for p in W.iterdir() if p.name.startswith("pgc-ri2-") and p.is_dir())
    types = by_type(roots)
    print(f"\n{'every source, by type':<22}{'files':>8}{'lines':>10}{'code or data':>14}")
    for kind, (files, lines, carried) in sorted(types.items(), key=lambda kv: -kv[1][1]):
        print(f"{kind:<22}{files:>8,}{lines:>10,}{carried:>14,}")
    print(f"{'all sources':<22}{sum(t[0] for t in types.values()):>8,}{sum(t[1] for t in types.values()):>10,}{sum(t[2] for t in types.values()):>14,}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

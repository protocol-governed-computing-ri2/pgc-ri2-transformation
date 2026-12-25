"""Apply one planted-defect step from a case file.

A case file belongs to the content it tests: a platform's cases sit with the platform, a domain's
with the domain (Architecture §21). The tools that run the cases hold none. Each step is a mapping:

| `do` | Fields | Does |
|---|---|---|
| `replace` | `file`, `old`, `new`, and `all` when every `old` changes | Replaces the first `old` in the file, or every one. Refuses when `old` is absent |
| `delete` | `file` | Removes the file |
| `copy` | `file`, `to`, `old`, `new` | Writes a copy at `to`, with every `old` replaced by `new` |
| `write` | `file`, `text` | Writes a new file that holds exactly `text`. Refuses when the file exists |

The caller says where a step's names point, with `path_of` for `file` and `target_of` for `to` and
for a new file. `target_of` takes the new file's name and the file it copies, or None.
It uses only the Python standard library.
"""

from __future__ import annotations

import hashlib
import json
import re
import shutil
from pathlib import Path
from typing import Callable


def apply(step: dict, path_of: Callable[[str], Path], target_of: Callable[[str, Path], Path] | None = None) -> None:
    do = step["do"]
    if do == "replace":
        f = path_of(step["file"])
        text = f.read_text()
        if step["old"] not in text:
            raise SystemExit(f"anchor not found in {f.name}: {step['old']!r}")
        f.write_text(text.replace(step["old"], step["new"], -1 if step.get("all") else 1))
    elif do == "delete":
        path_of(step["file"]).unlink()
    elif do == "copy":
        source = path_of(step["file"])
        target = target_of(step["to"], source) if target_of else path_of(step["to"])
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(source.read_text().replace(step["old"], step["new"]))
    elif do == "write":
        target = target_of(step["file"], None) if target_of else path_of(step["file"])
        if target.exists():
            raise SystemExit(f"{target.name} exists, and a write plants only a new file")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(step["text"])
    else:
        raise SystemExit(f"unknown step {do!r}")


def roots(registry) -> list[Path]:
    """The registry roots a `<registry>` argument names: one folder, or several joined by `:`, such
    as a platform's own registry and the shared platform registry."""
    return [Path(r) for r in str(registry).split(":")]


def copy_registry(registry, scratch: Path) -> None:
    """Copy every root into one scratch registry. A scratch registry has one root."""
    for r in roots(registry):
        shutil.copytree(r, scratch, dirs_exist_ok=True)


def genesis_only(scratch: Path, genesis: Path, source) -> None:
    """Keep only the files the genesis proposal lists, in a scratch copy of the `source` registry,
    so the cases start from genesis even after later changes add new versions."""
    listed = {(genesis.parent / f).resolve() for f in re.findall(r"file: (\S+),", genesis.read_text())}
    keep = {str(f.relative_to(r)) for r in (x.resolve() for x in roots(source)) for f in listed if f.is_relative_to(r)}
    for f in [*scratch.glob("*/*/*.md"), *scratch.glob("*/*/*.yaml")]:
        if str(f.relative_to(scratch)) not in keep:
            f.unlink()


def proposal_and_profile(proposal: Path) -> tuple[str, str]:
    """A proposal's name and the profile it claims."""
    text = proposal.read_text()
    return re.search(r"^proposal: (\S+)$", text, re.M).group(1), re.search(r"^  claimed_profile: (\S+)$", text, re.M).group(1)


def refused_under(rule: str, said: str) -> bool:
    """Whether construction's report holds a refusal under `rule`, the condition a case names. Each
    refusal prints the rows behind it, then the condition: `<constitution>#<requirement> (...) · <condition>`."""
    return re.search(rf"^.*#.* · {re.escape(rule)}(?: |$)", said, re.M) is not None


def report(cases: list[dict], results: list[bool]) -> int:
    """Bind observed outcomes to the exact ordered fixture, including controls and law IDs."""
    digest = fixture_id(cases)
    failed = results.count(False)
    print("defect results " + json.dumps({"fixture": digest, "passed": results}))
    print(f"{len(cases)} cases, {failed} failed")
    return 1 if failed else 0


def fixture_id(cases: list[dict]) -> str:
    return hashlib.sha256(json.dumps(cases, sort_keys=True).encode()).hexdigest()

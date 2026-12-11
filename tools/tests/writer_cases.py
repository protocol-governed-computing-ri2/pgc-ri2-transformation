"""The shared writer's round-trip gate (plan 2a, section 6a).

    python3 -I writer_cases.py <artifact.yaml>... [--kinds <kind contract .md>...]

For each generated artifact named, the gate parses the file, writes it again with `lib/writer.py`,
and parses the result. The two parses must be equal. Construction digests the parsed, canonical
form, so an equal parse means an equal identity: the writer may change a file's bytes, and never
its identity. The gate keeps each level's order as the file gives it, and reports how many files
the writer gives back byte for byte. It prints `<n> files, 0 differ` when every parse is equal, and
exits 1 otherwise.

Given `--kinds`, the writer also fits each artifact to its kind contract's declaration, as a
generator's call does. Every artifact here passed construction, so the writer must refuse none.
Uses only the Python standard library.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "lib"))
import ledger  # noqa: E402
import writer  # noqa: E402


def split(text: str) -> tuple[str, str]:
    lines = text.splitlines()
    if not lines or not lines[0].startswith("# "):
        raise ValueError("the file has no header line")
    return lines[0], "\n".join(lines[1:])


def kinds_from(files: list[str]) -> dict:
    """Each kind's declaration definition, by kind, from its kind contract's machine block."""
    out = {}
    for f in files:
        block = re.findall(r"^```yaml\n(.*?)^```", Path(f).read_text(), re.S | re.M)
        if len(block) != 1:
            raise ValueError(f"{f} holds {len(block)} machine blocks, and a kind contract holds one")
        dec = ledger.read_yaml(block[0])["declaration"]
        out[dec["contract_for"]] = dec
    return out


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print(__doc__)
        return 2
    args, kinds = argv[1:], {}
    if "--kinds" in args:
        at = args.index("--kinds")
        args, kinds = args[:at], kinds_from(args[at + 1:])
    differ, same, refused = [], 0, []
    for name in args:
        path = Path(name)
        text = path.read_text()
        header, body = split(text)
        before = ledger.read_yaml(body)
        if sorted(before) != ["declaration", "envelope"]:
            refused.append(f"{path}: holds {sorted(before)}, not an envelope and a declaration")
            continue
        try:
            kind_def = kinds.get(before["envelope"]["kind"]) if kinds else None
            if kinds and kind_def is None:
                raise writer.Refused(f"no kind contract given for {before['envelope']['kind']}")
            again = writer.render(header, before["envelope"], before["declaration"], kind_def=kind_def,
                                  keep_order=True)
        except writer.Refused as e:
            refused.append(f"{path}: {e}")
            continue
        after = ledger.read_yaml(split(again)[1])
        if after != before:
            differ.append(str(path))
        elif again == text:
            same += 1
    for r in refused:
        print(f"refused  {r}")
    for d in differ:
        print(f"differs  {d}")
    n = len(args)
    print(f"{n} files, {len(differ) + len(refused)} differ; {same} byte for byte")
    return 1 if differ or refused else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

"""Plant one defect at a time in a domain's object types, link types and intents, and check that
check_models refuses it.

    python3 -I tools/tests/model_cases.py <cases.json> <kind contract>... -- <artifact>...

Each case names one artifact by file name, one text to replace in it and the replacement, and a text
the refusal must show. A case may name in `refused` the artifact whose refusal shows it, when the
defect breaks a law on another artifact. The tool copies the artifacts to a scratch folder, plants
the defect, runs `tools/checker/check_models.py`, and passes the case only when a refusal line for
that artifact shows the expected text. Uses only the Python standard library.
"""

from __future__ import annotations

import io
import json
import shutil
import sys
import tempfile
from contextlib import redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "checker"))
import check_models  # noqa: E402


def run(contracts: list[Path], artifacts: list[Path]) -> str:
    out = io.StringIO()
    with redirect_stdout(out):
        check_models.main(contracts, artifacts)
    return out.getvalue()


def main(cases_path: Path, contracts: list[Path], artifacts: list[Path]) -> int:
    cases = json.loads(cases_path.read_text())["cases"]
    failed = 0
    with tempfile.TemporaryDirectory() as tmp:
        for c in cases:
            copies = []
            for a in artifacts:
                dst = Path(tmp) / a.name
                shutil.copyfile(a, dst)
                copies.append(dst)
            target = Path(tmp) / c["file"]
            old, new = c["replace"]
            text = target.read_text()
            if text.count(old) != 1:
                print(f"FAIL  {c['name']}: the text to replace appears {text.count(old)} times in {c['file']}")
                failed += 1
                continue
            target.write_text(text.replace(old, new))
            shown = c.get("refused", c["file"])
            refusals = [l for l in run(contracts, copies).splitlines() if l.startswith(f"refused  {shown}")]
            if any(c["expect"] in l for l in refusals):
                print(f"pass  {c['name']}")
            else:
                print(f"FAIL  {c['name']}: no refusal shows {c['expect']!r}")
                failed += 1
    print(f"{len(cases)} cases, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    args = sys.argv[1:]
    if len(args) < 3 or "--" not in args:
        print(__doc__)
        sys.exit(2)
    i = args.index("--")
    sys.exit(main(Path(args[0]), [Path(a) for a in args[1:i]], [Path(a) for a in args[i + 1:]]))

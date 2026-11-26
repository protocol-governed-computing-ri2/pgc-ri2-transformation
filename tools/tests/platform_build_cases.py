"""Build variants of a platform from planted answers, and check what each genesis holds.

    python3 -I tools/tests/platform_build_cases.py <platform folder> <workspace> <cases.json>

The case file belongs to the platform. Each case lists answers to replace in a copy of the ledger,
as `{question, old, new}`. The tool records each changed answer as confirmed in the copy's decision
log, with its digest, then builds the copy into a scratch folder with `tools/build/build.py`. The
copy keeps the platform's place beside the shared registry. A case names what the build must leave
out of the genesis (`left_out`) and expects a sealed genesis. It prints one line per case and
`<n> cases, <failed> failed`. Uses only the Python standard library.
"""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

TOOLS = Path(__file__).resolve().parent.parent


def main(argv: list[str]) -> int:
    if len(argv) != 4:
        print(__doc__)
        return 2
    folder, workspace, cases = Path(argv[1]).resolve(), Path(argv[2]).resolve(), json.loads(Path(argv[3]).read_text())
    name = folder.name.upper()
    failed = 0
    for case in cases:
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            shutil.copytree(folder.parent.parent / "registry", t / "registry")
            copy = t / "platforms" / folder.name
            shutil.copytree(folder, copy, ignore=shutil.ignore_patterns("target", ".*"))
            led = copy / "dossier" / f"CR_0_FULL_PLATFORM_LEDGER_{name}.md"
            dec = copy / "dossier" / f"PLATFORM_DECISIONS_{name}.md"
            text = led.read_text()
            for a in case["answers"]:
                assert text.count(a["old"]) == 1, f"{case['name']}: the ledger holds {a['old']!r} {text.count(a['old'])} times"
                text = text.replace(a["old"], a["new"])
            led.write_text(text)
            log = dec.read_text().rstrip()
            log = log[:-3] if log.endswith("```") else log
            for a in case["answers"]:
                d = subprocess.run([sys.executable, "-I", str(TOOLS / "ledger" / "ledger.py"), "digest", str(led), a["question"]],
                                   capture_output=True, text=True).stdout.strip()
                log += (f"- question: {a['question']}\n  cr: 0\n  answer_digest: {d}\n  origin: designer_confirmed_translation\n"
                        f"  confirmed_by: the platform designer\n  confirmation: explicit\n  worker: a planted case\n")
            dec.write_text(log + "```\n")
            (t / "into").mkdir()
            out = subprocess.run([sys.executable, "-I", str(TOOLS / "build" / "build.py"), "platform", str(copy), "--workspace", str(workspace),
                                  "--into", str(t / "into")], capture_output=True, text=True).stdout
            sealed = re.search(r"^genesis [0-9a-f]{64}$", out, re.M)
            left = re.search(r"^3\. left out, as no answer implies them: (.*)$", out, re.M)
            left = sorted(left.group(1).split(", ")) if left else []
            ok = bool(sealed) and left == sorted(case["left_out"])
            failed += not ok
            print(f"{'ok  ' if ok else 'FAIL'} {case['name']}" + ("" if ok else f"\n     left out {left}\n" + "\n".join(out.strip().splitlines()[-6:])))
    print(f"\n{len(cases)} cases, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

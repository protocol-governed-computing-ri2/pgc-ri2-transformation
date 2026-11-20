"""Plant one defect at a time in a copy of the registry, and check that `tools/derivation.py`
refuses each one for the right reason. The clean copy must pass.

    python3 -I tools/derivation_cases.py <template> <ledger> <decisions> <profile>

Uses only the Python standard library.
"""

from __future__ import annotations

import io
import shutil
import sys
import tempfile
from contextlib import redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import derivation  # noqa: E402

BINDING = "platform-behavior/INTERACTION_BINDING/PBBD_LOCAL_UNSIGNED_V0.md"
DBAC = "domain-behavior/ACTOR/DBAC_COLLATZ_USER_V0.md"


def edit(reg: Path) -> None:
    f = reg / DBAC
    f.write_text(f.read_text().replace("  identified_by: declared_name", "  identified_by: verified_credential"))


def stray(reg: Path) -> None:
    text = (reg / DBAC).read_text().replace("DBAC_COLLATZ_USER_V0", "DBAC_COLLATZ_ADMIN_V0")
    (reg / "domain-behavior/ACTOR/DBAC_COLLATZ_ADMIN_V0.md").write_text(text)


def missing(reg: Path) -> None:
    (reg / DBAC).unlink()


def cases_edited(reg: Path) -> None:
    f = next((reg.parent / "dossier").glob("CASES_*.json"))
    f.write_text(f.read_text().replace('"start": "27"', '"start": "28"'))


# (name, plant, the text the refusal must hold, or None for the clean copy)
CASES = [
    ("the clean registry", None, None),
    ("an element edited by hand", edit, "DBAC_COLLATZ_USER_V0.md differs from its regeneration"),
    ("an element nobody generated", stray, "DBAC_COLLATZ_ADMIN_V0.md has no generator behind it"),
    ("an element the registry lacks", missing, "DBAC_COLLATZ_USER_V0.md is missing"),
    ("run cases edited by hand", cases_edited, "CASES_COLLATZ_CONJECTURE_V0.json differs from its regeneration"),
]


def main(argv: list[str]) -> int:
    if len(argv) != 5:
        print(__doc__)
        return 1
    template, led, dec, profile = argv[1:]
    failed = 0
    for name, plant, expect in CASES:
        with tempfile.TemporaryDirectory() as tmp:
            reg = Path(tmp) / "registry"
            shutil.copytree(Path(__file__).parent.parent / "registry", reg)
            dossier = Path(tmp) / "dossier"
            shutil.copytree(Path(led).parent, dossier)
            if plant:
                plant(reg)
            out = io.StringIO()
            with redirect_stdout(out):
                code = derivation.main(["derivation", template, str(dossier / Path(led).name), str(dossier / Path(dec).name), str(reg), profile,
                                        str(reg / BINDING), str(Path(tmp) / "record.json")])
            said = out.getvalue()
            ok = code == 0 if expect is None else (code == 1 and expect in said)
            failed += not ok
            print(f"{'ok  ' if ok else 'FAIL'} {name}")
            if not ok:
                print("     " + said.replace("\n", "\n     "))
    print(f"\n{len(CASES)} cases, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

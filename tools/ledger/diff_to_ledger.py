"""Apply one change request to the full ledger before it, and write the full ledger after it
(`design/4a_design_dossier_process.md` §6).

    python3 -I tools/ledger/diff_to_ledger.py <full ledger> <change request> <next full ledger>

The change request, `CR_<n>_DIFF_<NAME>.md`, holds whole questions, each with its heading, fact and
field lines as the ledger asks them, and the complete new answer. Every other answer stays as it is.
The tool refuses a change request whose identity, number or predecessor digest disagrees with the
ledger before it.
"""
import sys
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent.parent / role) for role in ("lib", "lanes")]
import ledger  # noqa: E402


def main(argv: list[str]) -> int:
    if len(argv) != 4:
        print(__doc__)
        return 1
    return ledger.apply(Path(argv[1]), Path(argv[2]), Path(argv[3]))


if __name__ == "__main__":
    sys.exit(main(sys.argv))

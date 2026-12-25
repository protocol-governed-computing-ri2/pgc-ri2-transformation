"""Check a platform or domain ledger against its template and its decision log
(`design/4a_design_dossier_process.md`). The checks themselves live in `lib/ledger.py`.

    python3 -I tools/ledger/check_ledger.py check <template> <ledger> <decisions> [--laws <kind definition>...]
    python3 -I tools/ledger/check_ledger.py complete <template> <ledger> <decisions>
    python3 -I tools/ledger/check_ledger.py next <template> <ledger> <decisions>
    python3 -I tools/ledger/check_ledger.py digest <ledger> <question> [<item>]
    python3 -I tools/ledger/check_ledger.py view <ledger>
    python3 -I tools/ledger/check_ledger.py rebase <change request> <full ledger before it> <predecessor release | manifest identity>

`check` reports every finding, then the ledger's state, and exits 0 when it finds nothing. `complete`
checks the same, and also reports each answer nobody has decided, as every generator does. `next`
says what the ledger needs next. `digest` prints an answer's digest, or one item's, for a log entry.
`view` prints the model view the answers give. `rebase` points a change request at its predecessor
release, or a federation's change at the manifest version before it, and changes nothing else.
"""
import sys
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent.parent / role) for role in ("lib", "lanes")]
import ledger  # noqa: E402


def main(argv: list[str]) -> int:
    if len(argv) == 5 and argv[1] == "rebase":
        return ledger.rebase(Path(argv[2]), Path(argv[3]), Path(argv[4]))
    if len(argv) >= 2 and argv[1] == "check" and len(argv) == 5:
        return ledger.check(Path(argv[2]), Path(argv[3]), Path(argv[4]))
    if len(argv) == 5 and argv[1] == "complete":
        return ledger.check(Path(argv[2]), Path(argv[3]), Path(argv[4]), complete=True)
    if len(argv) >= 7 and argv[1] == "check" and argv[5] == "--laws":
        return ledger.check(Path(argv[2]), Path(argv[3]), Path(argv[4]), [Path(a) for a in argv[6:]])
    if len(argv) == 3 and argv[1] == "view":
        import model_view
        led = Path(argv[2])
        qs = ledger.questions(led)
        answers = {qid: ledger.read_yaml(q["raw"]) if q["raw"] is not None else None for qid, q in qs.items()}
        print(model_view.canonical(model_view.from_ledger(answers, ledger.header(led)["identity"].split("::")[0])), end="")
        return 0
    if len(argv) >= 2 and argv[1] == "next" and len(argv) == 5:
        return ledger.next_step(Path(argv[2]), Path(argv[3]), Path(argv[4]))
    if len(argv) >= 2 and argv[1] == "digest" and len(argv) in (4, 5):
        q = ledger.questions(Path(argv[2])).get(argv[3])
        if not q or q["raw"] is None:
            print(f"refused: no question {argv[3]} with an answer")
            return 1
        a = ledger.read_yaml(q["raw"])
        if len(argv) == 5:
            a = a[int(argv[4]) - 1]
        print(ledger.digest(a))
        return 0
    print(__doc__)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))

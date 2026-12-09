"""Change one answer of a test copy of a ledger, and confirm it in the copy's decision log.

    python3 -I tools/tests/answer.py set <ledger> <decisions> <question> <answer.yaml>
    python3 -I tools/tests/answer.py diff <full ledger> <decisions> <question> <answer.yaml> <name> <baseline>

`set` replaces the question's answer in the ledger itself. `diff` leaves the full ledger as it is,
and writes the next change request beside it, `CR_<n+1>_DIFF_<NAME>.md`, holding that one question,
on the snapshot `<baseline>`. Both add one log entry for each item of the new answer, and one for a
list answer whole, that the log does not hold yet. The entries name the change request, and say
that a test made them.

The tests use it on copies in a scratch folder, never on a domain's own dossier. Uses only the
Python standard library.
"""

from __future__ import annotations

import hashlib
import re
import sys
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent.parent / role) for role in ("lib", "lanes")]
import ledger  # noqa: E402
import manifest  # noqa: E402


def confirm(log: Path, qid: str, answer, cr: int) -> None:
    text = log.read_text()
    have = set(re.findall(r"- question: (\S+)\n  cr: \d+\n  answer_digest: (\w+)", text))
    # each item of a list answer, and the answer whole
    items = answer if isinstance(answer, list) else []
    rows = []
    for item in items + [answer]:
        d = ledger.digest(item)
        if (qid, d) not in have:
            have.add((qid, d))
            rows.append(f"- question: {qid}\n  cr: {cr}\n  answer_digest: {d}\n  designer_said: a test changes this answer\n"
                        "  origin: designer_supplied\n  confirmed_by: the test\n  confirmation: explicit\n  worker: tools/tests/answer.py")
    body, tail = text.rsplit("```", 1)
    log.write_text(body.rstrip("\n") + "\n" + "\n".join(rows) + ("\n" if rows else "") + "```" + tail)


def main(argv: list[str]) -> int:
    if len(argv) == 6 and argv[1] == "set":
        led, log, qid, raw = Path(argv[2]), Path(argv[3]), argv[4], Path(argv[5]).read_text().rstrip("\n")
        text = led.read_text()
        pat = re.compile(rf"(^#{{3,4}} {re.escape(qid)} · .*?\n```yaml\n).*?(^```)", re.M | re.S)
        text, n = pat.subn(lambda m: m.group(1) + raw + "\n" + m.group(2), text, count=1)
        if n != 1:
            print(f"refused: {led.name} asks no {qid}")
            return 1
        led.write_text(text)
        confirm(log, qid, ledger.read_yaml(raw), ledger.header(led)["cr"])
        print(f"set {qid} in {led.name}")
        return 0
    if len(argv) == 8 and argv[1] == "diff":
        led, log, qid, raw, name, baseline = Path(argv[2]), Path(argv[3]), argv[4], Path(argv[5]).read_text().rstrip("\n"), argv[6], argv[7]
        h, q = ledger.header(led), ledger.questions(led).get(qid)
        if q is None:
            print(f"refused: {led.name} asks no {qid}")
            return 1
        n = h["cr"] + 1
        out = led.parent / f"CR_{n}_DIFF_{name}.md"
        out.write_text(f"# CR_{n}_DIFF_{name}\n\nidentity: `{h['identity']}` · template `{h['template']}` · cr {n}\n"
                       f"predecessor: `{hashlib.sha256(led.read_bytes()).hexdigest()}` · baseline `{baseline}`\n\n"
                       f"{q['heading']}\n{q['fact']}\n{q['spec']}\n```yaml\n{raw}\n```\n")
        confirm(log, qid, ledger.read_yaml(raw), n)
        # the dossier's manifest lists the new change request: its diff, and the full ledger the build
        # applies it to (D62)
        m = manifest.read(led.parent)
        manifest.record(led.parent, m["system"], m["decisions"],
                        {"cr": n, "diff": out.name, "ledger": f"CR_{n}_FULL_DOMAIN_LEDGER_{str(m['system']).upper()}.md"})
        print(f"wrote {out}")
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))

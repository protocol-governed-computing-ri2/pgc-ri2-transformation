"""Apply change requests to a full ledger (`doc/DOSSIER_PROCESS_V0.md` §6).

    python3 -I tools/ledger/change_request.py apply <template> <predecessor full ledger> <out> <diff>...

A diff, `CR_<n>_DIFF_<NAME>.md`, starts with two lines:

    identity: `<ledger identity>` · template `<template identity>` · cr <n>
    predecessor: `<sha256 of the full ledger it changes>` · baseline `<snapshot identity>`

Then it lists each question it changes, exactly as the template asks it: heading, fact line, field
or option line, and the question's whole new answer in one fenced `yaml` block. `~` removes an
answer. A question the diff leaves out keeps its answer.

`apply` applies the diffs in order and writes the full ledger at <out>. It refuses:

- a predecessor whose bytes differ from the digest the first diff names, or a later diff whose
  predecessor is not the ledger the earlier diffs give;
- a diff for another ledger, a gap in the numbers, or a template other than the one given;
- a question the diff lists whose heading, fact line or field line differs from the template's;
- a template that drops a question the ledger answers. It names the answer.

The full ledger declares the template and the last change request, and names each diff it merges
by digest. Written into the dossier as `CR_<n>_FULL_…`, it is the merge. A new template version
arrives the same way: a diff that names the new template, and answers its new questions or leaves
them `~`.

Before it writes, it reports the diff's reach: each answer it adds, changes or removes, and every
question whose `requires` names one of them. Uses only the Python standard library.
"""

from __future__ import annotations

import hashlib
import re
import sys
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent)]
import ledger  # noqa: E402

DIFF_HEAD = re.compile(r"^identity: `([^`]+)` · template `([^`]+)` · cr (\d+)\npredecessor: `([0-9a-f]{64})` · baseline `([^`]+)`$", re.M)
BLOCK = re.compile(r"^(#{3,4} ([A-Z]\d*-\d+) · [^\n]*)\n([^\n]*)\n([^\n]*)\n```yaml\n(.*?)^```", re.S | re.M)


def refuse(why: str) -> int:
    print(f"refused: {why}")
    return 1


def sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def answers_of(text: str) -> dict:
    return {m.group(2): m.group(5) for m in BLOCK.finditer(text)}


def ledger_body(template_part: str, answers: dict) -> str:
    """The ledger's body: the template's part headings that lead to a question, and each question
    with its answer. A ledger holds no prose, so the template's paragraphs stay out."""
    pieces, at = [], 0
    for b in BLOCK.finditer(template_part):
        pieces += re.findall(r"^#{2,4} (?![A-Z]\d*-\d+ · ).*$", template_part[at:b.start()], re.M)
        pieces.append(f"{b.group(1)}\n{b.group(3)}\n{b.group(4)}\n```yaml\n{answers.get(b.group(2), '~' + chr(10))}```")
        at = b.end()
    return "\n\n".join(pieces) + "\n"


def apply(template: Path, predecessor: Path, out: Path, diffs: list[Path]) -> int:
    t_text = template.read_text()
    tid = ledger.template_identity(template)
    tq = ledger.questions(template)
    current = predecessor.read_text()
    head = ledger.header(predecessor)
    if not head:
        return refuse(f"{predecessor.name} declares no `identity: … · template … · cr <n>` line")
    merged = []
    for d in diffs:
        text = d.read_text()
        m = DIFF_HEAD.search(text)
        if not m:
            return refuse(f"{d.name} lacks its identity and predecessor lines")
        ident, dtid, n, pred, _baseline = m.group(1), m.group(2), int(m.group(3)), m.group(4), m.group(5)
        if ident != head["identity"]:
            return refuse(f"{d.name} changes {ident}, and the predecessor is {head['identity']}")
        if n != head["cr"] + 1:
            return refuse(f"{d.name} is change request {n}, and the predecessor stands at {head['cr']}")
        if dtid != tid:
            return refuse(f"{d.name} answers {dtid}, and the template given is {tid}")
        if pred != sha(current):
            return refuse(f"{d.name} names predecessor {pred[:12]}…, and the ledger it would change is {sha(current)[:12]}…")
        old = answers_of(current)
        new = dict(old)
        changed = []
        for b in BLOCK.finditer(text):
            qid = b.group(2)
            if qid not in tq:
                return refuse(f"{d.name} lists {qid}, which the template does not ask")
            for part, got in (("heading", b.group(1)), ("fact", b.group(3)), ("spec", b.group(4))):
                if tq[qid][part] != got:
                    return refuse(f"{d.name}: the {part} line of {qid} differs from the template's")
            new[qid] = b.group(5)
            changed.append(qid)
        dropped = [q for q, a in old.items() if q not in tq and a.strip() != "~"]
        if dropped:
            return refuse(f"the template drops {', '.join(dropped)}, which the ledger answers")
        # the reach
        for qid in changed:
            was, now = old.get(qid, "~\n").strip(), new[qid].strip()
            verb = "adds" if was == "~" else "removes" if now == "~" else "changes" if was != now else "keeps"
            needs = [q for q, v in tq.items() if qid in v["facts"]["requires"]]
            print(f"reach  CR_{n} {verb} {qid}{'  (required by ' + ', '.join(needs) + ')' if needs else ''}")
        merged.append(f"`{d.name}` {sha(text)}")
        # the ledger after this diff
        first = re.search(r"^## .*$", current, re.M).group(0)
        if f"\n{first}\n" not in t_text:
            return refuse(f"the template has no part {first!r}, where the ledger starts")
        body = ledger_body(t_text[t_text.index(f"\n{first}\n") + 1:], new)
        stem = re.sub(r"^CR_\d+_FULL_", f"CR_{n}_FULL_", predecessor.name).removesuffix(".md")
        current = (f"# {stem}\n\nidentity: `{ident}` · template `{tid}` · cr {n}\n\n"
                   f"merges: {' · '.join(merged)}\n\n" + body)
        head = {"identity": ident, "template": tid, "cr": n}
    out.write_text(current)
    print(f"wrote {out}, at change request {head['cr']}")
    return 0


def main(argv: list[str]) -> int:
    if len(argv) >= 6 and argv[1] == "apply":
        return apply(Path(argv[2]), Path(argv[3]), Path(argv[4]), [Path(a) for a in argv[5:]])
    print(__doc__)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))

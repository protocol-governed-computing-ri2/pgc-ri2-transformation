"""Draft every constitution's decision table from today's invariants, for a person to review.

Run: python3 -I tools/draft_tables.py <standard-spec-dir> <proposal.yaml> <sort.tsv> <review.md> <views-dir>

For each requirement of each constitution's part, the tool reads the invariants that cite it, and
drafts one row:

- **Mechanical.** One evaluated condition refuses a violation. The row takes that condition and its
  check point. Nothing to decide.
- **Chose a condition.** Several evaluated conditions refuse it. A row keeps one: the condition that
  would otherwise lose its only row, then one no other row keeps, then the one its own
  constitution's invariant names.
- **Claimed, never evaluated.** An invariant claims a refusal, and nothing evaluates its condition.
  The row becomes a property with `gap: pending`.
- **Property.** No invariant refuses it. The row proposes `pending`, or `not_platform` when the
  requirement binds the standard's own documents.

Each row then takes a sort letter, which answers who catches a violation, and when:

- **A.** Construction refuses it by reading the artifacts: today, under a named condition, or under
  a condition still to write.
- **B.** A later activity or a later slice catches it. The gap is `pending`.
- **C.** Construction's own code makes it hold, and a test of construction proves it. The gap is
  `by_construction`.
- **D.** It binds the standard's own documents. The gap is `not_platform`.

A refusal row takes A, a later activity B, and text that binds the standard D. The sort file
<sort.tsv> gives the letter, the proof and the reason for every other row. The tool refuses when
the sort misses such a row, names it twice, or names any other row.

Each row also proposes a title, taken from the invariant that covers it. The tool writes the review
sheet, which holds no text from the standard, and one reading view per constitution into
<views-dir>, which joins each row with the standard's text. Nobody commits the views. The tool reads
only the proposal's closure, and uses only the Python standard library.
"""
from __future__ import annotations

import importlib.util
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
LATER = ("execution", "inspection", "transformation", "acceptance", "sealing")
BINDS_THE_STANDARD = re.compile(r"\bthis (family|document|standard)\b|\bof this family\b", re.I)


def load(name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def title_of(path: Path) -> str:
    """The title in an artifact's first heading, with a lower-case first letter."""
    first = path.read_text().splitlines()[0]
    t = first.split(" — ", 1)[1].strip() if " — " in first else ""
    return t[:1].lower() + t[1:]


GAP = {"A": "pending", "B": "pending", "C": "by_construction", "D": "not_platform"}


def main(spec_dir: Path, proposal: Path, sort_file: Path, review: Path, views: Path) -> int:
    lanes, derive, census = load("check_lanes"), load("derive_assertions"), load("census")
    sort = {}
    for n, line in enumerate(sort_file.read_text().splitlines()[1:], 2):
        r, letter, proof, why = line.split("\t")
        if r in sort or letter not in "ABC" or len(letter) != 1:
            print(f"refused: {sort_file.name} line {n}: {r} named twice, or a letter other than A, B or C")
            return 1
        sort[r] = (letter, proof, why)
    used = set()
    prop = lanes.read_proposal(proposal)
    blocks, files = {}, {}
    for entry in prop["closure"]["policy"]:
        f = (proposal.parent / entry["file"]).resolve()
        b = lanes.read_block(lanes.blocks_in(f)[0])
        blocks[b["envelope"]["identity"]] = b
        files[b["envelope"]["identity"]] = f
    defined = {c["condition"] for b in blocks.values() if b["envelope"]["kind"] == "platform_constitution"
               for c in b["declaration"].get("conditions", [])}
    evaluated = defined | census.BUILT_IN
    invariants = {i: b for i, b in blocks.items() if b["envelope"]["kind"] == "platform_invariant"}
    cites: dict[str, list[str]] = {}
    for i, b in invariants.items():
        for r in b["declaration"]["requirement"]:
            cites.setdefault(r, []).append(i)
    # Which requirements each evaluated condition refuses, so a row never orphans a condition.
    serves: dict[str, set] = {}
    for r, ids in cites.items():
        for i in ids:
            c = invariants[i]["declaration"].get("refuses_when")
            if c in evaluated:
                serves.setdefault(c, set()).add(r)

    # Every row whose choice is already fixed: one evaluated condition, or one it alone keeps.
    good_of = {r: sorted({invariants[i]["declaration"]["refuses_when"] for i in ids
                          if "refuses_when" in invariants[i]["declaration"]} & evaluated) for r, ids in cites.items()}
    fixed = {}
    for r, good in good_of.items():
        forced = [c for c in good if serves.get(c) == {r}]
        if len(good) == 1 or len(forced) == 1:
            fixed[r] = good[0] if len(good) == 1 else forced[0]
    constitutions = sorted(i for i, b in blocks.items() if b["envelope"]["kind"] == "platform_constitution")
    tally: dict[str, int] = {}
    kept: set = set()
    sections, view_out = [], {}
    for cid in constitutions:
        cb = blocks[cid]["declaration"]
        part = cb["restates"]
        texts = derive.requirements_of(sorted(spec_dir.glob(f"{part}_*.md"))[0])
        decided = {row["requirement"]: row for row in cb.get("enforcement", [])}
        rows = []
        for r in texts:
            ids = sorted(cites.get(r, []), key=lambda i: (invariants[i]["declaration"]["constitution"] != cid, i))
            refusals = [i for i in ids if "refuses_when" in invariants[i]["declaration"]]
            good = sorted({invariants[i]["declaration"]["refuses_when"] for i in refusals} & evaluated)
            vacuous = sorted({invariants[i]["declaration"]["refuses_when"] for i in refusals} - evaluated)
            title = texts[r] if part == "1c" else (title_of(files[ids[0]]) if ids else "")
            if r in decided:
                row = decided[r]
                letter = "A" if row.get("refuses_when") else ("D" if row.get("gap") == "not_platform" else "B")
                rows.append((r, row.get("title", title), row["checked"], row.get("refuses_when", ""), row.get("gap", ""),
                             row["evidence"], letter, "", "decided in the pilot"))
                tally["decided in the pilot"] = tally.get("decided in the pilot", 0) + 1
                if row.get("refuses_when"):
                    kept.add(row["refuses_when"])
                continue
            if good:
                forced = [c for c in good if serves.get(c) == {r}]
                own = [c for c in good if any(invariants[i]["declaration"].get("refuses_when") == c
                                              and invariants[i]["declaration"]["constitution"] == cid for i in refusals)]
                # A condition no fixed row keeps comes first, so no condition loses its only row.
                unkept = [c for c in good if not any(fixed.get(o) == c for o in serves.get(c, set()) - {r})]
                choice = forced[0] if forced else (unkept[0] if unkept else (own[0] if own else good[0]))
                inv = next(i for i in refusals if invariants[i]["declaration"]["refuses_when"] == choice)
                if len(good) == 1:
                    flag = "mechanical"
                elif len(forced) > 1:
                    flag = f"conflict: {', '.join(forced)} each have no other row"
                else:
                    flag = f"chose `{choice}` of {', '.join('`' + c + '`' for c in good)}"
                rows.append((r, title, invariants[inv]["declaration"]["checked"], choice, "", "observational", "A", "", flag))
                kept.add(choice)
                key = "mechanical" if len(good) == 1 else "chose a condition"
            else:
                src = invariants[ids[0]]["declaration"] if ids else {}
                checked = src.get("checked", "construction.throughout")
                classes = [k for k in src.get("discharge", {}) if k != "observational"]
                evidence = classes[0] if classes else "structural"
                cond, proof = "", ""
                if vacuous:
                    key = "claimed, never evaluated"
                elif BINDS_THE_STANDARD.search(texts[r]):
                    key, letter, flag = "property", "D", "the text binds the standard"
                elif checked in LATER[:3]:
                    key, letter, flag = "property", "B", f"waits for {checked}"
                else:
                    key = "property"
                if vacuous or not (BINDS_THE_STANDARD.search(texts[r]) or checked in LATER[:3]):
                    if r not in sort:
                        print(f"refused: {sort_file.name} gives no letter for {r}")
                        return 1
                    used.add(r)
                    letter, proof, flag = sort[r]
                    if vacuous:
                        flag = f"{flag}. It claimed `{vacuous[0]}`, which nothing evaluates"
                    if letter == "A" and proof != "to write":
                        cond, evidence, proof = proof, "observational", ""
                        if cond not in evaluated:
                            print(f"refused: {sort_file.name} gives {r} the condition {cond}, which nothing evaluates")
                            return 1
                gap = "" if cond else GAP[letter]
                rows.append((r, title, checked, cond, gap, evidence, letter, proof, flag))
            tally[key] = tally.get(key, 0) + 1
        sections.append((cid, part, rows))
        view_out[cid] = (part, rows, texts)

    if set(sort) - used:
        print(f"refused: {sort_file.name} names rows that need no letter: {', '.join(sorted(set(sort) - used))}")
        return 1
    letters: dict[str, int] = {}
    for _, _, rows in sections:
        for row in rows:
            letters[row[6]] = letters.get(row[6], 0) + 1
    orphans = sorted(c for c in serves if c not in kept)
    lines = [
        "# Enforcement review",
        "",
        "This sheet drafts every constitution's decision table from today's invariants. Each row decides",
        "one requirement of the standard. Read a constitution's rows beside its reading view in `views/`,",
        "which shows each requirement's text. Then confirm or edit each row. The rollout reads this sheet",
        "back, writes the tables into the constitutions, and generates one invariant for each row.",
        "",
        "**What to review.** Each row answers one question: who catches a violation of this requirement,",
        "and when? The `Sort` column holds the proposed answer:",
        "",
        "| Sort | Who catches it | Gap | Count |",
        "|---|---|---|---|",
        f"| A | Construction refuses it by reading the artifacts, under `Refused when`, or under a condition still to write | none, or `pending` until written | {letters.get('A', 0)} |",
        f"| B | A later activity or a later slice | `pending` | {letters.get('B', 0)} |",
        f"| C | Construction's own code, proved by the test in `Proof` | `by_construction` | {letters.get('C', 0)} |",
        f"| D | Nobody: it binds the standard's own documents | `not_platform` | {letters.get('D', 0)} |",
        "",
        "Agree, or change the letter. Rows whose `Why` starts with \"Check\" hold a fact I was not sure of.",
        "A row with `test to write` in `Proof` claims C, and EN-1 holds only once that test exists.",
        "",
        "| Drafted as | Rows |",
        "|---|---|",
    ] + [f"| {k} | {v} |" for k, v in sorted(tally.items())] + [
        f"| **Total** | **{sum(tally.values())}** |",
        "",
    ]
    if orphans:
        lines += ["**Conditions no row keeps:** " + ", ".join(f"`{c}`" for c in orphans) + ".", ""]
    for cid, part, rows in sections:
        lines += [f"## {cid.split('::')[1]} · part `{part}`", "",
                  "| Requirement | Title | Sort | Checked | Refused when | Gap | Evidence | Proof | Why |",
                  "|---|---|---|---|---|---|---|---|---|"]
        for r, title, checked, cond, gap, ev, letter, proof, flag in rows:
            lines.append(f"| {r} | {title} | **{letter}** | `{checked}` | {('`' + cond + '`') if cond else ''} | {gap} | {ev} | {proof} | {flag} |")
        lines.append("")
    review.write_text("\n".join(lines))

    views.mkdir(parents=True, exist_ok=True)
    for cid, (part, rows, texts) in view_out.items():
        out = [f"# {cid} — reading view", "", f"Part `{part}`, with the drafted decision for each requirement.", "",
               "| Requirement | What the standard requires | Sort | Refused when | Proof | Why |", "|---|---|---|---|---|---|"]
        out += [f"| {r} | {texts[r]} | {letter} | {cond} | {proof} | {flag} |" for r, _, _, cond, _, _, letter, proof, flag in rows]
        (views / f"{cid.split('::')[1]}.md").write_text("\n".join(out) + "\n")

    print(f"drafted {sum(tally.values())} rows in {len(sections)} constitutions: "
          + ", ".join(f"{v} {k}" for k, v in sorted(tally.items())))
    print("sorted: " + ", ".join(f"{v} {k}" for k, v in sorted(letters.items())))
    print(f"conditions no row keeps: {', '.join(orphans) if orphans else 'none'}")
    print(f"wrote {review} and {len(view_out)} reading views into {views}")
    return 1 if orphans else 0


if __name__ == "__main__":
    if len(sys.argv) != 6:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(*(Path(a) for a in sys.argv[1:])))

"""Say what proves each rule of the model, and at which stage.

    python3 -I tools/lanes/check_model_rules.py <rules catalog> <laws catalog> <constitution folder> [--view <file>]

The catalog (`catalogs/MODEL_RULES.md`) lists the model's rules. Each names the requirements of the standard it
carries and the coherence laws that plant its defects. The tool looks each one up among the rows of the
platform's constitutions, and refuses unless every row and every law belongs to exactly one rule.

A rule then stands in one of three ways:

| State | When |
|---|---|
| holds | Each of its rows refuses under a condition, or names the test that shows it |
| partly | Some of its rows hold, and another waits |
| waits | Every row waits. The row's reason says for what |

A row whose requirement binds the standard alone counts for nothing here. The tool prints each rule that does
not hold, with the rows that wait, and then the count. With `--view` it writes one table with every check
of every rule and the stage that runs it. Nobody commits the view. `refusal_coverage.py` shows that each
condition refuses a planted defect, `check_proofs.py` that each test exists, and `measures.py` that each law
refuses its own. The tool exits 1 when a row or a law has no rule, or more than one. It uses only the Python
standard library.
"""
from __future__ import annotations

import sys
from collections import Counter
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent)]
import check_lanes  # noqa: E402


def block(path: Path) -> dict:
    return check_lanes.read_block(check_lanes.blocks_in(path)[0])


def shown(row: dict) -> tuple[str, str]:
    """How a row holds, as (`refuses`, `holds`, `waits` or `aside`, the words for the view)."""
    if row.get("refuses_when"):
        return "refuses", f"`{row['requirement']}` refuses under `{row['refuses_when']}` ({row['checked']})"
    if row.get("gap") == "by_construction":
        return "holds", f"`{row['requirement']}` holds, by {row['proof']} ({row['checked']})"
    if row.get("gap") == "not_platform":
        return "aside", f"`{row['requirement']}` binds the standard alone"
    return "waits", f"`{row['requirement']}` waits: {row['reason']}"


def main(argv: list[str]) -> int:
    view = None
    if len(argv) == 6 and argv[4] == "--view":
        view, argv = Path(argv[5]), argv[:4]
    if len(argv) != 4:
        print(__doc__)
        return 2
    catalog, folder = block(Path(argv[1])), Path(argv[3])
    laws = {entry["law"]: entry["stops_at"] for entry in block(Path(argv[2]))["laws"]}
    rows, own = {}, set()
    for f in sorted(folder.glob("*.md")):
        declaration = block(f)["declaration"]
        for row in declaration["enforcement"]:
            rows[row["requirement"]] = row
            if declaration["restates"] == "model":
                own.add(row["requirement"])
    rules, wrong = catalog["model_rules"], []
    placed, planted = Counter(catalog["own"]["rows"] + catalog["standard_only"]), Counter(catalog["own"]["laws"])
    count, table = Counter(), []
    for name, n in Counter(r["rule"] for r in rules).items():
        if n > 1:
            wrong.append(f"{name}: the catalog lists it {n} times")
    for rule in rules:
        names = ([rule["rule"]] if rule["rule"] in own else []) + rule.get("requirements", []) + rule.get("rows", [])
        placed.update(names)
        planted.update(rule.get("laws", []))
        checks = [shown(rows[n]) for n in names if n in rows]
        states = {how for how, _ in checks} - {"aside"}
        state = "waits" if states <= {"waits"} else "partly" if "waits" in states else "holds"
        count[state] += 1
        if state != "holds":
            print(f"{state:7} {rule['rule']}: " + ("; ".join(words for how, words in checks if how == "waits") or "no row says how"))
        stages = ", ".join(rule.get("checked_at") or rule["shown_by"])
        table.append(f"| `{rule['rule']}` | {state} | {rule['binds']} | {stages} | {'<br>'.join(words for _, words in checks)} | "
                     + ", ".join(f"{law} ({laws.get(law)})" for law in rule.get("laws", [])) + " |")
    for what, known, seen in (("row", set(rows), placed), ("law", set(laws), planted)):
        wrong += [f"the {what} {x} belongs to no rule" for x in sorted(known - set(seen))]
        wrong += [f"the {what} {x} belongs to {n} rules" for x, n in sorted(seen.items()) if n > 1]
        wrong += [f"a rule names the {what} {x}, which does not exist" for x in sorted(set(seen) - known)]
    if view:
        view.write_text("# What proves each rule of the model\n\n| Rule | State | Binds | The model checks it at, or shows it by | RI-2's checks, each with its stage | Laws, each with the stage that stops its defect |\n"
                        "|---|---|---|---|---|---|\n" + "\n".join(table) + "\n")
    if wrong:
        print("refused:\n  " + "\n  ".join(wrong))
        return 1
    print(f"{len(rules)} rules of the model: {count['holds']} hold, {count['partly']} hold in part, {count['waits']} wait")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

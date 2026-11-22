"""Turn a domain's cases (O-5) into run cases and planted defects, after checking each case against
the domain's generated rules.

    python3 -I tools/generator/generate_cases.py <template> <ledger> <decisions> <registry> <out.json>

The tool reads the ledger, which must check clean, and the generated artifacts the cases exercise:
the domain constitution's conditions, and the ingress's authorization condition. Both are in the
condition language, so the tool evaluates them now, before any component exists. For each case it
binds the caller's declared name and the request's entries, as the person typed them, and works
out where the request stops: refused by the authorization, refused by a rule, or passed to the
operation. Then it checks five things, and writes nothing when any fails:

1. **Each case agrees with the rules.** A case that expects a refusal is refused, with the message
   the case shows. A case that expects any other outcome passes every rule.
2. **Each rule holds in one case and refuses in another,** so a mistranslated rule shows up as a
   failing case (`doc/DOMAIN_DESIGN_PROPOSAL.md` §5).
3. **The cases kill each rule's mutant.** With the rule removed, at least one case disagrees.
4. **The cases kill the authorization's mutant** in the same way.
5. **Each case with a `given` names an outcome a capability gives.** A domain that remembers
   nothing (C-1 is empty) has no state a request can reach, so such a case runs against a planted
   defect in the capability whose outcome it expects.

The file holds the run cases, which conformance and the run read in the next slice, and the
planted defects. The same ledger and registry always give the same bytes. Nobody edits the file.
Uses only the Python standard library.
"""

from __future__ import annotations

import io
import json
import re
import sys
from contextlib import redirect_stdout
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent.parent / role) for role in ("ledger", "generator", "checker", "tests")]
import check_lanes  # noqa: E402
import condition_language as cl  # noqa: E402
import ledger  # noqa: E402
from generate_behavior import word  # noqa: E402

TOOL = "tools/generator/generate_cases.py"
AUTHORIZATION = "authorization"


def block(path: Path) -> dict:
    if not path.is_file():
        raise SystemExit(f"refused: {path} is missing; generate the domain's lanes first")
    return check_lanes.read_block(check_lanes.blocks_in(path)[0])


def value(expr: str, env: dict):
    cl._steps[0] = 0
    return cl.evaluate(cl.parse(expr), env, cl.helpers(env))


def stop(case: dict, inputs: list[str], auth: dict | None, rules: list[dict]) -> tuple[str, str | None]:
    """Where a request stops: (`authorization` or a rule's address, its message), or ("passes", None).
    The authorization runs before the entries."""
    request = {k: str(case["request"].get(k, "")) for k in inputs}
    if auth is not None and not cl.truth(value(auth["when"], {"admitted": {}, "actor": {"name": str(case["caller"])}})):
        return AUTHORIZATION, auth["refuses_with"]
    for r in rules:
        if not cl.truth(value(r["check"], {"admitted": {}, **request})):
            return r["rule"], value(r["says"], {"admitted": {}})
    return "passes", None


def disagrees(case: dict, at: str, message: str | None) -> str | None:
    shown = case.get("shows") or {}
    said = shown.get("message", shown.get("note"))
    if case["then"] == "refused":
        if at == "passes":
            return "expects a refusal, and every rule passes"
        if said != message:
            return f"shows {said!r}, and {at} says {message!r}"
        return None
    if at != "passes":
        return f"expects {case['then']!r}, and {at} refuses it with {message!r}"
    return None


def main(argv: list[str]) -> int:
    if len(argv) != 6:
        print(__doc__)
        return 1
    template, led, dec, registry, out = Path(argv[1]), Path(argv[2]), Path(argv[3]), Path(argv[4]), Path(argv[5])
    said = io.StringIO()
    with redirect_stdout(said):
        clean = ledger.check(template, led, dec) == 0
    if not clean:
        print(said.getvalue())
        print("refused: the ledger does not check clean, so no case is generated")
        return 1
    qs = ledger.questions(led)
    a = {q: (ledger.read_yaml(v["raw"]) if v["raw"] is not None else None) for q, v in qs.items()}
    ns = a["P-1"]["name"]
    cases = a["O-5"] or []
    if not cases:
        print("refused: the ledger states no case")
        return 1
    ops = {o["operation"]: o for o in a["O-1"]}
    dpcn_id = f"{ns}::DPCN_{ns.upper()}_V0"
    dpcn = block(registry / f"domain-policy/DOMAIN_CONSTITUTION/DPCN_{ns.upper()}_V0.md")
    row_of = {r["refuses_when"]: f"{dpcn_id}#{r['requirement']}" for r in dpcn["declaration"]["enforcement"]}

    run_cases, findings, verdicts = [], [], {}
    behavior = {}
    for name, op in ops.items():
        stem = word(name).upper()
        dbti_block = block(registry / f"domain-behavior/TRANSPORT_INGRESS/DBTI_{stem}_V0.md")
        dbti = dbti_block["declaration"]
        dbte = block(registry / f"domain-behavior/TRANSPORT_EGRESS/DBTE_{stem}_V0.md")["declaration"]
        rules = [{"rule": row_of[c["condition"]], "check": c["check"], "says": c["says"]}
                 for c in dpcn["declaration"]["conditions"] if c["operation"] == word(name)]
        behavior[name] = {"ingress": dbti_block["envelope"]["identity"], "intent": dbti["intent"], "public": dbti["operation_identity"], "auth": dbti["authorization"],
                          "rules": rules, "classes": {c["outcome"]: c["result_class"] for c in dbte["result_classes"]},
                          "inputs": [word(k) for k in op["inputs"]], "raw_inputs": list(op["inputs"])}

    def predict(case: dict, drop: str | None = None) -> tuple[str, str | None]:
        b = behavior[case["when"]]
        req = {word(k): v for k, v in case["request"].items()}
        auth = None if drop == AUTHORIZATION else b["auth"]
        rules = [r for r in b["rules"] if r["rule"] != drop]
        return stop({"request": req, "caller": case["caller"]}, b["inputs"], auth, rules)

    comp = {o: c for c in (a["C-2"] or []) for o in c["outcomes"]}
    planted = []
    for n, case in enumerate(cases, 1):
        if case["when"] not in behavior:
            findings.append(f"case {n}: {case['when']!r} is no operation")
            continue
        b = behavior[case["when"]]
        against = "the component"
        if case.get("given"):
            if a["C-1"]:
                findings.append(f"case {n}: a domain that remembers state sets `given` through its state, which this tool does not do yet")
                continue
            ends = ops[case["when"]]["ends"]
            source = [o for o, to in ends.items() if word(re.sub(r"^.*, then ", "", to)) == word(case["then"]) and o in comp]
            if len(source) != 1:
                findings.append(f"case {n}: `given` needs a planted defect, and no single capability outcome gives {case['then']!r}")
                continue
            capability = comp[source[0]]["by"]
            against = "a planted defect"
            planted.append({"kind": "capability_outcome", "in": f"{ns}::DBCT_{word(capability).upper()}_V0",
                            "makes": case["given"], "outcome": word(source[0]), "for_case": n})
            at, message = "passes", None
        else:
            at, message = predict(case)
            why = disagrees(case, at, message)
            if why:
                findings.append(f"case {n}: {why}")
            verdicts[n] = (at, message)
        request = {word(k): (str(case["request"].get(k, "")) if not case.get("given") else None) for k in b["raw_inputs"]}
        run_cases.append({
            "case": n,
            "answer": {"question": "O-5", "item": n, "digest": ledger.digest(case)},
            "intent": b["intent"], "public_name": b["public"], "caller": str(case["caller"]),
            "request": request, "given": case.get("given"), "runs_against": against,
            "stops_at": (f"{b['ingress']}#{AUTHORIZATION}" if at == AUTHORIZATION else at) if at != "passes" else None,
            "expect": {"outcome": word(case["then"]), "result_class": b["classes"].get(word(case["then"])),
                       "shows": case.get("shows"), "gives": case.get("gives"), "keeps": case.get("keeps")},
        })

    # each rule holds in one case and refuses in another; the cases kill every mutant
    coverage = []
    for name, b in behavior.items():
        mine = [n for n, c in enumerate(cases, 1) if c["when"] == name and n in verdicts]
        checks = [(AUTHORIZATION, lambda c: value(b["auth"]["when"], {"admitted": {}, "actor": {"name": str(c["caller"])}}))]
        for r in b["rules"]:
            checks.append((r["rule"], lambda c, r=r: value(r["check"], {"admitted": {}, **{k: str({word(x): v for x, v in c["request"].items()}.get(k, "")) for k in b["inputs"]}})))
        for rule, check in checks:
            results = {n: cl.truth(check(cases[n - 1])) for n in mine}
            killed = [n for n in mine if disagrees(cases[n - 1], *predict(cases[n - 1], rule))]
            label = f"{b['ingress']}#{AUTHORIZATION}" if rule == AUTHORIZATION else rule
            if not any(results.values()):
                findings.append(f"{label}: no case holds under it")
            if all(results.values()):
                findings.append(f"{label}: no case refuses under it")
            if not killed:
                findings.append(f"{label}: removing it changes no case")
            coverage.append({"rule": label, "holds_in": [n for n, ok in results.items() if ok],
                             "refuses_in": [n for n, ok in results.items() if not ok]})
            planted.append({"kind": "rule_removed", "in": label, "killed_by": killed})

    if findings:
        print("refused: the cases and the generated rules disagree")
        print("\n".join(f"  {f}" for f in findings))
        return 1
    record = {"from": {"ledger": re.search(r"identity: `([^`]+)`", led.read_text()).group(1),
                       "tool": TOOL, "question": "O-5"},
              "domain": ns, "run_cases": run_cases, "planted_defects": planted, "rule_coverage": coverage}
    out.write_text(json.dumps(record, indent=1, sort_keys=True, ensure_ascii=False) + "\n")
    against = sum(1 for c in run_cases if c["runs_against"] == "a planted defect")
    print(f"wrote {out}")
    print(f"{len(run_cases)} run cases, {against} against a planted defect; every case agrees with the rules")
    for c, d in zip(coverage, [p for p in planted if p["kind"] == "rule_removed"]):
        print(f"  {c['rule']}: holds in {len(c['holds_in'])} cases, refuses in {len(c['refuses_in'])}, "
              f"and {len(d['killed_by'])} cases catch its removal")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

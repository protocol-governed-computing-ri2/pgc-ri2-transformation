"""Turn a domain's cases (O-5) into run cases and planted defects, after checking each case against
the domain's generated rules.

    python3 -I tools/lanes/ledger_to_run_cases.py <template> <ledger> <decisions> <registry> <out.json>
    python3 -I tools/lanes/ledger_to_run_cases.py <template> <ledger> <decisions> <registry> <out.json> --requests <case_requests.md>

The tool reads the ledger, which must check clean, and the generated artifacts the cases exercise:
the domain constitution's conditions, and the authorization of the security binding's command grant. Both are in the
condition language, so the tool evaluates them now, before any component exists. For each case it
binds the caller's declared name and the request's entries, as the person typed them, and works
out where the request stops: refused by the authorization, refused by a rule, or passed to the
operation. Then it checks five things, and writes nothing when any fails:

1. **Each case agrees with the rules.** A case that expects a refusal is refused, with the message
   the case shows. A case that expects any other outcome passes every rule.
2. **Each rule holds in one case and refuses in another,** so a mistranslated rule shows up as a
   failing case (`design/DESIGN.md` §26).
3. **The cases kill each rule's mutant.** With the rule removed, at least one case disagrees.
4. **The cases kill the authorization's mutant** in the same way.
5. **Each case with a `given` names an outcome a capability gives.** A domain that remembers
   nothing (C-1 is empty) has no state a request can reach, so such a case runs against a planted
   defect in the capability whose outcome it expects. A case of an operation that reaches an
   outside system (C-6) is the exception: its `given` is what the outside system holds, and the run
   case names it as its `mailbox`, with the `place` M-1 binds and what the mailbox must hold `after`.
   The tool works out `after` from the case's outcome: a mark the mailbox took sets the message's
   flag, a send it took adds one sent message, and every other run leaves the mailbox as it was.

**A domain that remembers state** (C-1 is not empty) gives `--requests`: the owner-confirmed file that
restates each case's `given` as earlier requests, names its caller as a person, and lists every
record its request changes. A restated case names the change request it arrived in with `cr`, 0
when absent, and the ledger at change request `n` reads only the cases up to `n`. So one file serves
every release. The tool then works out where each request stops, in the order the
runtime checks: the authorization, the caller's account, the records the request names, then the
rules. It also checks:

6. **Each restated request matches its case.** It names the same entries, with the same values,
   except where the case names a record by its identifier.
7. **Every earlier request passes,** so each case reaches its starting state.
8. **The account check and the record check each refuse a case,** and their removal changes one.
   They are the runtime's own checks, so the tool asks this across the domain. When a command grant
   names an account, the account check is the gate, and the authorization need not refuse a case.
9. **Every transition of every object type runs,** in an earlier request, in a case, or in a run a
   case's own event starts, which the case names in `delivers` and the runner checks.

In a domain that announces events (O-4), each such run case also names the events its run
announces: every event of its operation when the case ends in the outcome that does it, and none
otherwise.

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

sys.path[:0] = [str(Path(__file__).resolve().parent.parent / role) for role in ("ledger", "lanes", "proposal", "evidence", "lib", "tests")]
import check_lanes  # noqa: E402
import condition_language as cl  # noqa: E402
import ledger  # noqa: E402
import roles  # noqa: E402
from ledger_to_behavior import word  # noqa: E402

TOOL = "tools/lanes/ledger_to_run_cases.py"
AUTHORIZATION = "authorization"
COMMAND = "command"
ROLE = "role"


def command_grant(desb: dict) -> dict:
    """The authorization of a security binding's command grant (G1): what a caller's command must meet."""
    found = [g["command"]["authorization"] for g in desb.get("grants") or [] if isinstance(g, dict) and g.get("command") is not None]
    if len(found) != 1:
        raise SystemExit(f"refused: a security binding holds {len(found)} command grants, and a run case needs one")
    return found[0]


def security_of(registry: Path, stem: str) -> tuple[str, dict]:
    """The identity of an operation's security binding, and its command grant's authorization."""
    b = block(registry / f"domain-binding/DOMAIN_SECURITY_BINDING/DESB_{stem}.yaml")
    return b["envelope"]["identity"], command_grant(b["declaration"])


def command_path(dbti: dict) -> dict:
    """The command path of an ingress's declaration: the one path that holds `command` (T1)."""
    found = [p["command"] for p in dbti.get("paths") or [] if isinstance(p, dict) and p.get("command") is not None]
    if len(found) != 1:
        raise SystemExit(f"refused: the ingress holds {len(found)} command paths, and a run case needs one")
    return found[0]


def block(path: Path) -> dict:
    if not path.is_file():
        raise SystemExit(f"refused: {path} is missing; generate the domain's lanes first")
    return check_lanes.read_block(check_lanes.blocks_in(path)[0])


def value(expr: str, env: dict):
    cl._steps[0] = 0
    return cl.evaluate(cl.parse(expr), env, cl.helpers(env))


def empties(op: dict) -> dict:
    """Each optional input's value when its entry is empty (O-1 `when_empty`)."""
    return {word(k): str(v["when_empty"]) for k, v in op["inputs"].items() if v.get("when_empty") is not None}


def filled(request: dict, inputs: list[str], empty: dict) -> dict:
    """The entries the rules read: as the runtime does, an empty entry takes its `when_empty` value."""
    return {k: str(request.get(k, "")) or empty.get(k, "") for k in inputs}


def stop(case: dict, inputs: list[str], auth: dict | None, rules: list[dict], empty: dict | None = None,
         actor: dict | None = None) -> tuple[str, str | None]:
    """Where a request stops: (`authorization` or a rule's address, its message), or ("passes", None).
    The authorization runs before the entries, over `actor`, the caller by name by default."""
    request = filled(case["request"], inputs, empty or {})
    if auth is not None and not cl.truth(value(auth["when"], {"admitted": {}, "actor": actor or {"name": str(case["caller"])}})):
        return AUTHORIZATION, auth["refuses_with"]
    for r in rules:
        if not cl.truth(value(r["check"], {"admitted": {}, **request})):
            return r["rule"], value(r["says"], {"admitted": {}})
    return "passes", None


MARKS = {"read": ("seen", True), "unread": ("seen", False), "flagged": ("flagged", True), "unflagged": ("flagged", False)}


def after(case: dict, o6: dict) -> dict:
    """What a mailbox holds after a case's run: each inbox message's marks, and how many messages it
    sent. Only an answer that means the mailbox took the request changes it."""
    inbox = [{"message": str(i), "seen": bool(m.get("seen")), "flagged": bool(m.get("flagged"))}
             for i, m in enumerate(case["given"].get("inbox") or [], 1)]
    took = {w for w, o in (o6.get("answers") or {}).items() if o == case["then"]} & {"mutated", "unchanged"}
    sent = 0
    if took and o6["asks"] == "mark":
        req = {word(k): str(v) for k, v in case["request"].items()}
        flag, value = MARKS[req["mark"]]
        for m in inbox:
            if m["message"] == req["message"]:
                m[flag] = value
    if took and o6["asks"] == "send":
        sent = 1
    return {"inbox": inbox, "sent": sent}


def disagrees(case: dict, at: str, message: str | None, says: dict | None = None) -> str | None:
    """Whether a case disagrees with where its request stops. `says` gives each outcome's own
    sentence (B-6). A case that ends in that outcome and shows a message must show that sentence."""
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
    if says is not None and "message" in shown and shown["message"] != says.get(word(case["then"])):
        return f"shows {shown['message']!r}, and the outcome {case['then']!r} says {says.get(word(case['then']))!r}"
    return None


ACCOUNT, ON_RECORD, GUARD = "account", "on_record", "guard"
# the coherence law each runtime check of a stateful domain enforces (catalogs/COHERENCE_LAWS.md)
LAW_OF = {ACCOUNT: {"makes": "the run skips the check that the caller has an account (G1)"},
          ON_RECORD: {"makes": "the run skips the check that the caller owns each record it names (G3)"},
          GUARD: {"makes": "the state workflow skips its guard on the record the request names (design 3b, S5)"}}


def guard_holds(alternatives: list, caller: str, record: dict, role: str | None = None) -> bool:
    """Whether one alternative of a state step's guard holds: each test it names holds. A caller
    acting in a role meets `caller_is` by the role, and a record field by their own name."""
    return any(all([a.get("caller_is") is None or a["caller_is"] == (role or caller),
                    a.get("field") is None or record.get(a["field"]) == caller,
                    a.get("in_state") is None or record.get("stage") in a["in_state"]]) for a in alternatives)


def stateful(argv: list[str], a: dict, led: Path, registry: Path, out: Path, requests_path: Path) -> int:
    """The run cases of a domain that remembers state: each case's earlier requests, its request,
    where each stops, and the records its request changes."""
    ns = a["P-1"]["name"]
    cases = a["O-5"] or []
    restated = check_lanes.read_block(check_lanes.blocks_in(requests_path)[0]) if requests_path.is_file() else None
    if not isinstance(restated, list):
        print(f"refused: {requests_path} holds no list of restated cases")
        return 1
    # each restated case names the change request it arrived in (`cr`, 0 when absent). The ledger at
    # change request n reads the cases up to n, and a later change request's cases wait for it
    at = ledger.header(led)["cr"]
    restated = [r for r in restated if r.get("cr", 0) <= at]
    by_case = {r["case"]: r for r in restated}
    if sorted(by_case) != list(range(1, len(cases) + 1)):
        print(f"refused: {requests_path} restates cases {sorted(by_case)}, and O-5 states cases 1 to {len(cases)}")
        return 1
    ops = {o["operation"]: o for o in a["O-1"]}
    dpcn_id = f"{ns}::DPCN_{ns.upper()}"
    dpcn = block(registry / f"domain-policy/DOMAIN_CONSTITUTION/DPCN_{ns.upper()}.yaml")
    row_of = {r["refuses_when"]: f"{dpcn_id}#{r['requirement']}" for r in dpcn["declaration"]["enforcement"] if "refuses_when" in r}
    # each actor's kind and the name a caller declares for it (B-4), for admission by role
    actors = {}
    for f in sorted((registry / "domain-behavior/ACTOR").glob("DBAC_*.yaml")):
        d = block(f)["declaration"]
        actors[d["actor"]] = (d.get("kind"), str(d.get("declared_as", d["actor"])))
    declared = {d for _, d in actors.values()}
    behavior = {}
    for name, op in ops.items():
        stem = word(name).upper()
        dbti_block = block(registry / f"domain-behavior/TRANSPORT_INGRESS/DBTI_{stem}.yaml")
        dbti = dbti_block["declaration"]
        dbte = block(registry / f"domain-behavior/TRANSPORT_EGRESS/DBTE_{stem}.yaml")["declaration"]
        acts = [o for o in op["outcomes"] if o != "refused" and not o.startswith(("refused", "no change"))]
        dbwf = block(registry / f"domain-behavior/WORKFLOW/DBWF_{stem}.yaml")["declaration"]
        guard = next((st["guard"] for st in dbwf["steps"] if st.get("state") and st.get("guard")), None)
        security, auth = security_of(registry, stem)
        desb = block(registry / f"domain-binding/DOMAIN_SECURITY_BINDING/DESB_{stem}.yaml")["declaration"]
        grant_actors = next(g["command"].get("actors") or [] for g in desb["grants"] if isinstance(g, dict) and g.get("command") is not None)
        typed = [actors[w] for w in grant_actors if w in actors and actors[w][0]]
        behavior[name] = {"typed": typed,
            "ingress": dbti_block["envelope"]["identity"], "security": security, "workflow": block(registry / f"domain-behavior/WORKFLOW/DBWF_{stem}.yaml")["envelope"]["identity"], "public": command_path(dbti)["operation_identity"],
            "auth": auth, "inputs": [word(k) for k in op["inputs"]], "empty": empties(op),
            "rules": [{"rule": row_of[c["condition"]], "check": c["check"], "says": c["says"]}
                      for c in dpcn["declaration"].get("conditions", []) if c["over"] == "request" and c["operation"] == word(name)],
            "classes": {c["outcome"]: c["result_class"] for c in dbte["result_classes"]},
            "says": {c["outcome"]: c["says"] for c in dbte["result_classes"] if c.get("says")},
            "adds": {c["outcome"]: c["adds"] for c in dbte["result_classes"] if c.get("adds")}, "guard": guard,
            "done": word(acts[0]) if len(acts) == 1 else None}

    def predict(name: str, caller: str, request: dict, signed: set, owner: dict, drop: str | None = None,
                records: dict | None = None, acting: str | None = None, held: frozenset = frozenset()) -> tuple[str, str | None]:
        """Where a request stops, in the runtime's order, or ("passes", None)."""
        b = behavior[name]
        auth = b["auth"]
        refused, actor = roles.admit(b["typed"], declared, caller, acting, set(held), auth["refuses_with"])
        if drop != AUTHORIZATION and refused is not None:
            return f"{b['security']}#role", refused
        if drop != AUTHORIZATION and not cl.truth(value(auth["when"], {"admitted": {}, "actor": actor or {"name": caller}})):
            return f"{b['security']}#{COMMAND}", auth["refuses_with"]
        account = auth.get("account")
        if drop != ACCOUNT and account and account["if_none"] == "refuse" and caller not in signed:
            return f"{b['security']}#{ACCOUNT}", auth["refuses_with"]
        if drop != ON_RECORD:
            for r in auth.get("on_record") or []:
                ref = str(request.get(r["input"], ""))
                if not (ref.startswith("@") and owner.get(ref[1:]) == caller and caller in signed):
                    return f"{b['security']}#{ON_RECORD}", auth["refuses_with"]
        for r in b["rules"]:
            if r["rule"] != drop and not cl.truth(value(r["check"], {"admitted": {}, **filled(request, b["inputs"], b["empty"])})):
                return r["rule"], value(r["says"], {"admitted": {}})
        # the state step's guard, on the record the request names, after the rules (design 3b, S5)
        if b["guard"] and drop not in (AUTHORIZATION, GUARD):
            ref = next((str(v) for v in request.values() if str(v).startswith("@")), None)
            # an input that finds its record by a field (O-1 `by`) names the earlier record whose
            # field holds the value, the latest one first
            for k, d in ((ops[name].get("inputs") or {}).items() if ref is None else ()):
                x = request.get(word(k))
                if isinstance(d, dict) and d.get("by") and isinstance(x, str) and x:
                    ref = next(("@" + n for n, r in reversed(list((records or {}).items())) if str(r.get(word(d["by"]))) == x), None)
                    if ref:
                        break
            # with no record named, as on a create or a selection, only the caller is tested; construction
            # refuses a record test there (S10)
            alts = b["guard"] if ref else [{k: v for k, v in a.items() if k == "caller_is"} for a in b["guard"]]
            if not guard_holds(alts, caller, (records or {}).get(ref[1:], {}) if ref else {}, actor.get("role")):
                return f"{b['workflow']}#{GUARD}", auth["refuses_with"]
        return "passes", None

    def says_for(name: str, request: dict) -> dict:
        """Each outcome's sentence for one request, with the words `adds` gives when its condition holds."""
        b = behavior[name]
        out = dict(b["says"])
        for o, extra in b["adds"].items():
            entries = {k: {"true": True, "false": False}.get(str(v).lower(), v) for k, v in filled(request, b["inputs"], b["empty"]).items()}
            if o in out and cl.truth(value(extra["when"], {"admitted": {}, **entries})):
                out[o] = f"{out[o]} {extra['words']}"
        return out

    def words(entries: dict) -> dict:
        return {word(k): v if isinstance(v, bool) else str(v) for k, v in (entries or {}).items()}

    findings, run_cases, results = [], [], {}
    gates: dict[str, dict] = {}
    transitions = [(st["state"], t) for st in a["C-1"] for t in st["lifecycle"]["transitions"]]
    taken = {i: [] for i in range(len(transitions))}

    def took(name: str, n: int) -> None:
        for i, (_, t) in enumerate(transitions):
            if t["by"] == name and n not in taken[i]:
                taken[i].append(n)

    for n, case in enumerate(cases, 1):
        r = by_case[n]
        name = case["when"]
        if name not in behavior:
            findings.append(f"case {n}: {name!r} is no operation")
            continue
        b = behavior[name]
        request = words(r["request"])
        ledger_request = words(case["request"])
        if sorted(request) != sorted(ledger_request):
            findings.append(f"case {n}: the restated request names {sorted(request)}, and the case names {sorted(ledger_request)}")
        for k, v in ledger_request.items():
            if isinstance(v, bool):
                if request.get(k) != v:
                    findings.append(f"case {n}: the restated request gives {k} {request.get(k)!r}, and the case gives {v!r}")
                continue
            v = re.sub(r"@([a-z][a-z0-9_]*/case\.[a-z][a-z0-9_]*)", lambda m: "@" + word(m.group(1)), v)
            if "identifier" not in v and request.get(k) != v:
                findings.append(f"case {n}: the restated request gives {k} {request.get(k)!r}, and the case gives {v!r}")
        signed, owner, given, records = set(), {}, [], {}
        # the roles the case's caller and each earlier caller hold when the case starts, and the
        # roles revoked before its request runs: the runner keeps the holdings in the store
        lost = {(str(r["caller"]), x) for x in [*(r.get("unheld") or []), *(r.get("revoked") or [])]}
        pairs = {(str(x["caller"]), x["acting_as"]) for x in [*r["given"], r] if x.get("acting_as")}
        holds = sorted(pairs - lost)
        revoked = sorted((str(r["caller"]), x) for x in r.get("revoked") or [])
        before = frozenset(holds) | frozenset(revoked)

        def held_by(who: str, at: frozenset) -> frozenset:
            return frozenset(role for p, role in at if p == who)
        for g in r["given"]:
            gb = behavior.get(g["operation"])
            if gb is None or gb["done"] is None:
                findings.append(f"case {n}: an earlier request runs {g['operation']!r}, which is no operation with one outcome that does it")
                continue
            ginputs = words(g.get("inputs"))
            at, _ = predict(g["operation"], g["caller"], ginputs, signed, owner, records=records,
                            acting=g.get("acting_as"), held=held_by(str(g["caller"]), before))
            if at != "passes":
                findings.append(f"case {n}: the earlier request {g['operation']!r} by {g['caller']} stops at {at}")
            if (gb["auth"].get("account") or {}).get("if_none") == "admit":
                signed.add(g["caller"])
            # an operation that names no account, and creates an account for someone else, makes the
            # account its request's key field names: the name that caller is known by (D138)
            if not gb["auth"].get("account"):
                for key in {b2["auth"]["account"]["field"] for b2 in behavior.values() if b2["auth"].get("account")}:
                    if isinstance(ginputs.get(key), str) and ginputs[key]:
                        signed.add(ginputs[key])
                # an operation that deletes a record found by the account's key field, or erases that
                # field, removes the account, so its holder signs in to none (I2)
                keys = {b2["auth"]["account"]["field"] for b2 in behavior.values() if b2["auth"].get("account")}
                gop = ops[g["operation"]]
                if any(isinstance(d, dict) and (d.get("change") == "deleted" or keys & {word(f) for f in d.get("erases") or []}) for d in (gop.get("affects") or {}).values()):
                    for k, d in (gop.get("inputs") or {}).items():
                        if isinstance(d, dict) and d.get("by") is not None and word(d["by"]) in keys:
                            signed.discard(ginputs.get(word(k)))
            if g.get("as"):
                owner[g["as"]] = g["caller"]
                records[g["as"]] = dict(ginputs)
            for k, v in ginputs.items():
                if isinstance(v, str) and v.startswith("@") and v[1:] in records:
                    records[v[1:]] |= {k2: v2 for k2, v2 in ginputs.items() if not str(v2).startswith("@")}
            took(g["operation"], n)
            step = {"caller": g["caller"], **({"acting_as": g["acting_as"]} if g.get("acting_as") else {}),
                    "public_name": gb["public"], "request": ginputs, "expect": gb["done"]}
            if g.get("as"):
                step["as"] = g["as"]
            given.append(step)
        acting, held = r.get("acting_as"), held_by(str(r["caller"]), frozenset(holds))
        at, message = predict(name, str(r["caller"]), request, signed, owner, records=records, acting=acting, held=held)
        results[n] = (name, str(r["caller"]), request, frozenset(signed), dict(owner), records, acting, held)
        why = disagrees(case, at, message, says_for(name, request))
        if why:
            findings.append(f"case {n}: {why}")
        # a request that names a record the domain does not hold may end in the success outcome too, when
        # the operation's `finds` says so: the run then changes nothing, and announces nothing
        idle = str(case.get("finds_nothing")).lower() in ("yes", "true")
        if idle and case["then"] not in [f.get("missing") for f in (ops[name].get("finds") or {}).values()]:
            findings.append(f"case {n}: it finds nothing, and {name!r} ends no missing record in {case['then']!r}")
        if at == "passes" and word(case["then"]) == b["done"] and not idle:
            took(name, n)
        # the runs the case's own events start, which the runner checks, take their transitions too
        heard = {e["event"] for e in a.get("O-4") or [] if e["operation"] == name}
        for o in case.get("delivers") or []:
            for ls in a.get("O-6") or []:
                if ls.get("from") is None and ls["event"] in heard and o in next(op for op in a["O-1"] if op["operation"] == ls["operation"])["outcomes"]:
                    took(ls["operation"], n)
        run_cases.append({
            "case": n,
            "answer": {"question": "O-5", "item": n, "digest": ledger.digest(case)},
            "workflow": b["workflow"], "public_name": b["public"], "caller": str(r["caller"]),
            **({"acting_as": acting} if acting else {}),
            **({"holds": [{"principal": p, "role": x} for p, x in holds]} if holds else {}),
            **({"revoked": [{"principal": p, "role": x} for p, x in revoked]} if revoked else {}), "given": given, "request": request, "runs_against": "the component",
            "stops_at": at if at != "passes" else None,
            "expect": {"outcome": word(case["then"]), "result_class": b["classes"].get(word(case["then"])),
                       "shows": case.get("shows"), "gives": r.get("gives"), "keeps": case.get("keeps"),
                       "changes": r.get("changes") or [], **({"gives_each": r["gives_each"]} if r.get("gives_each") else {}),
                       **({"delivers": [word(o) for o in case["delivers"]]} if case.get("delivers") is not None else {}),
                       **({"announces": sorted(f"{ns}::DBEV_{word(e['event']).upper()}" for e in a["O-4"]
                                               if e["operation"] == name and at == "passes" and word(case["then"]) == b["done"] and not idle)}
                          if a.get("O-4") else {})},
        })

    # each rule, and each runtime check, holds in one case and refuses in another; removing it changes a case
    def again(n: int, drop: str | None) -> tuple[str, str | None]:
        name, caller, request, signed, owner, records, acting, held = results[n]
        return predict(name, caller, request, set(signed), owner, drop, records, acting, held)

    coverage, planted = [], []
    labels = []
    for name, b in behavior.items():
        mine = [n for n in results if results[n][0] == name]
        has_account = bool(b["auth"].get("account"))
        if not has_account:
            labels.append((f"{b['security']}#{COMMAND}", AUTHORIZATION, mine))
        labels += [(rule["rule"], rule["rule"], mine) for rule in b["rules"]]
    if any(b["auth"].get("account") for b in behavior.values()):
        labels.append((f"{ns}: the caller's account", ACCOUNT, list(results)))
    if any(b["auth"].get("on_record") for b in behavior.values()):
        labels.append((f"{ns}: the records a request names", ON_RECORD, list(results)))
    for label, drop, mine in labels:
        stops = {n: again(n, None)[0] for n in mine}
        # an authorization's guard runs at its state step, and counts as part of the authorization
        guard_label = next((f"{b['workflow']}#{GUARD}" for b in behavior.values() if f"{b['security']}#{COMMAND}" == label), None)
        # admission by role runs first, and counts as part of the authorization too
        role_label = label.removesuffix(f"#{COMMAND}") + "#role" if label.endswith(f"#{COMMAND}") else None
        refused = [n for n in mine if stops[n] in (label, guard_label, role_label) or (drop in (ACCOUNT, ON_RECORD) and stops[n].endswith(f"#{drop}"))]
        reached = [n for n in mine if n not in refused]
        killed = [n for n in mine if disagrees(cases[n - 1], *again(n, drop), says_for(results[n][0], results[n][2]))]
        if not refused:
            findings.append(f"{label}: no case refuses under it")
        if not reached:
            findings.append(f"{label}: no case passes it")
        if not killed:
            findings.append(f"{label}: removing it changes no case")
        coverage.append({"rule": label, "holds_in": reached, "refuses_in": refused})
        planted.append({"kind": "rule_removed", "in": label, "killed_by": killed, **LAW_OF.get(drop, {})})
    for i, (state, t) in enumerate(transitions):
        if not taken[i]:
            findings.append(f"C-1 {state}: no case runs the transition to {t['to']} by {t['by']}")

    if findings:
        print("refused: the cases and the generated rules disagree")
        print("\n".join(f"  {f}" for f in findings))
        return 1
    record = {"from": {"ledger": re.search(r"identity: `([^`]+)`", led.read_text()).group(1), "tool": TOOL, "question": "O-5",
                       "requests": ledger.digest(restated)},
              "domain": ns, "request_log": bool(a.get("C-5")), "run_cases": run_cases, "planted_defects": planted, "rule_coverage": coverage,
              "transition_coverage": [{"object": state, "from": t.get("from"), "to": t["to"], "by": t["by"], "taken_in": taken[i]}
                                      for i, (state, t) in enumerate(transitions)]}
    out.write_text(json.dumps(record, indent=1, sort_keys=True, ensure_ascii=False) + "\n")
    print(f"wrote {out}")
    print(f"{len(run_cases)} run cases; every case agrees with the rules, and every transition runs")
    for c, d in zip(coverage, planted):
        print(f"  {c['rule']}: holds in {len(c['holds_in'])} cases, refuses in {len(c['refuses_in'])}, "
              f"and {len(d['killed_by'])} cases catch its removal")
    return 0


def main(argv: list[str]) -> int:
    requests = None
    if len(argv) == 8 and argv[6] == "--requests":
        requests, argv = Path(argv[7]), argv[:6]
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
    if a.get("C-1"):
        if requests is None:
            print("refused: a domain that remembers state needs --requests, the restated cases")
            return 1
        return stateful(argv, a, led, registry, out, requests)
    ops = {o["operation"]: o for o in a["O-1"]}
    dpcn_id = f"{ns}::DPCN_{ns.upper()}"
    dpcn = block(registry / f"domain-policy/DOMAIN_CONSTITUTION/DPCN_{ns.upper()}.yaml")
    row_of = {r["refuses_when"]: f"{dpcn_id}#{r['requirement']}" for r in dpcn["declaration"]["enforcement"] if "refuses_when" in r}
    # a domain whose cases name a role restates its callers: the person who acts in the role (D-47)
    restated = {}
    if requests is not None:
        kept = check_lanes.read_block(check_lanes.blocks_in(requests)[0]) if requests.is_file() else None
        if not isinstance(kept, list):
            print(f"refused: {requests} holds no list of restated cases")
            return 1
        restated = {r["case"]: r for r in kept if r.get("cr", 0) <= ledger.header(led)["cr"]}
    actors = {}
    for f in sorted((registry / "domain-behavior/ACTOR").glob("DBAC_*.yaml")):
        d = block(f)["declaration"]
        actors[d["actor"]] = (d.get("kind"), str(d.get("declared_as", d["actor"])))
    declared = {d for _, d in actors.values()}

    def caller_of(n: int, case: dict) -> tuple[str, str | None, list, list]:
        """The person a case's request comes from, the role they act in, the roles they hold when the
        case starts, and the roles the owner revokes before it runs."""
        r = restated.get(n)
        if r is None:
            return str(case["caller"]), None, [], []
        person, role = str(r["caller"]), r.get("acting_as")
        revoked = [{"principal": person, "role": x} for x in r.get("revoked") or []]
        holds = [{"principal": person, "role": role}] if role and role not in (r.get("unheld") or []) and role not in (r.get("revoked") or []) else []
        return person, role, holds, revoked

    run_cases, findings, verdicts = [], [], {}
    behavior = {}
    for name, op in ops.items():
        stem = word(name).upper()
        dbti_block = block(registry / f"domain-behavior/TRANSPORT_INGRESS/DBTI_{stem}.yaml")
        dbti = dbti_block["declaration"]
        dbte = block(registry / f"domain-behavior/TRANSPORT_EGRESS/DBTE_{stem}.yaml")["declaration"]
        rules = [{"rule": row_of[c["condition"]], "check": c["check"], "says": c["says"]}
                 for c in dpcn["declaration"].get("conditions", []) if c["over"] == "request" and c["operation"] == word(name)]
        security, auth = security_of(registry, stem)
        desb = block(registry / f"domain-binding/DOMAIN_SECURITY_BINDING/DESB_{stem}.yaml")["declaration"]
        grant_actors = next(g["command"].get("actors") or [] for g in desb["grants"] if isinstance(g, dict) and g.get("command") is not None)
        behavior[name] = {"typed": [actors[w] for w in grant_actors if w in actors and actors[w][0]],
                          "ingress": dbti_block["envelope"]["identity"], "security": security, "workflow": block(registry / f"domain-behavior/WORKFLOW/DBWF_{stem}.yaml")["envelope"]["identity"], "public": command_path(dbti)["operation_identity"], "auth": auth,
                          "rules": rules, "classes": {c["outcome"]: c["result_class"] for c in dbte["result_classes"]},
                          "inputs": [word(k) for k in op["inputs"]], "raw_inputs": list(op["inputs"]), "empty": empties(op)}

    def admitted(case: dict) -> tuple[str | None, dict]:
        """What the runtime says when it refuses the case's caller by role, or None, and the actor
        the grant's condition reads."""
        b = behavior[case["when"]]
        person, role, holds, _ = caller_of(next(i for i, x in enumerate(cases, 1) if x is case), case)
        return roles.admit(b["typed"], declared, person, role, {h["role"] for h in holds}, b["auth"]["refuses_with"])

    def predict(case: dict, drop: str | None = None) -> tuple[str, str | None]:
        b = behavior[case["when"]]
        req = {word(k): v for k, v in case["request"].items()}
        auth = None if drop == AUTHORIZATION else b["auth"]
        refused, actor = admitted(case)
        if auth is not None and refused is not None:
            return ROLE, refused
        rules = [r for r in b["rules"] if r["rule"] != drop]
        return stop({"request": req, "caller": case["caller"]}, b["inputs"], auth, rules, b["empty"], actor or None)

    comp = {o: c for c in (a["C-2"] or []) for o in c["outcomes"]}
    outside = {i["operation"]: i for i in a.get("C-6") or []}
    places = {m["capability"]: m["place"] for m in a.get("M-1") or []}
    planted = []
    for n, case in enumerate(cases, 1):
        if case["when"] not in behavior:
            findings.append(f"case {n}: {case['when']!r} is no operation")
            continue
        b = behavior[case["when"]]
        against = "the component"
        mailbox = None
        if case.get("given") and case["when"] in outside:
            at, message = predict(case)
            why = disagrees(case, at, message)
            if why:
                findings.append(f"case {n}: {why}")
            verdicts[n] = (at, message)
            mailbox = {"place": places[case["when"]], "given": case["given"],
                       "after": after(case, outside[case["when"]])}
        elif case.get("given"):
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
            planted.append({"kind": "capability_outcome", "in": f"{ns}::DBCT_{word(capability).upper()}",
                            "makes": case["given"], "outcome": word(source[0]), "for_case": n})
            at, message = "passes", None
        else:
            at, message = predict(case)
            why = disagrees(case, at, message)
            if why:
                findings.append(f"case {n}: {why}")
            verdicts[n] = (at, message)
        request = {word(k): (str(case["request"].get(k, "")) if not case.get("given") or mailbox else None) for k in b["raw_inputs"]}
        person, role, holds, revoked = caller_of(n, case)
        run_cases.append({
            "case": n,
            "answer": {"question": "O-5", "item": n, "digest": ledger.digest(case)},
            "workflow": b["workflow"], "public_name": b["public"], "caller": person,
            **({"acting_as": role} if role else {}), **({"holds": holds} if holds else {}), **({"revoked": revoked} if revoked else {}),
            "request": request, "given": None if mailbox else case.get("given"), "runs_against": against,
            **({"mailbox": mailbox} if mailbox else {}),
            "stops_at": ({AUTHORIZATION: f"{b['security']}#{COMMAND}", ROLE: f"{b['security']}#{ROLE}"}.get(at, at)) if at != "passes" else None,
            "expect": {"outcome": word(case["then"]), "result_class": b["classes"].get(word(case["then"])),
                       "shows": case.get("shows"), "gives": case.get("gives"), "keeps": case.get("keeps"),
                       # an event that carries nothing announces only on its own outcome (D53)
                       **({"announces": sorted(f"{ns}::DBEV_{word(e['event']).upper()}" for e in a["O-4"]
                                               if e["operation"] == case["when"] and e["event"] == case["then"] and at == "passes")} if a.get("O-4") else {})},
        })

    # each rule holds in one case and refuses in another; the cases kill every mutant
    coverage = []
    for name, b in behavior.items():
        mine = [n for n, c in enumerate(cases, 1) if c["when"] == name and n in verdicts]
        # the authorization holds when the role admits the caller and its condition holds
        checks = [(AUTHORIZATION, lambda c: admitted(c)[0] is None and value(b["auth"]["when"], {"admitted": {}, "actor": admitted(c)[1]}))]
        for r in b["rules"]:
            checks.append((r["rule"], lambda c, r=r: value(r["check"], {"admitted": {}, **filled({word(x): v for x, v in c["request"].items()}, b["inputs"], b["empty"])})))
        for rule, check in checks:
            results = {n: cl.truth(check(cases[n - 1])) for n in mine}
            killed = [n for n in mine if disagrees(cases[n - 1], *predict(cases[n - 1], rule))]
            label = f"{b['security']}#{COMMAND}" if rule == AUTHORIZATION else rule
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
    sys.exit(ledger.guarded("tools/lanes/ledger_to_run_cases.py", main, sys.argv))

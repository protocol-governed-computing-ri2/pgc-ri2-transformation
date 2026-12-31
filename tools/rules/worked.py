"""Write a workflow that works out a sequence of numbers and hands the result to an outside system that only takes it, such as a log.

The rules name the first number, the step from one number to the next, and what ends the sequence. So the generator writes the component that
works it out, and the one that hands the result over. `sequence` works out the same in Python, by the same rules. The player uses it, and the
engine runs the component, so two readings of the rules meet in each case.
"""
import json
import re

from catalog import PICKS, UNSURE, Stop, one_line, say, snake
from outside import CARGO, TOOLCHAIN

NOTE = "note"  # the output with words that depend on the run
RUST = {"largest": "max"}  # how the component picks a number
ALLOC = r'''
#[unsafe(no_mangle)]
pub extern "C" fn alloc(len: u32) -> u32 {
    let mut buf = Vec::<u8>::with_capacity(len as usize);
    let ptr = buf.as_mut_ptr();
    std::mem::forget(buf);
    ptr as u32
}

fn request<'a>(ptr: u32, len: u32) -> &'a str {
    let bytes = unsafe { std::slice::from_raw_parts(ptr as *const u8, len as usize) };
    std::str::from_utf8(bytes).expect("the request is UTF-8")
}

fn give(reply: String) -> u64 {
    let (at, n) = (reply.as_ptr() as u64, reply.len() as u64);
    std::mem::forget(reply);
    (at << 32) | n
}
'''
WORKS_OUT = r'''//! `<COMPONENT>`: generated from the rules of <DOMAIN>. Nobody edits it.
//!
<SAID>
use std::collections::BTreeSet;
<ALLOC>
/// The number after `n`.
fn after(n: u128) -> u128 {
    if n.is_multiple_of(2) { <EVEN> } else { <ODD> }
}

/// How the sequence ends, and its numbers.
fn grow(first: u128, budget: u128) -> (&'static str, Vec<u128>) {
    let (mut numbers, mut seen, mut twice, mut next) = (Vec::new(), BTreeSet::new(), false, first);
    loop {
        // in the order of the rule
<ENDS>
        twice = !seen.insert(next);
        numbers.push(next);
        next = after(next);
    }
}

/// What the caller gave, without the spaces around it. An entry that they left out takes its default.
fn entry(request: &str, name: &str, default: &str) -> String {
    let key = format!("\"{name}\":\"");
    let given = request.split_once(&key).map_or("", |(_, rest)| rest.split_once('"').expect("the entry closes").0).trim();
    if given.is_empty() { default.into() } else { given.into() }
}

#[unsafe(no_mangle)]
pub extern "C" fn run(ptr: u32, len: u32) -> u64 {
    // a check of the domain lets only whole numbers through, so no entry holds a quote or an escape
    let request = request(ptr, len);
<ENTRIES>
    let whole = |text: &str| text.parse::<u128>().unwrap_or(u128::MAX);
    let (end, numbers) = grow(whole(&<FROM>), <BUDGET>);
    let list = numbers.iter().map(u128::to_string).collect::<Vec<_>>().join(",");
    // the outputs of each ending, in the order of their names. An empty sequence has no first and no largest number
    let shown: &[&str] = match end {
<SHOWN>
        _ => &[],
    };
    let value = |name: &str| match name {
<VALUES>
        _ => None,
    };
    let outputs: Vec<String> = shown.iter().filter_map(|n| value(n).map(|v| format!(r#""{n}":{v}"#))).collect();
    give(format!(r#"{{"outcome":"{end}","outputs":{{{}}}}}"#, outputs.join(",")))
}
'''
HANDS_OVER = r'''//! `<COMPONENT>`: generated from the rules of <DOMAIN>. Nobody edits it.
//!
//! It reaches <WHO> only through `pgc.<DOOR>`, the platform's door, and gives the result back with a note where the rules have one.

#[link(wasm_import_module = "pgc")]
unsafe extern "C" {
    /// The platform's door to the outside system.
    fn <DOOR>(at: u32, len: u32) -> u32;
}

/// Each answer of the door, the outcome it ends with, and what the caller also reads then.
const ENDS: [(&str, &str, &str); <COUNT>] = [<ENDS>];
<ALLOC>
#[unsafe(no_mangle)]
pub extern "C" fn run(ptr: u32, len: u32) -> u64 {
    let result = request(ptr, len);
    let status = unsafe { <DOOR>(ptr, len) };
    let word = ["mutated", "not_mutated", "unknown", "unchanged"].get(status as usize).expect("the door gives a known status");
    let (_, outcome, note) = ENDS.iter().find(|(a, _, _)| a == word).expect("the rules say what each answer means");
    // the outputs stand in the order of their names
    let outputs = if note.is_empty() { result.to_string() } else { result.replacen(<BEFORE>, &format!(<WITH>), 1) };
    give(format!(r#"{{"outcome":"{outcome}","outputs":{outputs}}}"#))
}
'''


def sequence(domain, w, give):
    """The way in which a workflow's sequence ends for some entries, and its numbers."""
    f, steps, ends = domain.growth(w)
    after = lambda n: n // 2 if steps[("odd", "even")[n % 2 == 0]] is None else n * steps[("odd", "even")[n % 2 == 0]][0] + steps[("odd", "even")[n % 2 == 0]][1]
    numbers, coming = [], int(give[f["from"]])
    holds = {"reaches": lambda n: numbers[-1:] == [n], "twice": lambda _: numbers[-1:] and numbers[-1] in numbers[:-1], "budget": lambda e: len(numbers) == int(give[e]) + 1,
             "over": lambda word: coming > domain.limit(word)}
    while not (end := next((x for x, (kind, y) in ends.items() if holds[kind](y)), None)):
        numbers.append(coming)
        coming = after(coming)
    return end, numbers


def result(domain, w, card, give, numbers):
    """What a card of the result shows. An empty sequence has no first and no largest number."""
    f, _, _ = domain.growth(w)
    out = {}
    for x in domain.cards[card]:
        if x == w.worked["what"]:
            out[x] = [str(n) for n in numbers]
        elif x in domain.picked or x == f["from"]:
            out |= {x: str(PICKS[domain.picked[x]["the"]](numbers) if x in domain.picked else numbers[0])} if numbers else {}
        else:
            out[x] = give[x].strip()
    return out


class Worked:
    """The parts of the writer for a workflow that works out a sequence."""
    def log(self, w):
        """The outside system that takes the result, the platform's door to it, and what each answer of the door means."""
        system, b, T = self.bound("outside", w.outside["who"]), self.bound("asks", w.name), f"{w.name}: Then, all or nothing"
        door = self.doors.get(b["door"])
        if not door or door["serves"] != "mutate_external" or system["system"] not in door["reaches"]:
            raise Stop(f"{T}: the door {b['door']} does not reach {w.outside['who']}")
        if missing := [s for s in door["signals"] if s not in b["answers"]]:
            raise Stop(f"{w.name}: the door may answer {missing[0]}, and nothing says what it means")
        notes = {f["answer"]: f for _, f, _ in w.notes}
        saved = {b["answers"][s] for s in ("mutated", "unchanged")}
        if len(saved) > 1 or set(b["answers"].values()) - saved != notes.keys():
            raise Stop(f"{w.name}: the rules and the bindings do not name the same answers: \"{sorted(set(b['answers'].values()) - saved ^ notes.keys())[0]}\"")
        if [a for a, f in notes.items() if f["so"] == UNSURE] != [b["answers"]["unknown"]]:
            raise Stop(f"{w.name}: exactly the answer that the door calls unknown says that {UNSURE}")
        if not any(f["what"] == f"an entry of {w.outside['who']}" for r in self.d.shared.values() for f in [r.get("never deleted", {"what": None})]):
            raise Stop(f"{T}: {w.outside['who']} only grows, and no rule says that we never delete an entry of it")
        return system, b, door, notes

    def number_outputs(self, w, card, always):
        """The outputs that hold a card of the result. The first and the largest number stay out when the sequence is empty."""
        first = self.d.growth(w)[0]["from"]
        shape = lambda x: {"holds": "list", "of": "number", "required": True} if x == w.worked["what"] else {"holds": "number", "required": always} if x == first or x in self.d.picked else {"holds": "text", "required": True}
        return {snake(x): shape(x) for x in sorted(self.d.cards[card], key=snake)}

    def endings(self, w):
        """Each way in which the sequence ends: its response, its outcome, its words, and whether they depend on the run."""
        out = {w.worked["when"]: (w.sees[0][0], self.done(w), None, False, w.sees[0][1]["card"])}
        for n, f, _ in w.stops:
            if " · " not in n:
                raise Stop(f"{w.name}: {n}: its heading must name the outcome, such as They see · stopped by a loop")
            out[f["when"]] = (n, snake(n.split(" · ", 1)[1]), f["words"], "{" in f["words"], f.get("card"))
        return {x: out[x] for x in self.d.growth(w)[2]}

    def worked_workflow(self, w):
        d, (system, b, door, notes) = self.d, self.log(w)
        ends, works, takes = self.endings(w), self.id("DBCT", w.worked["what"]), self.id("DBCS", w.op)
        f, _, kinds = d.growth(w)
        over = lambda x: kinds[x][0] == "over"
        gives = lambda x: {**({} if not ends[x][4] else self.number_outputs(w, ends[x][4], not over(x))), **({NOTE: {"holds": "text", "required": True}} if ends[x][3] else {})}
        fields = {snake(x): v for x, v in zip(sorted(w.outside["fields"], key=snake), ({**self.number_outputs(w, w.sees[0][1]["card"], True)}[snake(x)] for x in sorted(w.outside["fields"], key=snake)))}
        steps = [{"step": f"check_{w.op}", "check": "platform::PBCS_CONDITION_EVALUATOR", "on": {"passed": None, "refused": {"end": "refused"}}}]
        work = f"work_out_{snake(w.worked['what'])}"
        steps.append({"step": work, "contract": works, "inputs": [{"input": name, "from": "request", "field": name} for _, name, _, _ in self.inputs(w)],
                      "on": {snake(x): None if x == w.worked["when"] else {"end": e[1]} for x, e in ends.items()}})
        steps.append({"step": snake(w.outside["to"]), "contract": takes, "inputs": [{"input": x, "from": work, "field": x} for x in fields], "on": {snake(a): {"end": self.done(w)} for a in dict.fromkeys(b["answers"].values())}})
        for s, after in zip(steps, [*steps[1:], None]):
            s["on"] = self.routes({o: to or after["step"] for o, to in s["on"].items()})
        start, grant = self.starts(w)
        shown = list(dict.fromkeys(k for x in ends for k in gives(x))) + [NOTE]
        body = {"subdomain": self.id("DPSD", self.only_part(w)), "intent": {"operation": w.op, "inputs": {name: shape for _, name, shape, _ in self.inputs(w)}},
                "operation_identity": self.b["workflows"][w.name], "refuses_with": self.refusal(w), "returns": [{"output": k, "to": f"the {k.replace('_', ' ')}"} for k in dict.fromkeys(shown)], "TI": start, "GS": grant, "ST": steps,
                "GD": self.check(w), "TE": [*({"outcome": o, "result_class": "accepted", **({"says": words} if words and not varies else {})} for _, o, words, varies, _ in sorted(ends.values(), key=lambda e: e[1] != self.done(w))), {"outcome": "refused", "result_class": "refused"}],
                "EV": {"event": self.done(w), "meaning": one_line(say(w.name, {"category": "Action", "worked out": w.worked})), "carries": {}}}
        action = [(n, r) for n, r in w.rules.items() if r["category"] == "Action"]
        worked = [(n, r) for n, r in d.shared.items() if {"turns", "grows", "is"} & r.keys() and d.applies(n, w) or r.get("true when", {}).get("word") in {y for kind, y in kinds.values() if kind == "over"}]
        budget = next((y for kind, y in kinds.values() if kind == "budget"), None)
        default = w.entries[budget]["if left out"] if budget else ""
        echoed = lambda a: {**fields, **({NOTE: {"holds": "text", "required": True}} if a in notes else {})}
        return self.artifact("DBWF", "atomic_workflow", w.op, body, w.rules.items()) | self.artifact("DBCT", "transform", w.worked["what"], {
            "CC": {"inputs": {name: {"holds": "text", "required": shape["required"]} for _, name, shape, _ in self.inputs(w)},
                   "outcomes": [{"outcome": snake(x), "failure": False, "outputs": dict(sorted(gives(x).items()))} for x in ends]},
            "BH": {"determinism": "deterministic", "budget": {"default_steps": int(default) if default.isdigit() else 0, "request_may_set": budget is not None, "maximum_steps": "unlimited"}, "uses": "none", "blocks": ["form"]}},
            [*worked, *((n, r) for n, _, r in w.stops)]) | self.artifact("DBCS", "side_effect", w.op, {
                "CC": {"inputs": fields, "outcomes": [{"outcome": snake(a), "failure": a in notes, "outputs": dict(sorted(echoed(a).items()))} for a in dict.fromkeys(b["answers"].values())]},
                "BH": {"effect": {"external": "mutating", "reaches": system["system"], "mode": "append_only", "removed_by": system["removed by"], "unknown": snake(b["answers"]["unknown"])},
                       "determinism": "deterministic", "idempotent": False, "uses": [door["door"]], "blocks": ["write"]}}, [*action, *((n, r) for n, _, r in w.notes)])

    # ---------- the two components

    def worked_crates(self, w):
        """The source of the component that works out the sequence, and of the one that hands the result over."""
        d, (system, b, door, notes) = self.d, self.log(w)
        f, steps, kinds = d.growth(w)
        ends = self.endings(w)
        step = lambda s: "n / 2" if s is None else f"n.saturating_mul({s[0]}).saturating_add({s[1]})"
        tests = {"reaches": lambda n: f"numbers.last() == Some(&{n})", "twice": lambda _: "twice", "budget": lambda _: "numbers.len() as u128 == budget.saturating_add(1)", "over": lambda word: f"next > {d.limit(word)}"}
        budget = next((y for kind, y in kinds.values() if kind == "budget"), None)
        default = lambda e: x if (x := w.entries[e]["if left out"]).isdigit() else ""
        text = lambda words: re.sub(r"\{(.+?)\}", lambda m: "{" + snake(m[1]) + "}", words)
        value = {w.worked["what"]: 'Some(format!("[{list}]"))', f["from"]: "numbers.first().map(u128::to_string)", **{x: f"numbers.iter().{RUST[d.picked[x]['the']]}().map(u128::to_string)" for x in d.picked},
                 **{x: f'Some(format!(r#""{{{snake(x)}}}""#))' for x in w.entries if x != f["from"]}}
        varying = {snake(x): e[2] for x, e in ends.items() if e[3]}
        noted = "match end {\n" + "".join(f'            {json.dumps(x)} => Some(format!(r#""{text(words)}""#)),\n' for x, words in varying.items()) + "            _ => None,\n        }"
        cards = {snake(x): sorted([*({snake(y) for y in d.cards[e[4]]} if e[4] else []), *([NOTE] if e[3] else [])]) for x, e in ends.items()}
        used = {y for c in cards.values() for y in c}
        said = [l for n, r in d.shared.items() if {"turns", "grows"} & r.keys() and d.applies(n, w) for s in say(n, r) for l in s.split("\n")]
        fill = {"COMPONENT": self.id("DBCT", w.worked["what"]), "DOMAIN": self.ns, "SAID": "\n".join(f"//! {l}" for l in said) + "\n", "ALLOC": ALLOC, "EVEN": step(steps["even"]), "ODD": step(steps["odd"]),
                "ENDS": "\n".join(f"        if {tests[kind](y)} {{\n            return ({json.dumps(snake(x))}, numbers);\n        }}" for x, (kind, y) in kinds.items()),
                "ENTRIES": "\n".join(f"    let {snake(e)} = entry(request, {json.dumps(snake(e))}, {json.dumps(default(e))});" for e in w.entries), "FROM": snake(f["from"]),
                "BUDGET": f"whole(&{snake(budget)})" if budget else "u128::MAX", "SHOWN": "\n".join(f"        {json.dumps(x)} => &{json.dumps(c)}," for x, c in cards.items()),
                "VALUES": "\n".join(f"        {json.dumps(snake(x))} => {v}," for x, v in [*value.items(), *([(NOTE, noted)] if varying else [])] if snake(x) in used)}
        fields = sorted(snake(x) for x in w.outside["fields"])
        after = next((x for x in fields if x > NOTE), None)
        before, rest = (f'"{after}":', f'"{after}":') if after else ("}", "}")
        table = ", ".join(f"({json.dumps(s)}, {json.dumps(snake(a))}, {json.dumps(notes[a]['words'] if a in notes else '', ensure_ascii=False)})" for s, a in b["answers"].items())
        over = {"COMPONENT": self.id("DBCS", w.op), "DOMAIN": self.ns, "WHO": w.outside["who"], "DOOR": door["serves"], "COUNT": str(len(b["answers"])), "ENDS": table, "ALLOC": ALLOC,
                "BEFORE": f'r#"{before}"#', "WITH": f'r#"{"" if after else ","}"{NOTE}":"{{note}}"{"," if after else ""}{rest.replace("}", "}}")}"#'}
        return {**self.source(WORKS_OUT, snake(w.worked["what"]), "DBCT", w.worked["what"], fill, self.what_realizes(w, "transform", None, "local", w.worked["what"], "DBCT")),
                **self.source(HANDS_OVER, w.op, "DBCS", w.op, over, self.what_realizes(w, "side_effect", door["door"], system["place"], w.op, "DBCS"))}

    def source(self, text, folder, code, name, fill, realizes):
        for slot, value in fill.items():
            text = text.replace(f"<{slot}>", value)
        at = f"implementation/{folder}"
        return {f"{at}/Cargo.toml": CARGO.format(crate=f"{self.ns}-{folder}".replace("_", "-"), component=self.id(code, name)), f"{at}/rust-toolchain.toml": TOOLCHAIN, f"{at}/src/lib.rs": text,
                f"{at}/REALIZES.json": json.dumps(realizes, indent=1, ensure_ascii=False) + "\n"}

    def what_realizes(self, w, kind, door, place, name, code):
        rules = [(n, r) for n, r in self.d.shared.items() if "grows" in r and self.d.applies(n, w)] if kind == "transform" else [(n, r) for n, r in w.rules.items() if r["category"] == "Action"]
        return {"workflow": self.id("DBWF", w.op), kind: self.id(code, name), **({"door": door} if door else {}), "binding": self.artifact("DERB", "domain_realization_binding", name, {
            "capability": self.id(code, name), "component": {"digest": None}, "basis": {"check": None}, "place": place, "base": None, "per_record": 0, "per_byte": None}, rules)}

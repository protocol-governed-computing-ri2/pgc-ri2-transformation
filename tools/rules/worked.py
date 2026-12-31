"""Write a workflow that has something computed and hands the result to an outside system that only takes it, such as a log.

The rules name what goes in, what comes out and how the computation can end. Somebody writes the computation itself, in Rust, and its source stands
beside the change request. The generator knows nothing of how it works: it writes the shell around it, which reads the entries and says the
result in the words of the rules. The numbers come from the cases, and the engine runs the component, so each case judges the source.
"""
import json
import re

from catalog import ALWAYS, EXCEPT, LARGEST_NUMBER, UNSURE, VALUES, Stop, one_line, say, snake
from outside import CARGO, TOOLCHAIN

NOTE = "note"  # the output with words that depend on the run
RUST = {"number": "u128", "list": "Vec<u128>"}  # a value in the source that somebody writes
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
WORKS_OUT = r'''//! `<COMPONENT>`: generated from the rules of <DOMAIN>. Nobody edits this file. `work.rs` holds the work, which somebody wrote.
//!
<SAID>
mod work;
<ALLOC>
/// How the work ended.
#[derive(Clone, Copy)]
pub enum Ending {
<ENDINGS>
}

/// What the work gives.
pub struct Gives {
<GIVES>
}

/// A number as the platform takes it. It carries none above <LARGEST>.
fn number(n: u128) -> String {
    assert!(n <= <LARGEST>, "the platform carries no number above <LARGEST>");
    n.to_string()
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
    let (ending, gives) = work::work(<PASSED>);
    // the outputs of each ending, in the order of their names
    let (end, shown): (&str, &[&str]) = match ending {
<SHOWN>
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


def told(name, w, f, ending, c):
    """What the computation gives in a case, which the case says in full. The engine finds out whether it is so."""
    said, out = c.get("learns"), {}
    if not isinstance(said, dict):
        raise Stop(f"{name}: it has the {f['word']} worked out, so it says what they learn")
    for x, row in f["gives"].items():
        if x not in said:
            if row["always there"] == ALWAYS or not re.fullmatch(EXCEPT, row["always there"])[1] == ending:
                raise Stop(f"{name}: the machine cannot work out the {x}, so the case must say it")
            continue
        many = VALUES[row["is"]]["holds"] == "list"
        if isinstance(said[x], list) != many or any(not n.isdigit() for n in (said[x] if many else [said[x]])):
            raise Stop(f"{name}: the {x} is {row['is']}, and the case says {said[x]}")
        out[x] = said[x]
    return out


class Worked:
    """The parts of the writer for a workflow that has something computed."""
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

    def card_outputs(self, w, card, ending):
        """The outputs that hold a card of the result, when the computation ends in one way. An entry comes back as they gave it."""
        gives = self.d.values(w)
        shape = lambda x: {**VALUES[gives[x]["is"]], "required": self.d.there(gives[x], ending)} if x in gives else {"holds": "text", "required": True}
        return {snake(x): shape(x) for x in sorted(self.d.cards[card], key=snake)}

    def endings(self, w):
        """Each way in which the computation ends: its response, its outcome, its words, and whether they depend on the run."""
        out = {w.worked["when"]: (w.sees[0][0], self.done(w), None, False, w.sees[0][1]["card"])}
        for n, f, _ in w.stops:
            if " · " not in n:
                raise Stop(f"{w.name}: {n}: its heading must name the outcome, such as They see · stopped by a loop")
            out[f["when"]] = (n, snake(n.split(" · ", 1)[1]), f["words"], "{" in f["words"], f.get("card"))
        return {x: out[x] for x in self.d.computation(w)[0]["ends when"]}

    def worked_workflow(self, w):
        d, (system, b, door, notes) = self.d, self.log(w)
        ends, works, takes = self.endings(w), self.id("DBCT", w.worked["what"]), self.id("DBCS", w.op)
        f, budget = d.computation(w)
        gives = lambda x: {**({} if not ends[x][4] else self.card_outputs(w, ends[x][4], x)), **({NOTE: {"holds": "text", "required": True}} if ends[x][3] else {})}
        fields = {snake(x): v for x, v in zip(sorted(w.outside["fields"], key=snake), (self.card_outputs(w, w.sees[0][1]["card"], w.worked["when"])[snake(x)] for x in sorted(w.outside["fields"], key=snake)))}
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
        default = w.entries[budget]["if left out"] if budget else ""
        echoed = lambda a: {**fields, **({NOTE: {"holds": "text", "required": True}} if a in notes else {})}
        return self.artifact("DBWF", "atomic_workflow", w.op, body, w.rules.items()) | self.artifact("DBCT", "transform", w.worked["what"], {
            "CC": {"inputs": {name: {"holds": "text", "required": shape["required"]} for _, name, shape, _ in self.inputs(w)},
                   "outcomes": [{"outcome": snake(x), "failure": False, "outputs": dict(sorted(gives(x).items()))} for x in ends]},
            "BH": {"determinism": "deterministic", "budget": {"default_steps": int(default) if default.isdigit() else 0, "request_may_set": budget is not None, "maximum_steps": "unlimited"}, "uses": "none", "blocks": ["form"]}},
            [d.computed[f["word"]][1], *((n, r) for n, _, r in w.stops)]) | self.artifact("DBCS", "side_effect", w.op, {
                "CC": {"inputs": fields, "outcomes": [{"outcome": snake(a), "failure": a in notes, "outputs": dict(sorted(echoed(a).items()))} for a in dict.fromkeys(b["answers"].values())]},
                "BH": {"effect": {"external": "mutating", "reaches": system["system"], "mode": "append_only", "removed_by": system["removed by"], "unknown": snake(b["answers"]["unknown"])},
                       "determinism": "deterministic", "idempotent": False, "uses": [door["door"]], "blocks": ["write"]}}, [*action, *((n, r) for n, _, r in w.notes)])

    # ---------- the two components

    def worked_crates(self, w):
        """The shell of the component that somebody wrote, their source beside it, and the component that hands the result over."""
        d, (system, b, door, notes) = self.d, self.log(w)
        f, _ = d.computation(w)
        ends, gives, what = self.endings(w), f["gives"], snake(f["word"])
        default = lambda e: x if (x := w.entries[e]["if left out"]).isdigit() else ""
        text = lambda words: re.sub(r"\{(.+?)\}", lambda m: "{" + snake(m[1]) + "}", words)
        way = lambda x: "Ending::" + "".join(p[0].upper() + p[1:] for p in snake(x).split("_"))
        rust = lambda row: RUST[VALUES[row["is"]]["holds"]] if row["always there"] == ALWAYS else f"Option<{RUST[VALUES[row['is']]['holds']]}>"
        list_of = lambda v: f'format!("[{{}}]", {v}.iter().map(|n| number(*n)).collect::<Vec<_>>().join(","))'

        def value(x, row):
            many, always, at = VALUES[row["is"]]["holds"] == "list", row["always there"] == ALWAYS, f"gives.{snake(x)}"
            return f"Some({list_of(at) if many else f'number({at})'})" if always else f"{at}.as_ref().map(|v| {list_of('v')})" if many else f"{at}.map(number)"
        values = {**{snake(x): f'Some(format!(r#""{{{snake(x)}}}""#))' for x in w.entries}, **{snake(x): value(x, row) for x, row in gives.items()}}
        varying = {x: e[2] for x, e in ends.items() if e[3]}
        noted = "match ending {\n" + "".join(f'            {way(x)} => Some(format!(r#""{text(words)}""#)),\n' for x, words in varying.items()) + "            _ => None,\n        }"
        cards = {x: sorted([*({snake(y) for y in d.cards[e[4]]} if e[4] else []), *([NOTE] if e[3] else [])]) for x, e in ends.items()}
        used = {y for c in cards.values() for y in c}
        said = [l for s in say(*d.computed[f["word"]][1]) for l in s.split("\n")]
        fill = {"COMPONENT": self.id("DBCT", f["word"]), "DOMAIN": self.ns, "SAID": "\n".join(f"//! {l}" for l in said) + "\n", "ALLOC": ALLOC, "LARGEST": str(LARGEST_NUMBER),
                "ENDINGS": "\n".join(f"    /// {x}\n    {way(x).split('::')[1]}," for x in ends),
                "GIVES": "\n".join(f"    pub {snake(x)}: {rust(row)}," for x, row in gives.items()),
                "ENTRIES": "\n".join(f"    let {snake(e)} = entry(request, {json.dumps(snake(e))}, {json.dumps(default(e))});" for e in w.entries), "PASSED": ", ".join(f"whole(&{snake(e)})" for e in f["from"]),
                "SHOWN": "\n".join(f"        {way(x)} => ({json.dumps(snake(x))}, &{json.dumps(c)})," for x, c in cards.items()),
                "VALUES": "\n".join(f"        {json.dumps(x)} => {v}," for x, v in [*values.items(), *([(NOTE, noted)] if varying else [])] if x in used)}
        fields = sorted(snake(x) for x in w.outside["fields"])
        after = next((x for x in fields if x > NOTE), None)
        before, rest = (f'"{after}":', f'"{after}":') if after else ("}", "}")
        table = ", ".join(f"({json.dumps(s)}, {json.dumps(snake(a))}, {json.dumps(notes[a]['words'] if a in notes else '', ensure_ascii=False)})" for s, a in b["answers"].items())
        over = {"COMPONENT": self.id("DBCS", w.op), "DOMAIN": self.ns, "WHO": w.outside["who"], "DOOR": door["serves"], "COUNT": str(len(b["answers"])), "ENDS": table, "ALLOC": ALLOC,
                "BEFORE": f'r#"{before}"#', "WITH": f'r#"{"" if after else ","}"{NOTE}":"{{note}}"{"," if after else ""}{rest.replace("}", "}}")}"#'}
        return {f"implementation/{what}/src/work.rs": d.change.written[what], **self.source(WORKS_OUT, what, "DBCT", w.worked["what"], fill, self.what_realizes(w, "transform", None, "local", w.worked["what"], "DBCT")),
                **self.source(HANDS_OVER, w.op, "DBCS", w.op, over, self.what_realizes(w, "side_effect", door["door"], system["place"], w.op, "DBCS"))}

    def source(self, text, folder, code, name, fill, realizes):
        for slot, value in fill.items():
            text = text.replace(f"<{slot}>", value)
        at = f"implementation/{folder}"
        return {f"{at}/Cargo.toml": CARGO.format(crate=f"{self.ns}-{folder}".replace("_", "-"), component=self.id(code, name)), f"{at}/rust-toolchain.toml": TOOLCHAIN, f"{at}/src/lib.rs": text,
                f"{at}/REALIZES.json": json.dumps(realizes, indent=1, ensure_ascii=False) + "\n"}

    def what_realizes(self, w, kind, door, place, name, code):
        rules = [self.d.computed[w.worked["what"]][1]] if kind == "transform" else [(n, r) for n, r in w.rules.items() if r["category"] == "Action"]
        return {"workflow": self.id("DBWF", w.op), kind: self.id(code, name), **({"door": door} if door else {}), "binding": self.artifact("DERB", "domain_realization_binding", name, {
            "capability": self.id(code, name), "component": {"digest": None}, "basis": {"check": None}, "place": place, "base": None, "per_record": 0, "per_byte": None}, rules)}

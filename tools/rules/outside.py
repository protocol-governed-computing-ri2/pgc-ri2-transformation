"""Write a workflow whose work an outside system does, such as a mail server.

The rules name the outside system, what it is asked to do and what each of its answers means. The bindings name the platform's door to it
and the door's word for each answer. The door itself, as the platform declares it, says what it takes and what it gives, so this file
stops at a rule that the door cannot carry out.

The work is done by a component, one core WebAssembly module, that only passes the request to the door and names the answer. So the
generator writes its source too, `implementation/<workflow>/`, with the input sets that check it. They come from the workflow's cases.
"""
import json

import ledger
import roles
from catalog import NEWEST_FIRST, SO, THE_WORDS, UNSURE, Stop, asked_of, one_line, say, snake

OUTSIDE = "mutate_external", "observe_external"
TOOLCHAIN = '[toolchain]\nchannel = "1.100.0"\ntargets = ["wasm32-unknown-unknown"]\n'
CARGO = """[package]
name = "{crate}"
version = "0.1.0"
edition = "2024"
description = "{component}, as a core WebAssembly module (D22, Architecture §15)"
publish = false

[lib]
crate-type = ["cdylib"]

[dependencies]

[profile.release]
opt-level = "s"
lto = true
codegen-units = 1
panic = "abort"
strip = true

[workspace]
"""
SOURCE = r'''//! `<COMPONENT>`: generated from the rules of <DOMAIN>. Nobody edits it.
//!
//! It reaches <WHO> only through `pgc.<DOOR>`, the platform's door.

#[link(wasm_import_module = "pgc")]
unsafe extern "C" {
    /// The platform's door to the outside system.
    fn <DOOR>(at: u32, len: u32) -> <RESULT>;
}

/// What the workflow asks the outside system.
const ASKS: &str = "<ASKS>";

/// Each answer of the door, and the outcome it ends with.
const ENDS: [(&str, &str); <COUNT>] = [<ENDS>];

#[unsafe(no_mangle)]
pub extern "C" fn alloc(len: u32) -> u32 {
    let mut buf = Vec::<u8>::with_capacity(len as usize);
    let ptr = buf.as_mut_ptr();
    std::mem::forget(buf);
    ptr as u32
}

fn ends(answer: &str) -> &'static str {
    ENDS.iter().find(|(a, _)| *a == answer).map(|(_, o)| *o).unwrap_or_else(|| panic!("the door answered `{answer}`, and no rule says what it means"))
}

#[unsafe(no_mangle)]
pub extern "C" fn run(ptr: u32, len: u32) -> u64 {
    let request = unsafe { std::slice::from_raw_parts(ptr as *const u8, len as usize) };
    let request = std::str::from_utf8(request).expect("the request is UTF-8");
    assert!(request.starts_with('{') && request.ends_with('}'), "the request is one JSON object");
    // "asks" sorts before "request", so the query stays canonical
    let query = format!(r#"{{"asks":"{ASKS}","request":{request}}}"#);
    let reply = <BODY>;
    let (at, n) = (reply.as_ptr() as u64, reply.len() as u64);
    std::mem::forget(reply);
    (at << 32) | n
}
'''
BODY = {"observe_external": r'''{
        let packed = unsafe { observe_external(query.as_ptr() as u32, query.len() as u32) };
        let answer = unsafe { std::slice::from_raw_parts((packed >> 32) as *const u8, (packed & 0xffff_ffff) as usize) };
        let answer = std::str::from_utf8(answer).expect("the answer is UTF-8");
        let rest = answer.strip_prefix(r#"{"outcome":""#).expect("the answer names its outcome first");
        let (word, rest) = rest.split_once('"').expect("the outcome closes");
        let outputs = rest.strip_prefix(r#","outputs":"#).and_then(|o| o.strip_suffix('}')).expect("the answer carries its outputs");
        let outputs = if word == "answered" { outputs } else { "{}" };
        format!(r#"{{"outcome":"{}","outputs":{outputs}}}"#, ends(word)).into_bytes()
    }''', "mutate_external": r'''{
        let status = unsafe { mutate_external(query.as_ptr() as u32, query.len() as u32) };
        let word = ["mutated", "not_mutated", "unknown", "unchanged"].get(status as usize).expect("the door gives a known status");
        format!(r#"{{"outcome":"{}","outputs":{{}}}}"#, ends(word)).into_bytes()
    }'''}


def platform(platforms, name):
    """What a platform says that a domain rests on: its profile, who proposes a domain's change, who accepts a domain's authority, how it knows people, its doors, and what stands in
    for an outside system when a case runs."""
    registry = platforms / "platforms" / name / "registry"
    read = lambda at, code: ledger.read_yaml((registry / at / f"{code}_{name.upper()}.yaml").read_text().split("\n", 1)[1])  # below the line that says who wrote it
    profile = read("platform-policy/PLATFORM_PROFILE", "PPNP")
    return {"profile": profile["envelope"]["identity"], "proposer": profile["declaration"]["proposers"]["domain"][0],
            "accepts a domain": roles.acceptor(platforms / "registry", "platform::PPAU_DOMAINS"),
            "identifies_by": read("platform-binding/BOUNDARY", "PEIB")["declaration"]["identifies_by"], "doors": doors(registry),
            "stand_ins": {x["stands_in_for"]: x for p in sorted((registry.parent / "verification/stand_ins").glob("*.json")) for x in [json.loads(p.read_text())]}}


def doors(registry):
    """Each door of the platform by its identity, and each thing that a door lets a domain ask: its request, its outputs, and the door."""
    out = {}
    for path in sorted((registry / "platform-behavior/DOOR").glob("PBCS_*.md")):
        artifact = ledger.read_yaml(path.read_text().split("```yaml\n")[1].split("```")[0])
        door = artifact["declaration"]
        out[artifact["envelope"]["identity"]] = {"door": artifact["envelope"]["identity"], "serves": door.get("serves"), "signals": [o["outcome"] for o in door["outcomes"]], "reaches": door.get("reaches", [])}
        for ask in door.get("asks") or []:
            out[ask["ask"]] = {**ask, "door": artifact["envelope"]["identity"], "serves": door["serves"], "signals": [o["outcome"] for o in door["outcomes"]], "reaches": door["reaches"]}
    return out


class Outside:
    """The parts of the writer for a workflow whose work an outside system does."""
    def carries(self, w):
        """What the bindings and the platform's door say about the work of a workflow. It stops where they and the rules disagree."""
        b, system, T = self.bound("asks", w.name), self.bound("outside", w.outside["who"]), f"{w.name}: Then, all or nothing"
        if b["asks"] not in self.doors:
            raise Stop(f"{T}: no door of the platform lets a domain ask to {b['asks']}")
        door, rule = self.doors[b["asks"]], self.d.reached[w.outside["who"]]
        if door["serves"] not in OUTSIDE or system["system"] not in door["reaches"]:
            raise Stop(f"{T}: the door for {b['asks']} does not reach {w.outside['who']}")
        if rule.get("wait") != system["waits"]:
            raise Stop(f"{w.outside['who']}: the rules wait {rule.get('wait', 'for no time')} for an answer, and the platform waits {system['waits']}")
        means = {w.event: "accepted", **{f["answer"]: SO[f["so"]] for _, f, _ in w.told}}
        if odd := sorted(set(b["answers"].values()) ^ means.keys()):
            raise Stop(f'{w.name}: the rules and the bindings do not name the same answers: "{odd[0]}"')
        if missing := [s for s in door["signals"] if s not in b["answers"] and not (s == "unchanged" and not door["repeats_safely"])]:
            raise Stop(f"{w.name}: the door may answer {missing[0]}, and nothing says what it means")
        unsure = [f["answer"] for _, f, _ in w.told if f["so"] == UNSURE]
        if door["serves"] == "mutate_external" and unsure != [b["answers"].get("unknown")] or door["serves"] == "observe_external" and unsure:
            raise Stop(f'{w.name}: exactly the answer that the door calls unknown says that {UNSURE}')
        return b, system, door, means

    def stand_in(self, w):
        """What stands in for the outside system of a workflow: what it holds, how each thing is named, and what a run may change."""
        system = self.bound("outside", w.outside["who"])["system"]
        if system not in self.platform["stand_ins"]:
            raise Stop(f"{w.name}: nothing stands in for {system}, so no case can run")
        return self.platform["stand_ins"][system]

    def wire(self, name):
        """The platform's name for a field that the outside system shows."""
        return self.b.get("names", {}).get(name) or snake(name)

    def shows(self, w, door, system):
        """What the workflow gives whoever asked, held against what the door gives."""
        outputs = {k: {x: v for x, v in shape.items() if x != "fields"} for k, shape in (door["outputs"] or {}).items()}
        if not w.sees:
            if outputs:
                raise Stop(f"{w.name}: the outside system shows something, and no rule says what they see")
            return {}
        n, f, _ = w.sees[0]
        card, lists = {self.wire(x) for x in self.d.cards[f["card"]]}, [k for k, v in outputs.items() if v["holds"] == "list"]
        given = door["outputs"][lists[0]]["fields"].keys() if lists else outputs.keys()
        if card != given or bool(lists) != ("of each" in f):
            raise Stop(f"{w.name}: {n}: the {f['card']} and what the outside system shows differ in {', '.join(sorted(card ^ given)) or 'whether it is a list'}")
        if lists:
            if self.d.limits[f["of each"]] != system["lists at most"] or f.get("order") != NEWEST_FIRST:
                raise Stop(f"{w.name}: {n}: the outside system lists at most {system['lists at most']}, {NEWEST_FIRST}, and the rules say something else")
            if {"more"} & outputs.keys() and "and whether" not in f:
                raise Stop(f"{w.name}: {n}: the outside system also says whether there are more, and no line says so")
        return outputs

    def passes(self, w, door):
        """Each input of the component: where it comes from, and whether it is always there."""
        b, out = self.bound("asks", w.name), {}
        gives = {x: snake(asked_of(f["service"])[0]) for _, f, _ in w.needs for x in f["gives"]}
        for x in w.outside.get("fields", []):
            for name in ("subject", "text") if x == THE_WORDS else (x,):
                at = b.get("takes", {}).get(name) or snake(name)
                out[at] = {"input": at, "from": f"ask_{gives[name]}" if name in gives else "request", "field": snake(name)}, name in gives or x == THE_WORDS or w.entries[name]["if left out"] == "we refuse"
        for name in w.outside.get("fields", []):
            at = b.get("takes", {}).get(name) or snake(name)
            values = (door["request"].get(at) or {}).get("values")
            if values and name in w.entries and sorted(self.d.words.get(w.entries[name]["is"].split(" ", 1)[-1], ("", {}))[1].get("values", [])) != sorted(values):
                raise Stop(f"{w.name}: the outside system takes {', '.join(values)} as the {name}, and the rules allow something else")
        if odd := out.keys() ^ {k for k, x in door["request"].items() if x["required"] or k in out}:
            raise Stop(f"{w.name}: Then, all or nothing: the outside system takes no {sorted(odd)[0]}, or needs one")
        return out

    def outside_workflow(self, w):
        b, system, door, means = self.carries(w)
        outputs, passes = self.shows(w, door, system), self.passes(w, door)
        effect, steps, ends = self.id("DBCS", w.op), [], [{"outcome": self.done(w), "result_class": "accepted", **({"says": w.says[0][1]["words"]} if w.says else {})}]
        if self.checks[w.op]:
            steps.append({"step": f"check_{w.op}", "check": "platform::PBCS_CONDITION_EVALUATOR", "on": {"passed": None, "refused": "refused"}})
        for n, f, r in w.needs:
            service, member = asked_of(f["service"])
            lost = self.missing(n)
            steps.append({"step": f"ask_{snake(service)}", "ask": f"{member}::DBSC_{snake(service).upper()}",
                          "inputs": [{"input": snake(x), "from": "request", "field": snake(x)} for x in f["fields"]], "gives": {snake(x): {"holds": "text", "required": True} for x in f["gives"]},
                          "on": {snake(f["answer"]): None, **{snake(o): lost for o in self.bound("needs", f["service"])["other answers"]}, "no_reply": lost}})
        steps.append({"step": w.op, "contract": effect, "inputs": [x for x, _ in passes.values()], "on": {snake(o): snake(o) for o in dict.fromkeys(b["answers"].values())}})
        for s, after in zip(steps, [*steps[1:], None]):
            s["on"] = self.routes({o: {"end": to} if to else after["step"] for o, to in s["on"].items()})
        ends += [{"outcome": snake(f["answer"]), "result_class": means[f["answer"]], "says": f["words"]} for _, f, _ in w.told]
        ends += [{"outcome": self.missing(n), "result_class": "unavailable", "says": r["otherwise"]} for n, _, r in w.needs]
        start, grant = self.starts(w)
        shown = [{"output": k, "to": f"the {k.replace('_', ' ')}"} for k in outputs]
        body = {"subdomain": self.id("DPSD", self.only_part(w)), "intent": {"operation": w.op, "inputs": {name: shape for _, name, shape, _ in self.inputs(w)}},
                "operation_identity": self.b["workflows"][w.name], "refuses_with": self.refusal(w), **({"returns": shown} if shown else {}), "TI": start, "GS": grant, "ST": steps,
                **({"GD": self.check(w)} if self.checks[w.op] else {}), "TE": [*ends, {"outcome": "refused", "result_class": "refused"}],
                "EV": {"event": self.done(w), "meaning": one_line(say(w.name, {"category": "Action", "asked": w.outside})), "carries": {}}}
        did = [{"outcome": snake(o), "failure": c != "accepted", "outputs": outputs if o == w.event else {}} for o, c in means.items()]
        changes = door["serves"] == "mutate_external"
        action = [(n, r) for n, r in w.rules.items() if r["category"] == "Action"]
        return self.artifact("DBWF", "atomic_workflow", w.op, body, w.rules.items()) | self.contracts(w, body) | self.artifact("DBCS", "side_effect", w.op, {
            "CC": {"inputs": {k: {"holds": "text", "required": always} for k, (_, always) in passes.items()}, "outcomes": did},
            "BH": {"effect": {"asks": b["asks"], "external": "mutating" if changes else "observing", "reaches": system["system"], **({"unknown": snake(b["answers"]["unknown"])} if changes else {})},
                   "determinism": {"captures": ["outside"]}, "idempotent": door["repeats_safely"], "uses": [door["door"]], "blocks": [door["blocks"]]}}, [*action, *((n, r) for n, _, r in w.told)])

    def missing(self, heading):
        """The outcome when another domain does not give what a run needs."""
        return f"no_{snake(heading.split(' · ')[1])}"

    def only_part(self, w):
        if len(self.d.subdomains) != 1:
            raise Stop(f"{w.name}: it keeps no record, so the domain must have one subdomain")
        return next(iter(self.d.subdomains))

    # ---------- the component

    def crate(self, w):
        """The source of the component that does the work."""
        b, _, door, _ = self.carries(w)
        table = ", ".join(f'("{s}", "{snake(a)}")' for s, a in b["answers"].items())
        text = SOURCE
        for slot, value in {"COMPONENT": self.id("DBCS", w.op), "DOMAIN": self.ns, "WHO": w.outside["who"], "DOOR": door["serves"], "RESULT": "u64" if door["serves"] == "observe_external" else "u32",
                            "ASKS": b["asks"], "COUNT": str(len(b["answers"])), "ENDS": table, "BODY": BODY[door["serves"]]}.items():
            text = text.replace(f"<{slot}>", value)
        at = f"implementation/{w.op}"
        return {f"{at}/Cargo.toml": CARGO.format(crate=f"{self.ns}-{w.op}".replace("_", "-"), component=self.id("DBCS", w.op)), f"{at}/rust-toolchain.toml": TOOLCHAIN, f"{at}/src/lib.rs": text,
                f"{at}/REALIZES.json": json.dumps(self.realizes(w, door), indent=1, ensure_ascii=False) + "\n"}

    def realizes(self, w, door):
        """What the component realizes, and the binding that `realize.py` completes once the component has passed its check."""
        (name, binding), = self.artifact("DERB", "domain_realization_binding", w.op, {
            "capability": self.id("DBCS", w.op), "component": {"digest": None}, "basis": {"check": None}, "place": self.bound("outside", w.outside["who"])["place"], "base": None, "per_record": 0,
            "per_byte": None}, [(n, r) for n, r in w.rules.items() if r["category"] == "Action"]).items()
        return {"workflow": self.id("DBWF", w.op), "side_effect": self.id("DBCS", w.op), "door": door["door"], "binding": {name: binding}}


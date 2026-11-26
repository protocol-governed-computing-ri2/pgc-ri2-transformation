"""Generate a domain's side effects as Rust crates, one per operation of O-1.

    python3 -I tools/generator/generate_modules.py <template> <ledger> <decisions> <implementation>

It checks the ledger first (tools/ledger/ledger.py) and writes nothing unless the ledger checks clean.
The ledger must answer template V1 or later, with states (C-1). For each operation it writes
<implementation>/<operation>/: `Cargo.toml`, `rust-toolchain.toml` and `src/lib.rs`. Each crate builds
one core WebAssembly module for the operation's side effect, `<ns>::DBCS_<OPERATION>`.

The module reaches the domain's records only through the one function it imports,
`pgc.store_records`, the platform's door (Architecture §15). The platform writes each record's owner
and the account's identity field, so no module names the caller. The module does what O-1 says:

| O-1 `does` | The module |
|---|---|
| `create`, of the account | creates the account. A later call reaches the same account |
| `create`, of an owned state | refuses a value another record of the account already holds in a field unique within the account, then creates the record |
| `read` | reads the record the input names, and gives its fields |
| `query` | lists the account's records of the state the operation names, each with the records it links to |
| `query`, of the request record (C-5) | lists the account's own entries of the request log, newest first |
| `change`, to a final state | ends every link the intent's `affects` names, then removes the record |
| `change`, within a state | refuses a value another record already holds in a unique field, then updates the fields the inputs name |
| `change`, of a link | adds the link, or ends it, as the `affects` entry says |

**An operation that reaches an outside system (C-6)** gets a module that reaches it only through
the platform's door: `pgc.observe_external` for a question (`list`, `open`), `pgc.mutate_external`
for a change (`mark`, `send`). It hands the door `{"asks": ..., "request": <its request>}` and ends
in the operation outcome C-6 names for the door's answer. A question's answer carries its outputs
through unchanged.

The same ledger always gives the same bytes. Nobody edits what it writes. Uses only the Python
standard library.
"""

from __future__ import annotations

import io
import re
import sys
from contextlib import redirect_stdout
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent.parent / role) for role in ("ledger", "generator", "checker", "tests")]
import ledger  # noqa: E402
from model_view import link_change  # noqa: E402

TOOLCHAIN = """[toolchain]
channel = "1.100.0"
targets = ["wasm32-unknown-unknown"]
"""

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

# What every store side effect shares: the interface, canonical JSON, and the door.
COMMON = r'''
use std::collections::BTreeMap;

#[link(wasm_import_module = "pgc")]
unsafe extern "C" {
    /// Hand one store command to the platform's store module. Gives the reply's address in the
    /// high 32 bits, its length in the low.
    fn store_records(at: u32, len: u32) -> u64;
}

/// A JSON value as the store speaks it: text, true or false, lists and mappings.
#[derive(Clone, PartialEq)]
enum J {
    B(bool),
    S(String),
    L(Vec<J>),
    M(BTreeMap<String, J>),
}

impl J {
    fn get(&self, k: &str) -> &J {
        match self {
            J::M(m) => m.get(k).unwrap_or_else(|| panic!("the value holds no `{k}`")),
            _ => panic!("the value is not a mapping"),
        }
    }
    fn s(&self) -> &str {
        match self {
            J::S(s) => s,
            _ => panic!("the value is not text"),
        }
    }
    fn l(&self) -> &[J] {
        match self {
            J::L(l) => l,
            _ => panic!("the value is not a list"),
        }
    }
    /// The canonical form: keys sorted, no space (SPECIFICATION.md §1).
    fn write(&self, out: &mut String) {
        match self {
            J::B(b) => out.push_str(if *b { "true" } else { "false" }),
            J::S(s) => {
                out.push('"');
                for c in s.chars() {
                    match c {
                        '"' => out.push_str("\\\""),
                        '\\' => out.push_str("\\\\"),
                        '\u{08}' => out.push_str("\\b"),
                        '\u{0c}' => out.push_str("\\f"),
                        '\n' => out.push_str("\\n"),
                        '\r' => out.push_str("\\r"),
                        '\t' => out.push_str("\\t"),
                        c if (c as u32) < 0x20 => out.push_str(&format!("\\u{:04x}", c as u32)),
                        c => out.push(c),
                    }
                }
                out.push('"');
            }
            J::L(l) => {
                out.push('[');
                for (n, x) in l.iter().enumerate() {
                    if n > 0 {
                        out.push(',');
                    }
                    x.write(out);
                }
                out.push(']');
            }
            J::M(m) => {
                out.push('{');
                for (n, (k, x)) in m.iter().enumerate() {
                    if n > 0 {
                        out.push(',');
                    }
                    J::S(k.clone()).write(out);
                    out.push(':');
                    x.write(out);
                }
                out.push('}');
            }
        }
    }
}

fn t(s: &str) -> J {
    J::S(s.to_string())
}

fn m(pairs: &[(&str, J)]) -> J {
    J::M(pairs.iter().map(|(k, v)| (k.to_string(), v.clone())).collect())
}

/// Read one JSON value. A malformed value stops the module.
fn parse(b: &[u8]) -> J {
    let mut i = 0;
    let v = value(b, &mut i);
    assert_eq!(i, b.len(), "the value holds more than one value");
    v
}

fn value(b: &[u8], i: &mut usize) -> J {
    match b.get(*i) {
        Some(b'{') => {
            *i += 1;
            let mut out = BTreeMap::new();
            if b.get(*i) == Some(&b'}') {
                *i += 1;
                return J::M(out);
            }
            loop {
                let k = text(b, i);
                assert_eq!(b.get(*i), Some(&b':'), "a key without a value");
                *i += 1;
                out.insert(k, value(b, i));
                match b.get(*i) {
                    Some(b',') => *i += 1,
                    Some(b'}') => {
                        *i += 1;
                        return J::M(out);
                    }
                    _ => panic!("a mapping that does not close"),
                }
            }
        }
        Some(b'[') => {
            *i += 1;
            let mut out = Vec::new();
            if b.get(*i) == Some(&b']') {
                *i += 1;
                return J::L(out);
            }
            loop {
                out.push(value(b, i));
                match b.get(*i) {
                    Some(b',') => *i += 1,
                    Some(b']') => {
                        *i += 1;
                        return J::L(out);
                    }
                    _ => panic!("a list that does not close"),
                }
            }
        }
        Some(b'"') => J::S(text(b, i)),
        Some(b't') if b[*i..].starts_with(b"true") => {
            *i += 4;
            J::B(true)
        }
        Some(b'f') if b[*i..].starts_with(b"false") => {
            *i += 5;
            J::B(false)
        }
        _ => panic!("a value the store never gives"),
    }
}

fn text(b: &[u8], i: &mut usize) -> String {
    assert_eq!(b.get(*i), Some(&b'"'), "expected text");
    *i += 1;
    let mut out = String::new();
    loop {
        let rest = std::str::from_utf8(&b[*i..]).expect("UTF-8");
        let c = rest.chars().next().expect("text that does not close");
        *i += c.len_utf8();
        match c {
            '"' => return out,
            '\\' => {
                let e = b[*i];
                *i += 1;
                out.push(match e {
                    b'"' => '"',
                    b'\\' => '\\',
                    b'/' => '/',
                    b'b' => '\u{08}',
                    b'f' => '\u{0c}',
                    b'n' => '\n',
                    b'r' => '\r',
                    b't' => '\t',
                    b'u' => {
                        let hex = std::str::from_utf8(&b[*i..*i + 4]).expect("a \\u escape");
                        *i += 4;
                        char::from_u32(u32::from_str_radix(hex, 16).expect("a \\u escape")).expect("a \\u escape")
                    }
                    _ => panic!("a bad escape"),
                });
            }
            c => out.push(c),
        }
    }
}

/// Send one command through the platform's door, and read its reply.
fn call(command: J) -> J {
    let mut bytes = String::new();
    command.write(&mut bytes);
    let answer = unsafe { store_records(bytes.as_ptr() as u32, bytes.len() as u32) };
    let reply = unsafe { std::slice::from_raw_parts((answer >> 32) as *const u8, (answer & 0xffff_ffff) as usize) };
    parse(reply)
}

#[allow(dead_code)]
fn outcome(reply: &J) -> &str {
    reply.get("outcome").s()
}

/// Every record of `kind` the caller reaches whose fields hold `wanted`.
fn list(kind: &str, wanted: J) -> Vec<J> {
    call(m(&[("op", t("list")), ("type", t(kind)), ("where", wanted)])).get("outputs").get("records").l().to_vec()
}

/// True when another record of `kind` than `except` holds `value` in `field`.
#[allow(dead_code)]
fn taken(kind: &str, field: &str, value: &J, except: &str) -> bool {
    list(kind, m(&[(field, value.clone())])).iter().any(|row| row.get("id").s() != except)
}

#[unsafe(no_mangle)]
pub extern "C" fn alloc(len: u32) -> u32 {
    let mut buf = Vec::<u8>::with_capacity(len as usize);
    let ptr = buf.as_mut_ptr();
    std::mem::forget(buf);
    ptr as u32
}

#[unsafe(no_mangle)]
pub extern "C" fn run(ptr: u32, len: u32) -> u64 {
    let request = parse(unsafe { std::slice::from_raw_parts(ptr as *const u8, len as usize) });
    let (outcome, outputs) = act(&request);
    let mut reply = String::new();
    m(&[("outcome", t(outcome)), ("outputs", outputs)]).write(&mut reply);
    let reply = reply.into_bytes();
    let (at, n) = (reply.as_ptr() as u64, reply.len() as u64);
    std::mem::forget(reply);
    (at << 32) | n
}
'''


def refuse(what: str):
    raise SystemExit(f"refused: {what}")


def word(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", re.sub(r"^the ", "", str(s).lower())).strip("_")


def rs(s: str) -> str:
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def fields_of(req_fields: list[str]) -> str:
    return "m(&[" + ", ".join(f'({rs(f)}, req.get({rs(f)}).clone())' for f in req_fields) + "])"


def unexpected(_: str) -> str:
    return 'o => panic!("the store replied {o}"),'


def body(op: dict, states: dict, links: dict, account: str | None, logs: set) -> str:
    """The Rust function `act` for one operation."""
    does, name = op["does"], op["operation"]
    acts = [o for o in op["outcomes"] if o != "refused"]
    ok = [word(o) for o in acts if not o.startswith(("refused", "no change"))]
    if len(ok) != 1:
        refuse(f"O-1 {name}: one outcome must say the operation did what it does, and {acts} give {len(ok)}")
    done = ok[0]
    nochange = [word(o) for o in acts if o.startswith("no change")]
    inputs = [word(k) for k in (op.get("inputs") or {})]
    affects = op.get("affects") or {}

    def state_named(text: str) -> str:
        if text in states:
            return text
        # a phrase such as "the contacts the caller's account owns" names the owned state it lists
        hits = [s for s in states if s != account and re.search(rf"\b{re.escape(s)}s?\b", text)]
        if len(hits) != 1:
            refuse(f"O-1 {name}: {text!r} names {len(hits)} states C-1 declares, and must name one")
        return hits[0]

    def unique_checks(t: str, except_id: str) -> str:
        out = []
        for f, d in states[t]["fields"].items():
            if d.get("unique_within") != "account" or word(f) not in inputs:
                continue
            refusal = [word(o) for o in acts if o.startswith("refused") and f in o]
            if len(refusal) != 1:
                refuse(f"O-1 {name}: {f} is unique within the account, and no one outcome refuses a value already used")
            out.append(f"    if taken({rs(word(t))}, {rs(word(f))}, req.get({rs(word(f))}), {except_id}) {{\n"
                       f"        return ({rs(refusal[0])}, m(&[]));\n    }}")
        return "\n".join(out)

    def own_fields(t: str) -> list[str]:
        owner = word(states[t].get("object_owner") or "")
        return [word(f) for f in states[t]["fields"] if word(f) != owner]

    if does == "create":
        t = state_named(op["thing"])
        if t == account:
            return f"""fn act(_req: &J) -> (&'static str, J) {{
    match outcome(&call(m(&[("op", t("create")), ("record", m(&[])), ("type", t({rs(word(t))}))]))) {{
        "created" | "exists" => ({rs(done)}, m(&[])),
        {unexpected('o')}
    }}
}}"""
        writes = [f for f in own_fields(t) if f in inputs]
        return f"""fn act(req: &J) -> (&'static str, J) {{
{unique_checks(t, '""')}
    let reply = call(m(&[("op", t("create")), ("record", {fields_of(writes)}), ("type", t({rs(word(t))}))]));
    match outcome(&reply) {{
        "created" => ({rs(done)}, m(&[("id", reply.get("outputs").get("id").clone())])),
        {unexpected('o')}
    }}
}}"""

    if does == "read":
        t = state_named(op["thing"])
        shown = ", ".join(f'({rs(f)}, record.get({rs(f)}).clone())' for f in own_fields(t))
        return f"""fn act(req: &J) -> (&'static str, J) {{
    let reply = call(m(&[("id", req.get({rs(word(t))}).clone()), ("op", t("read")), ("type", t({rs(word(t))}))]));
    match outcome(&reply) {{
        "found" => {{
            let record = reply.get("outputs").get("record");
            ({rs(done)}, m(&[{shown}]))
        }}
        {unexpected('o')}
    }}
}}"""

    if does == "query" and op["thing"] in logs:
        return f"""fn act(_req: &J) -> (&'static str, J) {{
    let reply = call(m(&[("op", t("log"))]));
    match outcome(&reply) {{
        "listed" => ({rs(done)}, m(&[("records", reply.get("outputs").get("records").clone())])),
        {unexpected('o')}
    }}
}}"""

    if does == "query":
        t = state_named(op["thing"])
        shown = [f'({rs(f)}, record.get({rs(f)}).clone())' for f in own_fields(t)]
        joins = []
        for link_name, lk in sorted(links.items()):
            if t not in (lk["from"], lk["to"]):
                continue
            lw = word(link_name)
            other = lk["to"] if lk["from"] == t else lk["from"]
            label = [word(f) for f, d in states[other]["fields"].items() if d.get("unique_within") == "account"]
            if len(label) != 1:
                refuse(f"C-1 {other}: one field must be unique within the account, to show it in a list")
            joins.append(f"""        let {lw}: Vec<J> = list({rs(lw)}, m(&[({rs(word(t))}, t(id))])).iter().map(|link| {{
            let other = call(m(&[("id", link.get("record").get({rs(word(other))}).clone()), ("op", t("read")), ("type", t({rs(word(other))}))]));
            other.get("outputs").get("record").get({rs(label[0])}).clone()
        }}).collect();""")
            shown.append(f'({rs(lw)}, J::L({lw}))')
        joined = "\n".join(joins)
        return f"""fn act(_req: &J) -> (&'static str, J) {{
    let mut rows = Vec::new();
    for row in list({rs(word(t))}, m(&[])) {{
        let id = row.get("id").s();
        let record = row.get("record");
{joined}
        rows.push(m(&[("id", t(id)), {", ".join(shown)}]));
    }}
    ({rs(done)}, m(&[("records", J::L(rows))]))
}}"""

    if does == "change":
        if len(affects) != 1 and not any(a in states for a in affects):
            refuse(f"O-1 {name}: a change affects one state, or one link")
        if op["thing"] in links:
            lw, lk = word(op["thing"]), links[op["thing"]]
            change = (affects.get(op["thing"]) or {}).get("change", "")
            if len(nochange) != 1:
                refuse(f"O-1 {name}: a change to a link needs one outcome that says nothing changed")
            ends = f'format!("{{}}/{{}}", req.get({rs(word(lk["from"]))}).s(), req.get({rs(word(lk["to"]))}).s())'
            if not link_change(change):
                refuse(f"O-1 {name}: a change to a link must say it adds or ends a link, not {change!r}")
            if link_change(change) == "adds":
                return f"""fn act(req: &J) -> (&'static str, J) {{
    let record = m(&[({rs(word(lk["from"]))}, req.get({rs(word(lk["from"]))}).clone()), ({rs(word(lk["to"]))}, req.get({rs(word(lk["to"]))}).clone())]);
    match outcome(&call(m(&[("id", t(&{ends})), ("op", t("create")), ("record", record), ("type", t({rs(lw)}))]))) {{
        "created" => ({rs(done)}, m(&[])),
        "exists" => ({rs(nochange[0])}, m(&[])),
        {unexpected('o')}
    }}
}}"""
            else:
                return f"""fn act(req: &J) -> (&'static str, J) {{
    match outcome(&call(m(&[("id", t(&{ends})), ("op", t("remove")), ("type", t({rs(lw)}))]))) {{
        "removed" => ({rs(done)}, m(&[])),
        "not_found" => ({rs(nochange[0])}, m(&[])),
        {unexpected('o')}
    }}
}}"""
        t = state_named(op["thing"])
        a = affects.get(t) or {}
        if a.get("to") in (states[t]["lifecycle"].get("final") or []):
            ends = []
            for other, c in affects.items():
                if other == t:
                    continue
                if other not in links or t not in (links[other]["from"], links[other]["to"]):
                    refuse(f"O-1 {name}: removing {t} affects {other!r}, which is no link of {t}")
                ends.append(f"""    for link in list({rs(word(other))}, m(&[({rs(word(t))}, req.get({rs(word(t))}).clone())])) {{
        match outcome(&call(m(&[("id", link.get("id").clone()), ("op", t("remove")), ("type", t({rs(word(other))}))]))) {{
            "removed" => {{}}
            {unexpected('o')}
        }}
    }}""")
            return f"""fn act(req: &J) -> (&'static str, J) {{
{chr(10).join(ends)}
    match outcome(&call(m(&[("id", req.get({rs(word(t))}).clone()), ("op", t("remove")), ("type", t({rs(word(t))}))]))) {{
        "removed" => ({rs(done)}, m(&[])),
        {unexpected('o')}
    }}
}}"""
        writes = [f for f in own_fields(t) if f in inputs]
        return f"""fn act(req: &J) -> (&'static str, J) {{
{unique_checks(t, f'req.get({rs(word(t))}).s()')}
    let reply = call(m(&[("id", req.get({rs(word(t))}).clone()), ("op", t("update")), ("record", {fields_of(writes)}), ("type", t({rs(word(t))}))]));
    match outcome(&reply) {{
        "updated" => ({rs(done)}, m(&[])),
        {unexpected('o')}
    }}
}}"""
    refuse(f"O-1 {name}: does {does!r}, which no store side effect does")


MAIL = r'''
#[link(wasm_import_module = "pgc")]
unsafe extern "C" {
    /// The platform's door to the outside system (C-6).
    fn DOOR(at: u32, len: u32) -> RESULT;
}

/// What the operation asks the outside system.
const ASKS: &str = "ASKED";

/// Each answer of the door, and the operation outcome it ends with (C-6).
const ENDS: [(&str, &str); N] = [TABLE];

#[unsafe(no_mangle)]
pub extern "C" fn alloc(len: u32) -> u32 {
    let mut buf = Vec::<u8>::with_capacity(len as usize);
    let ptr = buf.as_mut_ptr();
    std::mem::forget(buf);
    ptr as u32
}

fn ends(answer: &str) -> &'static str {
    ENDS.iter().find(|(a, _)| *a == answer).map(|(_, o)| *o).unwrap_or_else(|| panic!("the door answered `{answer}`, which C-6 does not name"))
}

#[unsafe(no_mangle)]
pub extern "C" fn run(ptr: u32, len: u32) -> u64 {
    let request = unsafe { std::slice::from_raw_parts(ptr as *const u8, len as usize) };
    let request = std::str::from_utf8(request).expect("the request is UTF-8");
    assert!(request.starts_with('{') && request.ends_with('}'), "the request is one JSON object");
    // "asks" sorts before "request", so the query stays canonical
    let query = format!(r#"{{"asks":"{ASKS}","request":{request}}}"#);
    let reply = BODY;
    let (at, n) = (reply.as_ptr() as u64, reply.len() as u64);
    std::mem::forget(reply);
    (at << 32) | n
}
'''

OBSERVE = r'''{
        let packed = unsafe { observe_external(query.as_ptr() as u32, query.len() as u32) };
        let answer = unsafe { std::slice::from_raw_parts((packed >> 32) as *const u8, (packed & 0xffff_ffff) as usize) };
        let answer = std::str::from_utf8(answer).expect("the answer is UTF-8");
        let rest = answer.strip_prefix(r#"{"outcome":""#).expect("the answer names its outcome first");
        let (word, rest) = rest.split_once('"').expect("the outcome closes");
        let outputs = rest.strip_prefix(r#","outputs":"#).and_then(|o| o.strip_suffix('}')).expect("the answer carries its outputs");
        let outputs = if word == "answered" { outputs } else { "{}" };
        format!(r#"{{"outcome":"{}","outputs":{outputs}}}"#, ends(word)).into_bytes()
    }'''

MUTATE = r'''{
        let status = unsafe { mutate_external(query.as_ptr() as u32, query.len() as u32) };
        let word = ["mutated", "not_mutated", "unknown", "unchanged"].get(status as usize).expect("the door gives a known status");
        format!(r#"{{"outcome":"{}","outputs":{{}}}}"#, ends(word)).into_bytes()
    }'''


def mail_module(o6: dict) -> str:
    """The Rust body of a side effect that reaches an outside system through the platform's door."""
    observing = ledger.ASKS[o6["asks"]] == "observing"
    table = ", ".join(f'("{w}", "{word(o)}")' for w, o in o6["answers"].items())
    return (MAIL.replace("DOOR", "observe_external" if observing else "mutate_external")
            .replace("RESULT", "u64" if observing else "u32").replace("ASKED", o6["asks"])
            .replace("[(&str, &str); N]", f"[(&str, &str); {len(o6['answers'])}]").replace("[TABLE]", f"[{table}]")
            .replace("BODY", OBSERVE if observing else MUTATE))


def main(template: Path, led: Path, dec: Path, implementation: Path) -> int:
    out = io.StringIO()
    with redirect_stdout(out):
        status = ledger.check(template, led, dec)
    if status != 0:
        print(out.getvalue(), end="")
        refuse("the ledger does not check clean")
    qs = ledger.questions(led)
    if "C-4" not in qs:
        refuse("the ledger answers a template that asks no C-4; it needs template V1 or later")
    a = {qid: ledger.read_yaml(v["raw"]) if v["raw"] is not None else None for qid, v in qs.items()}
    ns = ledger.header(led)["identity"].split("::")[0]
    states = {st["state"]: st for st in a["C-1"] or []}
    outside = {i["operation"]: i for i in a.get("C-6") or []}
    if not states and not outside:
        refuse("C-1 declares no state and C-6 no outside system, so no operation has a side effect to generate")
    links = {lk["link"]: lk for lk in a["C-4"] or []}
    owners = {st["object_owner"] for st in states.values() if st.get("object_owner")}
    account = next(iter(owners)) if len(owners) == 1 else None
    logs = {r["record"] for r in a.get("C-5") or []}
    written = 0
    for op in a["O-1"]:
        opw = word(op["operation"])
        component = f"{ns}::DBCS_{opw.upper()}"
        if op["operation"] in outside:
            o6 = outside[op["operation"]]
            door = "observe_external" if ledger.ASKS[o6["asks"]] == "observing" else "mutate_external"
            lib = (f"//! `{component}`: the side effect of `{op['operation']}` (ledger O-1, C-6), generated by\n"
                   f"//! tools/generator/generate_modules.py. Nobody edits it.\n//!\n"
                   f"//! It reaches {o6['reaches']} only through `pgc.{door}`, the platform's door.\n"
                   + mail_module(o6))
        else:
            lib = (f"//! `{component}`: the side effect of `{op['operation']}` (ledger O-1), generated by\n"
                   f"//! tools/generator/generate_modules.py. Nobody edits it.\n//!\n"
                   f"//! It reaches the domain's records only through `pgc.store_records`, the platform's door.\n"
                   + COMMON + "\n" + body(op, states, links, account, logs) + "\n")
        crate = implementation / opw
        for path, text in ((crate / "Cargo.toml", CARGO.format(crate=f"{word(ns)}-{opw}".replace("_", "-"), component=component)),
                           (crate / "rust-toolchain.toml", TOOLCHAIN), (crate / "src" / "lib.rs", lib)):
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text)
        written += 1
        print(f"wrote {crate}")
    print(f"{written} modules")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 5:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(*map(Path, sys.argv[1:])))

"""Generate a domain's side effects as Rust crates, one per operation of O-1.

    python3 -I tools/lanes/ledger_to_components.py <template> <ledger> <decisions> <implementation> <inspect> <baseline>

It checks the ledger first (tools/ledger/check_ledger.py) and writes nothing unless the ledger checks clean.
The ledger must answer template V1 or later, with states (C-1). For each operation it writes
<implementation>/<operation>/: `Cargo.toml`, `rust-toolchain.toml` and `src/lib.rs`. Each crate builds
one core WebAssembly module for the operation's side effect, `<ns>::DBCS_<OPERATION>`.

The component reaches the domain's records only through the one function it imports,
`pgc.store_records`, the platform's door (Architecture §15). The platform writes each record's owner
and the account's identity field, so no component names the caller. The component does what O-1 says:

| O-1 `does` | The component |
|---|---|
| `create`, of the account | creates the account. A later call reaches the same account |
| `create`, of an owned state | refuses a value another record of the account already holds in a field unique within the account, then creates the record |
| `read` | reads the record the input names, and gives its fields |
| `query` | lists the account's records of the state the operation names, each with the records it links to |
| `query`, of the request record (C-5) | lists the account's own entries of the request log, newest first |
| `change`, to a final state | ends every link the intent's `affects` names, then removes the record. A record that keeps its lifecycle in a field stays instead, and the field holds the final state |
| `change`, within a state | refuses a value another record already holds in a unique field, then updates the fields the inputs name |
| `change`, of a link | adds the link, or ends it, as the `affects` entry says |

**An operation that works out a value first** (O-1 `works_out`, C-2) hands its component that value
beside the operation's inputs, and the component writes it like any input. A developer writes the
computation's own component, and the ledger declares it. **A create that finds a record** checks that
the record is in a state `in` lists, and refuses a one to one link the record already has.

**An operation that reaches an outside system (C-6)** gets a component that reaches it only through
the platform's door. The door is the one platform side effect of <baseline> whose `asks` declares
what the operation asks, and the component imports what that door `serves`. It hands the door `{"asks": ..., "request": <its request>}` and ends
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

sys.path[:0] = [str(Path(__file__).resolve().parent.parent / role) for role in ("ledger", "lanes", "proposal", "evidence", "lib", "tests")]
import ledger  # noqa: E402
from baseline import Baseline  # noqa: E402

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
        // decode only the next character, so reading text stays linear in its length
        let lead = *b.get(*i).expect("text that does not close");
        let width = if lead < 0x80 { 1 } else if lead >= 0xf0 { 4 } else if lead >= 0xe0 { 3 } else { 2 };
        let c = std::str::from_utf8(&b[*i..*i + width]).expect("UTF-8").chars().next().expect("a character");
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


# What a component adds when its operation finds records, compares identities or filters a query.
# Only such components hold it, so a component that does none of these keeps its bytes.
GIVEN = r'''
/// A created record: each field and value, and each field of an optional input only when the request
/// holds that input. A request always holds every input, since the runtime fills an empty one; a
/// component check's input set holds only what it names.
fn given(pairs: &[(&str, Option<J>)]) -> J {
    J::M(pairs.iter().filter_map(|(k, v)| v.clone().map(|v| (k.to_string(), v))).collect())
}

/// The request's value for an optional input, when it holds one.
fn held_input(req: &J, k: &str) -> Option<J> {
    match req {
        J::M(m) => m.get(k).cloned(),
        _ => panic!("the value is not a mapping"),
    }
}
'''

LOOKUP = r'''
/// The value as compared ignoring case and repeated spaces: trimmed, each run of spaces one space,
/// in lower case.
#[allow(dead_code)]
fn same(v: &str) -> String {
    v.split_whitespace().collect::<Vec<_>>().join(" ").to_lowercase()
}

/// The text a record holds in `field`, or "" when it holds none.
#[allow(dead_code)]
fn field<'a>(record: &'a J, key: &str) -> &'a str {
    match record {
        J::M(m) => m.get(key).map(J::s).unwrap_or(""),
        _ => panic!("the record is not a mapping"),
    }
}

/// The record of `kind` the identifier names, or none.
#[allow(dead_code)]
fn found(kind: &str, id: &J) -> Option<J> {
    let reply = call(m(&[("id", id.clone()), ("op", t("read")), ("type", t(kind))]));
    match outcome(&reply) {
        "found" => Some(reply.get("outputs").get("record").clone()),
        "not_found" => None,
        o => panic!("the store replied {o}"),
    }
}

/// Create one record of `kind`, and give the identifier the store assigns.
#[allow(dead_code)]
fn create(kind: &str, record: J) -> String {
    let reply = call(m(&[("op", t("create")), ("record", record), ("type", t(kind))]));
    match outcome(&reply) {
        "created" => reply.get("outputs").get("id").s().to_string(),
        o => panic!("the store replied {o}"),
    }
}

/// Add one link of `kind` between two records, each given as its type and identifier.
#[allow(dead_code)]
fn link(kind: &str, from: (&str, &str), to: (&str, &str)) {
    let id = format!("{}/{}", from.1, to.1);
    let record = m(&[(from.0, t(from.1)), (to.0, t(to.1))]);
    match outcome(&call(m(&[("id", t(&id)), ("op", t("create")), ("record", record), ("type", t(kind))]))) {
        "created" => {}
        o => panic!("the store replied {o}"),
    }
}

/// True when a record of `kind` other than `except` holds the request's values in every field of
/// `keys`, compared ignoring case and repeated spaces when `loose`, and exactly otherwise.
#[allow(dead_code)]
fn held(kind: &str, keys: &[&str], req: &J, except: &str, loose: bool) -> bool {
    list(kind, m(&[])).iter().any(|row| {
        row.get("id").s() != except
            && keys.iter().all(|k| {
                let (a, b) = (field(row.get("record"), k), req.get(k).s());
                if loose { same(a) == same(b) } else { a == b }
            })
    })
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


def lifecycle_field(st: dict) -> str | None:
    """The field that keeps a record's lifecycle state (C-1 role lifecycle), if the state keeps one."""
    kept = [word(f) for f, d in (st.get("fields") or {}).items() if isinstance(d, dict) and d.get("role") == "lifecycle"]
    if len(kept) > 1:
        refuse(f"C-1 {st['state']}: one field at most keeps the lifecycle state, and {kept} do")
    return kept[0] if kept else None


def rich(op: dict, states: dict) -> bool:
    """True when the operation finds records, reports an identity already held, filters, shows
    links, creates several records, or acts on a state that keeps its lifecycle in a field. Only
    such an operation takes the new paths below, so every other component keeps its bytes."""
    affects = op.get("affects") or {}
    created = [x for x, a in affects.items() if x in states and (a or {}).get("from") is None]
    thing = states.get(op.get("thing"))
    return bool(op.get("finds") or op.get("filters") or op.get("shows") or len(created) > 1
                or any(v in states for v in (op.get("refuses") or {}).values())
                or (thing is not None and lifecycle_field(thing))
                or any((a or {}).get("erases") for a in affects.values() if isinstance(a, dict)))


def body(op: dict, states: dict, links: dict, account: str | None, logs: set, computed: list[str] = ()) -> str:
    """The Rust function `act` for one operation. `computed` names the values the operation's
    computation (O-1 `works_out`) hands the component beside the operation's inputs."""
    does, name = op["does"], op["operation"]
    acts = [o for o in op["outcomes"] if o != "refused"]
    ok = [word(o) for o in acts if not o.startswith(("refused", "no change"))]
    if len(ok) != 1:
        refuse(f"O-1 {name}: one outcome must say the operation did what it does, and {acts} give {len(ok)}")
    done = ok[0]
    nochange = [word(o) for o in acts if o.startswith("no change")]
    inputs = [word(k) for k in (op.get("inputs") or {})] + list(computed)
    affects = op.get("affects") or {}

    def state_named(text: str) -> str:
        if text not in states:
            refuse(f"O-1 {name}: its thing {text!r} is no state C-1 declares")
        return text

    def unique_checks(t: str, except_id: str) -> str:
        out = []
        for f, d in states[t]["fields"].items():
            if d.get("unique_within") not in ("account", "the service") or word(f) not in inputs:
                continue
            refusal = [word(o) for o, field in (op.get("refuses") or {}).items() if field == f]
            if len(refusal) != 1:
                refuse(f"O-1 {name}: {f} is unique within {d['unique_within']}, and `refuses` names no one outcome that reports it")
            out.append(f"    if taken({rs(word(t))}, {rs(word(f))}, req.get({rs(word(f))}), {except_id}) {{\n"
                       f"        return ({rs(refusal[0])}, m(&[]));\n    }}")
        return "\n".join(out)

    def own_fields(t: str) -> list[str]:
        owner = word(states[t].get("object_owner") or "")
        return [word(f) for f in states[t]["fields"] if word(f) != owner]

    if rich(op, states):
        return rich_body(op, states, links, done, inputs, affects, state_named, unique_checks, own_fields)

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
        record = fields_of(writes)
        sets = ((affects.get(op["thing"]) or {}).get("sets") or {})
        if sets:  # the fixed values the created record takes (D51)
            record = record[:-2] + (", " if writes else "") + ", ".join(f'({rs(word(k))}, t({rs(str(v))}))' for k, v in sets.items()) + "])"
        return f"""fn act(req: &J) -> (&'static str, J) {{
{unique_checks(t, '""')}
    let reply = call(m(&[("op", t("create")), ("record", {record}), ("type", t({rs(word(t))}))]));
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
            change = (affects.get(op["thing"]) or {}).get("link", "")
            if len(nochange) != 1:
                refuse(f"O-1 {name}: a change to a link needs one outcome that says nothing changed")
            ends = f'format!("{{}}/{{}}", req.get({rs(word(lk["from"]))}).s(), req.get({rs(word(lk["to"]))}).s())'
            if change not in ("adds", "ends"):
                refuse(f"O-1 {name}: a change to a link must say `link: adds` or `link: ends`, not {change!r}")
            if change == "adds":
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


def rich_body(op, states, links, done, inputs, affects, state_named, unique_checks, own_fields) -> str:
    def fixed(st: str) -> list[str]:
        # the fixed values a created record takes, from O-1 `affects` `sets` (D51)
        return [f'({rs(word(k))}, t({rs(str(v))}))' for k, v in ((affects.get(st) or {}).get("sets") or {}).items()]

    """`act` for an operation that uses the fields only a richer domain needs (see `rich`)."""
    does, name, finds = op["does"], op["operation"], op.get("finds") or {}
    optional = {word(k) for k, v in (op.get("inputs") or {}).items() if isinstance(v, dict) and not v.get("required")}
    t = state_named(op["thing"])
    head = "#[allow(unused_variables)]\nfn act(req: &J) -> (&'static str, J) {"

    def finds_checks() -> list[str]:
        out = []
        for given, f in finds.items():
            st = state_named(given)
            out.append(f"    let Some(found_{word(st)}) = found({rs(word(st))}, req.get({rs(word(given))})) else {{\n"
                       f"        return ({rs(word(f['missing']))}, m(&[]));\n    }};")
            if "out_of_state" in f:
                lf = lifecycle_field(states[st]) or refuse(f"O-1 {name}: {st} is found out of state, and C-1 keeps its state in no field")
                # a record the operation changes must be in its `from` state; one it only reads, in a
                # state `in` lists
                test = (f"![{', '.join(rs(word(x)) for x in f['in'])}].contains(&field(&found_{word(st)}, {rs(lf)}))" if "in" in f
                        else f"field(&found_{word(st)}, {rs(lf)}) != {rs(word(affects[given]['from']))}")
                out.append(f"    if {test} {{\n"
                           f"        return ({rs(word(f['out_of_state']))}, m(&[]));\n    }}")
        return out

    def identity_checks(except_id: str) -> list[str]:
        out = []
        for outcome_, target in (op.get("refuses") or {}).items():
            if target in links:
                # a one to one link the found record already has
                held_by = [e for e in (links[target]["from"], links[target]["to"]) if e in finds]
                if len(held_by) != 1:
                    refuse(f"O-1 {name}: {target!r} is refused when already held, and the operation finds neither or both of its ends")
                out.append(f"    if !list({rs(word(target))}, m(&[({rs(word(held_by[0]))}, req.get({rs(word(held_by[0]))}).clone())])).is_empty() {{\n"
                           f"        return ({rs(word(outcome_))}, m(&[]));\n    }}")
                continue
            # a field of the thing is reported by unique_checks, even when it shares its name with a state
            if target not in states or target in (states[t]["fields"] if t in states else {}):
                continue
            keys = ", ".join(rs(word(k)) for k in states[target]["identity"])
            loose = "false" if states[target].get("same_when", "exactly") == "exactly" else "true"
            exc = except_id if target == t else '""'
            out.append(f"    if held({rs(word(target))}, &[{keys}], req, {exc}, {loose}) {{\n"
                       f"        return ({rs(word(outcome_))}, m(&[]));\n    }}")
        return out

    def record_of(st: str, to: str | None) -> str:
        own = [f for f in own_fields(st) if f in inputs]
        lf = lifecycle_field(states[st])
        if not any(f in optional for f in own):
            pairs = [f'({rs(f)}, req.get({rs(f)}).clone())' for f in own]
            if lf and to is not None:
                pairs.append(f'({rs(lf)}, t({rs(word(to))}))')
            pairs += fixed(st)
            return "m(&[" + ", ".join(pairs) + "])"
        # a field of an optional input joins only when the request holds it (`GIVEN`)
        pairs = [f'({rs(f)}, held_input(req, {rs(f)}))' if f in optional else f'({rs(f)}, Some(req.get({rs(f)}).clone()))' for f in own]
        if lf and to is not None:
            pairs.append(f'({rs(lf)}, Some(t({rs(word(to))})))')
        pairs += [f"({p[1:p.index(',')]}, Some({p[p.index(',') + 2:-1]}))" for p in fixed(st)]
        return "given(&[" + ", ".join(pairs) + "])"

    def shown(st: str, record: str) -> list[str]:
        return [f'({rs(f)}, t(field(&{record}, {rs(f)})))' for f in own_fields(st)]

    if does == "create":
        created = [x for x, a in affects.items() if x in states and (a or {}).get("from") is None]
        if t not in created:
            refuse(f"O-1 {name}: a create must create its thing {t!r}")
        lines = finds_checks() + identity_checks('""') + [u for u in [unique_checks(t, '""')] if u]
        for st in created:
            lines.append(f"    let id_{word(st)} = create({rs(word(st))}, {record_of(st, affects[st].get('to'))});")
        for lk, a in affects.items():
            if lk not in links:
                continue
            if (a or {}).get("link") != "adds":
                refuse(f"O-1 {name}: a create only adds links, and {lk!r} says {(a or {}).get('link')!r}")
            ends = []
            for end in (links[lk]["from"], links[lk]["to"]):
                if end in created:
                    ends.append(f"({rs(word(end))}, id_{word(end)}.as_str())")
                elif end in finds:
                    ends.append(f"({rs(word(end))}, req.get({rs(word(end))}).s())")
                else:
                    refuse(f"O-1 {name}: the link {lk!r} joins {end!r}, which the operation neither creates nor finds")
            lines.append(f"    link({rs(word(lk))}, {ends[0]}, {ends[1]});")
        outputs = [f'("id", t(&id_{word(t)}))'] + [f'({rs(word(st))}, t(&id_{word(st)}))' for st in created if st != t]
        return head + "\n" + "\n".join(lines) + f"\n    ({rs(done)}, m(&[{', '.join(outputs)}]))\n}}"

    if does == "read":
        if t not in finds:
            refuse(f"O-1 {name}: a read that shows links finds its thing {t!r}")
        lines = finds_checks()
        fields = shown(t, f"found_{word(t)}")
        for lk in op.get("shows") or []:
            other = links[lk]["to"] if links[lk]["from"] == t else links[lk]["from"]
            lines.append(f"""    let {word(lk)}: Vec<J> = list({rs(word(lk))}, m(&[({rs(word(t))}, req.get({rs(word(t))}).clone())])).iter().map(|row| {{
        let id = row.get("record").get({rs(word(other))});
        let other = found({rs(word(other))}, id).expect("a link joins two records that exist");
        m(&[("id", id.clone()), {", ".join(shown(other, "other"))}])
    }}).collect();""")
            fields.append(f'({rs(word(lk))}, J::L({word(lk)}))')
        return head + "\n" + "\n".join(lines) + f"\n    ({rs(done)}, m(&[{', '.join(fields)}]))\n}}"

    if does == "query":
        f = op.get("filters") or refuse(f"O-1 {name}: a query of {t!r} names its filters")
        match = [(word(i), word(fl)) for i, fl in (f.get("match") or {}).items()]
        pairs = ", ".join(f"({rs(i)}, {rs(fl)})" for i, fl in match)
        loose = f.get("same_when", "exactly") != "exactly"
        lf = lifecycle_field(states[t])
        kept = ", ".join(rs(word(x)) for x in f.get("states") or [])
        if kept and not lf:
            refuse(f"O-1 {name}: the query lists some states of {t!r}, and C-1 keeps its state in no field")
        compare = "same(field(record, fl)) == same(v)" if loose else "field(record, fl) == v"
        none = ("    if wanted.iter().all(|(i, _)| req.get(i).s().trim().is_empty()) {\n"
                f"        return ({rs(done)}, m(&[(\"records\", J::L(vec![]))]));\n    }}\n"
                if f.get("when_none_given") == "lists nothing" else "")
        state_test = (f"        if ![{kept}].contains(&field(record, {rs(lf)})) {{\n            continue;\n        }}\n" if kept else "")
        return (head + f"\n    let wanted = [{pairs}];\n" + none
                + f"    let mut rows = Vec::new();\n    for row in list({rs(word(t))}, m(&[])) {{\n        let record = row.get(\"record\");\n"
                + state_test
                + f"        if !wanted.iter().all(|(i, fl)| {{\n            let v = req.get(i).s();\n            v.trim().is_empty() || {compare}\n        }}) {{\n            continue;\n        }}\n"
                + f"        rows.push(m(&[(\"id\", row.get(\"id\").clone()), {', '.join(shown(t, '*record'))}]));\n    }}\n"
                + f"    ({rs(done)}, m(&[(\"records\", J::L(rows))]))\n}}")

    if does == "change":
        # a record that keeps its lifecycle in a field stays when it reaches a final state: the field
        # holds that state from then on
        a = affects.get(t) or refuse(f"O-1 {name}: a change of {t!r} says in `affects` how {t!r} changes")
        lines = finds_checks() + identity_checks(f'req.get({rs(word(t))}).s()') + [u for u in [unique_checks(t, f'req.get({rs(word(t))}).s()')] if u]
        to = a.get("to") if a.get("from") != a.get("to") else None
        erases = [word(f) for f in a.get("erases") or []]
        lines.append(f"""    let reply = call(m(&[("id", req.get({rs(word(t))}).clone()), ("op", t("update")), ("record", {record_of(t, to)}), ("type", t({rs(word(t))}))]));
    match outcome(&reply) {{
        "updated" => {"{}" if erases else f"({rs(done)}, m(&[]))"},
        {unexpected('o')}
    }}""" + ("" if not erases else f"""
    // the fields the change erases leave the record (O-1 `erases`)
    let erased = call(m(&[("fields", J::L(vec![{", ".join(f"t({rs(f)})" for f in erases)}])), ("id", req.get({rs(word(t))}).clone()), ("op", t("erase")), ("type", t({rs(word(t))}))]));
    match outcome(&erased) {{
        "erased" => ({rs(done)}, m(&[])),
        {unexpected('o')}
    }}"""))
        return head + "\n" + "\n".join(lines) + "\n}"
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


def mail_module(o6: dict, serves: str) -> str:
    """The Rust body of a side effect that reaches an outside system through the platform's door."""
    observing = serves == "observe_external"
    table = ", ".join(f'("{w}", "{word(o)}")' for w, o in o6["answers"].items())
    return (MAIL.replace("DOOR", "observe_external" if observing else "mutate_external")
            .replace("RESULT", "u64" if observing else "u32").replace("ASKED", o6["asks"])
            .replace("[(&str, &str); N]", f"[(&str, &str); {len(o6['answers'])}]").replace("[TABLE]", f"[{table}]")
            .replace("BODY", OBSERVE if observing else MUTATE))


def main(template: Path, led: Path, dec: Path, implementation: Path, inspect: Path, snapshot: Path) -> int:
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
    links = {lk["link"]: lk for lk in a["C-4"] or []}
    owners = {st["object_owner"] for st in states.values() if st.get("object_owner")}
    account = next(iter(owners)) if len(owners) == 1 else None
    logs = {r["record"] for r in a.get("C-5") or []}
    comps = {c["by"]: c for c in a.get("C-2") or []}
    written = 0
    for op in a["O-1"]:
        # an operation that only keeps records needs no component: it reaches its records through
        # the platform's eight state workflows (design 3b, D104)
        if op["operation"] not in outside and not op.get("works_out"):
            continue
        opw = word(op["operation"])
        component = f"{ns}::DBCS_{opw.upper()}"
        if op["operation"] in outside:
            o6 = outside[op["operation"]]
            door = Baseline(inspect, snapshot).door(o6["asks"])[0]["serves"]
            lib = (f"//! `{component}`: the side effect of `{op['operation']}` (ledger O-1, C-6), generated by\n"
                   f"//! tools/lanes/ledger_to_components.py. Nobody edits it.\n//!\n"
                   f"//! It reaches {o6['reaches']} only through `pgc.{door}`, the platform's door.\n"
                   + mail_module(o6, door))
        else:
            lib = (f"//! `{component}`: the side effect of `{op['operation']}` (ledger O-1), generated by\n"
                   f"//! tools/lanes/ledger_to_components.py. Nobody edits it.\n//!\n"
                   f"//! It reaches the domain's records only through `pgc.store_records`, the platform's door.\n"
                   + COMMON + (LOOKUP if rich(op, states) else ""))
            acts = body(op, states, links, account, logs, [word(v) for v in comps[op["works_out"]]["value"]] if op.get("works_out") else [])
            lib += (GIVEN if "given(&[" in acts else "") + "\n" + acts + "\n"
        crate = implementation / opw
        for path, text in ((crate / "Cargo.toml", CARGO.format(crate=f"{word(ns)}-{opw}".replace("_", "-"), component=component)),
                           (crate / "rust-toolchain.toml", TOOLCHAIN), (crate / "src" / "lib.rs", lib)):
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text)
        written += 1
        print(f"wrote {crate}")
    print(f"{written} components")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 7:
        print(__doc__)
        sys.exit(2)
    sys.exit(ledger.guarded("tools/lanes/ledger_to_components.py", main, *map(Path, sys.argv[1:])))

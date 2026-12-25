"""Generate a domain's side effects as Rust crates, one per operation that reaches an outside system.

    python3 -I tools/lanes/ledger_to_components.py <template> <ledger> <decisions> <implementation> <inspect> <baseline>

It checks the ledger first (tools/ledger/check_ledger.py) and writes nothing unless the ledger checks clean.
The ledger must answer template V1 or later. For each operation of O-1 that C-6 says reaches an outside
system, it writes <implementation>/<operation>/: `Cargo.toml`, `rust-toolchain.toml` and `src/lib.rs`.
Each crate builds one core WebAssembly module for the operation's side effect, `<ns>::DBCS_<OPERATION>`.

**Every other operation needs no component.** It reaches its records only through the platform's
eight state operations (design 3b, D104), and a computation's own component is the developer's to
write, under the ledger's declaration (C-2).

**The component reaches the outside system only through the platform's door.** The door is the one
door of <baseline> whose `asks` declares what the operation asks, and the component imports what that
door `serves`. It hands the door `{"asks": ..., "request": <its request>}` and ends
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
def refuse(what: str):
    raise SystemExit(f"refused: {what}")


def word(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", re.sub(r"^the ", "", str(s).lower())).strip("_")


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
        status = ledger.check(template, led, dec, complete=True)
    if status != 0:
        print(out.getvalue(), end="")
        refuse("the ledger does not check clean")
    qs = ledger.questions(led)
    if "C-4" not in qs:
        refuse("the ledger answers a template that asks no C-4; it needs template V1 or later")
    a = {qid: ledger.read_yaml(v["raw"]) if v["raw"] is not None else None for qid, v in qs.items()}
    ns = ledger.header(led)["identity"].split("::")[0]
    outside = {i["operation"]: i for i in a.get("C-6") or []}
    written = 0
    for op in a["O-1"]:
        # every other operation reaches its records only through the platform's eight state
        # workflows, so it needs no component (design 3b, D104)
        if op["operation"] not in outside:
            continue
        opw = word(op["operation"])
        component = f"{ns}::DBCS_{opw.upper()}"
        o6 = outside[op["operation"]]
        door = Baseline(inspect, snapshot).door(o6["asks"])[1]["serves"]
        lib = (f"//! `{component}`: the side effect of `{op['operation']}` (ledger O-1, C-6), generated by\n"
               f"//! tools/lanes/ledger_to_components.py. Nobody edits it.\n//!\n"
               f"//! It reaches {o6['reaches']} only through `pgc.{door}`, the platform's door.\n"
               + mail_module(o6, door))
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

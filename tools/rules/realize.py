"""Build each component of a domain, check it, and write what realizes it.

`realize` runs between the seal of a domain's behavior and the seal of its binding: the check reads the sealed declaration, and the
binding names the component and the check that it passed.
"""
import fcntl
import hashlib
import json
import os
import re
import subprocess
import tempfile
from pathlib import Path

import ledger
import writer as layout

FUEL = "1000000000"
CACHE = Path(tempfile.gettempdir()) / f"pgc-ri2-components-{os.getuid()}"


class Unfit(Exception):
    """A component that does not build, or that its check refuses."""


def call(argv, cwd, env=None):
    r = subprocess.run([str(a) for a in argv], cwd=cwd, capture_output=True, text=True, env={**os.environ, **(env or {})})
    if r.returncode:
        raise Unfit((r.stdout + r.stderr).strip())
    return r.stdout


def compiled(crate):
    """A crate as one WebAssembly module. The same source gives the same bytes on every machine, so a source builds once."""
    sources = [crate / "Cargo.toml", crate / "rust-toolchain.toml", *sorted((crate / "src").glob("*.rs"))]
    at = CACHE / hashlib.sha256(b"\0".join(p.read_bytes() for p in sources)).hexdigest()
    at.mkdir(parents=True, exist_ok=True)
    with open(at / "lock", "w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        if not (at / "module.wasm").exists():
            for p in sources:
                (at / p.relative_to(crate)).parent.mkdir(exist_ok=True)
                (at / p.relative_to(crate)).write_bytes(p.read_bytes())
            root = call(["rustc", "--print", "sysroot"], at).strip()
            commit = re.search(r"^commit-hash: (\S+)", call(["rustc", "-vV"], at), re.M)[1]
            call(["cargo", "build", "-q", "--target", "wasm32-unknown-unknown", "--release"], at, {
                "CARGO_TARGET_DIR": str(at / "target"), "CARGO_TARGET_WASM32_UNKNOWN_UNKNOWN_RUSTFLAGS": f"--remap-path-prefix={root}/lib/rustlib/src/rust=/rustc/{commit}"})
            name = re.search(r'^name = "([^"]+)"', sources[0].read_text(), re.M)[1].replace("-", "_")
            (at / "part.wasm").write_bytes((at / f"target/wasm32-unknown-unknown/release/{name}.wasm").read_bytes())
            (at / "part.wasm").rename(at / "module.wasm")
    return at / "module.wasm"


def costs(runs):
    """The fuel that a binding earns its run from: the steepest rise for one more byte, and the dearest run that the check measured."""
    longer = [(r, m) for r in runs for m in r.get("scaled") or []]
    per_byte = max([0, *(-(-(m["fuel"] - r["fuel"]) // (m["bytes"] - r["bytes"])) for r, m in longer if m["outcome"] == r["outcome"] and m["bytes"] > r["bytes"])])
    return {"base": max([1, *(r["fuel"] for r in runs), *(m["fuel"] - per_byte * m["bytes"] for _, m in longer)]), "per_record": 0, "per_byte": per_byte}


def realize(ri2, implementation, sealed, cases, evidence, into):
    """Write a binding into the registry `into` for each component of a domain, and keep each component where construction finds it.
    It gives the evidence of each check."""
    kinds, wrote = layout.Kinds.from_registry(ri2 / "pgc-ri2-platforms/registry"), []
    for crate in sorted(p.parent for p in implementation.glob("*/REALIZES.json")):
        what = json.loads((crate / "REALIZES.json").read_text())
        module = compiled(crate)
        digest = hashlib.sha256(module.read_bytes()).hexdigest()
        kept = ri2 / f"component_cache/{digest}.wasm"
        if not kept.exists():
            part = kept.with_suffix(f".{os.getpid()}.part")
            part.write_bytes(module.read_bytes())
            os.replace(part, kept)
        door = []
        if "door" in what:
            bound = (ri2 / f"pgc-ri2-platforms/platforms/signed_federated/registry/platform-binding/PLATFORM_REALIZATION_BINDING/PERB_{what['door'].split('::PBCS_')[1]}.md").read_text()
            door = ["--platform", what["door"], ri2 / f"component_cache/{re.search(r'digest: ([0-9a-f]{64})', bound)[1]}.wasm", "--inputs", crate / "INPUT_SETS.json"]
        said = call([ri2 / "pgc-ri2-execution/target/release/check-component", sealed, what["workflow"], what.get("side_effect") or what["transform"], module, cases, "--fuel", FUEL, "--evidence", evidence, *door], crate)
        wrote.append(re.findall(r"^record ([0-9a-f]{64})", said, re.M)[-1])
        found = json.loads((evidence / f"{wrote[-1]}.json").read_text())["determinative"]
        runs = [json.loads((evidence / f"{ref}.json").read_text())["captured_input"] for ref in found["captured_inputs"]]
        (n, a), = what["binding"].items()
        a["declaration"] |= {"component": {"digest": digest}, "basis": {"check": ledger.digest(found)}, **costs([r for r in runs if "fuel" in r])}
        e = a["envelope"]
        at = into / f"domain-binding/{e['kind'].upper()}/{n}.yaml"
        at.parent.mkdir(parents=True, exist_ok=True)
        at.write_text(layout.render(f"# {e['identity']}: generated from the rules of {e['identity'].split('::')[0]}. Nobody edits this file.", e, a["declaration"], kinds.envelope, kinds.of(e["kind"])))
    return wrote

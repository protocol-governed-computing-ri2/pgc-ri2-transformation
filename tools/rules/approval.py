"""The owner's approval of a change request's rules.

It stands in the dossier's manifest, `MANIFEST_<DOMAIN>.yaml`, outside the text that it covers:

    system: web_mail
    key: <public key>
    changes:
      - cr: 0
        request: change_requests/cr_0/CR_0_PARENT_WEB_MAIL.md
        approval:
          rules: <digest>
          signature: <signature>

**The signature is the approval.** Whoever accepts for the domain signs one statement: the domain, the change and the digest of its
rules. The manifest names their public key, so anyone checks an approval without them. The private key stays in a file that the
person names, and nothing else reads it. `construct` of `pgc-ri2-construction` signs and checks.

The digest covers what the machine reads: each rule, each case, where cases start, the bindings, and the source that somebody wrote for a
computation, together with the changes before
this one. The questions and the sentences stay outside it: the rules decide, and the generator holds each sentence to its rule.
"""
import json
import subprocess
from pathlib import Path

from artifacts import digest
from catalog import Stop
from change_request import load
import ledger


def rules_of(change):
    """The digest of a change request's rules, on the ones before it."""
    # as text, so that the order in which the rules stand counts too
    return digest(json.dumps([change.before and rules_of(change.before), {f.name: [f.block, f.cases] for f in change.files},
                              {p.name: load(p.read_text()) for p in sorted(change.folder.glob("CR_*_BINDINGS_*.yaml"))}, *([change.works] if change.works else [])]))


def manifest(change):
    """The path of the manifest, and what it holds."""
    system = change.whole_parent.block["domain"]
    path = change.folder.resolve().parents[1] / f"MANIFEST_{system.upper()}.yaml"
    m = ledger.read_yaml(path.read_text()) if path.is_file() else None
    if not isinstance(m, dict) or not {"system", "changes"} <= m.keys() <= {"system", "key", "changes"} or m["system"] != system:
        raise Stop(f"{path.name}: it must name the system {system} and list its changes")
    for k, x in enumerate(m["changes"]):
        if not {"cr", "request"} <= x.keys() <= {"cr", "request", "approval"} or x["cr"] != k:
            raise Stop(f"{path.name}: its changes run 0, 1, 2 and on, and each names its request")
    if change.number >= len(m["changes"]) or (path.parent / m["changes"][change.number]["request"]).resolve() != change.parent.path.resolve():
        raise Stop(f"{path.name}: it does not list {change.parent.name} as change {change.number}")
    return path, m


def construct(ri2, *asked):
    """What `construct` says about a person's key: whether it agreed, and its words."""
    program = Path(ri2) / "pgc-ri2-construction/target/release/construct"
    if not program.is_file():
        raise Stop(f"{program} is missing. Build it: cargo build --release, in pgc-ri2-construction")
    r = subprocess.run([str(program), *map(str, asked)], capture_output=True, text=True)
    return r.returncode == 0, (r.stdout + r.stderr).strip().removeprefix("refused: ")


def statement(change, rules):
    """What an approval says, in the words that its signature covers."""
    return f"approve {change.whole_parent.block['domain']} CR_{change.number} {rules}"


def given(m, k):
    """The approval of change `k`, when the manifest holds a whole one."""
    x = m["changes"][k].get("approval")
    return x if isinstance(x, dict) and x.keys() == {"rules", "signature"} and m.get("key") else None


def approved(change, ri2):
    """Stop unless the owner approved these rules, and the rules of each change before them."""
    if change.before:
        approved(change.before, ri2)
    m = manifest(change)[1]
    name, owner, x = f"CR_{change.number}", change.whole_parent.block["owner"], given(m, change.number)
    if not x:
        raise Stop(f"{name}: {owner} has not approved its rules. Run: generate.py approve")
    holds, why = construct(ri2, "--check-statement", m["key"], x["signature"], statement(change, x["rules"]))
    if not holds:
        raise Stop(f"{name}: its approval is not from the key that the manifest names for {owner}: {why}")
    if x["rules"] != rules_of(change):
        raise Stop(f"{name}: its rules changed after {owner} approved them")


def approve(change, ri2, key):
    """Write the owner's signed approval into the manifest, and give the public key."""
    if change.before:
        approved(change.before, ri2)
    path, m = manifest(change)
    (read, public), rules = construct(ri2, "--public-key", key), rules_of(change)
    if not read:
        raise Stop(public)
    if m.get("key", public) != public:
        raise Stop(f"{path.name}: it names another key, {m['key']}. To change who approves, remove its line `key:` and approve every change again")
    signed, signature = construct(ri2, "--sign-statement", key, statement(change, rules))
    if not signed:
        raise Stop(signature)
    m = {**m, "key": public}
    m["changes"][change.number]["approval"] = {"rules": rules, "signature": signature}
    out = [f"system: {m['system']}", f"key: {public}", "changes:"]
    for k, x in enumerate(m["changes"]):
        out += [f"  - cr: {x['cr']}", f"    request: {x['request']}"]
        out += ["    approval:", *(f"      {n}: {v}" for n, v in given(m, k).items())] if given(m, k) else []
    path.write_text("\n".join(out) + "\n")
    return path, rules, public

"""Who approves a domain's rules, and their approval of each change request.

Both stand in the dossier's manifest, `MANIFEST_<DOMAIN>.yaml`, outside the text that they cover:

    system: web_mail
    key: <public key>
    appointment: <signature>
    changes:
      - cr: 0
        request: change_requests/cr_0/CR_0_PARENT_WEB_MAIL.md
        approval:
          rules: <digest>
          signature: <signature>

**The owner signs the appointment.** It says that the holder of `key` accepts for the domain. `OWNER.pub` of `pgc-ri2-platforms` holds the
owner's public key, outside every dossier. So whoever edits a manifest cannot name a key of their own.

**The signature is the approval.** The holder of `key` signs one statement: the domain, the change and the digest of its
rules. Anyone checks both signatures without either person. Each private key stays in a file that its
holder names, and nothing else reads it. `construct` of `pgc-ri2-construction` signs and checks.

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
    if not isinstance(m, dict) or not {"system", "changes"} <= m.keys() <= {"system", "key", "appointment", "changes"} or m["system"] != system:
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


def owner_key(ri2):
    """The owner's public key, which a domain's dossier cannot change."""
    path = Path(ri2) / "pgc-ri2-platforms/OWNER.pub"
    if not path.is_file():
        raise Stop(f"{path} is missing. It holds the owner's public key")
    return path.read_text().strip()


def appointed(m, ri2):
    """Stop unless the owner appointed the key that the manifest names."""
    if not m.get("key") or not m.get("appointment"):
        raise Stop(f"{m['system']}: the owner has appointed nobody to approve its rules. Run: generate.py appoint")
    holds, why = construct(ri2, "--check-statement", owner_key(ri2), m["appointment"], f"appoint {m['system']} {m['key']}")
    if not holds:
        raise Stop(f"{m['system']}: the owner did not appoint the key that its manifest names: {why}")


def signed(ri2, key, said):
    """The signature over a statement by the private key in a file."""
    done, signature = construct(ri2, "--sign-statement", key, said)
    if not done:
        raise Stop(signature)
    return signature


def public_of(ri2, key):
    """The public key of the private key in a file."""
    read, public = construct(ri2, "--public-key", key)
    if not read:
        raise Stop(public)
    return public


def write(path, m):
    out = [f"{n}: {m[n]}" for n in ("system", "key", "appointment") if m.get(n)] + ["changes:"]
    for k, x in enumerate(m["changes"]):
        out += [f"  - cr: {x['cr']}", f"    request: {x['request']}"]
        out += ["    approval:", *(f"      {n}: {v}" for n, v in given(m, k).items())] if given(m, k) else []
    path.write_text("\n".join(out) + "\n")


def given(m, k):
    """The approval of change `k`, when the manifest holds a whole one."""
    x = m["changes"][k].get("approval")
    return x if isinstance(x, dict) and x.keys() == {"rules", "signature"} and m.get("key") else None


def approved(change, ri2):
    """Stop unless the owner approved these rules, and the rules of each change before them."""
    if change.before:
        approved(change.before, ri2)
    m = manifest(change)[1]
    appointed(m, ri2)
    name, owner, x = f"CR_{change.number}", change.whole_parent.block["owner"], given(m, change.number)
    if not x:
        raise Stop(f"{name}: {owner} has not approved its rules. Run: generate.py approve")
    holds, why = construct(ri2, "--check-statement", m["key"], x["signature"], statement(change, x["rules"]))
    if not holds:
        raise Stop(f"{name}: its approval is not from the key that the owner appointed: {why}")
    if x["rules"] != rules_of(change):
        raise Stop(f"{name}: its rules changed after {owner} approved them")


def appoint(change, ri2, key, public):
    """Write into the manifest that the holder of `public` accepts for the domain, signed by the owner. Another key starts every approval again."""
    path, m = manifest(change)
    if public_of(ri2, key) != owner_key(ri2):
        raise Stop(f"{path.name}: only the owner appoints who approves its rules, and {key} does not hold the owner's key")
    signature = signed(ri2, key, f"appoint {m['system']} {public}")
    if m.get("key") != public:
        m["changes"] = [{n: v for n, v in x.items() if n != "approval"} for x in m["changes"]]
    write(path, {**m, "key": public, "appointment": signature})
    return path, m["system"]


def approve(change, ri2, key):
    """Write the signed approval into the manifest, and give the public key."""
    if change.before:
        approved(change.before, ri2)
    path, m = manifest(change)
    appointed(m, ri2)
    public, rules = public_of(ri2, key), rules_of(change)
    if public != m["key"]:
        raise Stop(f"{path.name}: the owner appointed another key, {m['key']}, and {key} holds {public}")
    m["changes"][change.number]["approval"] = {"rules": rules, "signature": signed(ri2, key, statement(change, rules))}
    write(path, m)
    return path, rules, public

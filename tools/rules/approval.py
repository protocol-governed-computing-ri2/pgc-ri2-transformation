"""The owner's approval of a change request's rules.

It stands in the dossier's manifest, `MANIFEST_<DOMAIN>.yaml`, outside the text that it covers:

    system: web_mail
    changes:
      - cr: 0
        request: change_requests/cr_0/CR_0_PARENT_WEB_MAIL.md
        approval:
          by: the web_mail owner
          rules: <digest>

The digest covers what the machine reads: each rule, each case, where cases start, the bindings, and the source that somebody wrote for a
computation, together with the changes before
this one. The questions and the sentences stay outside it: the rules decide, and the generator holds each sentence to its rule.
"""
import json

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
    if not isinstance(m, dict) or m.keys() != {"system", "changes"} or m["system"] != system:
        raise Stop(f"{path.name}: it must name the system {system} and list its changes")
    for k, x in enumerate(m["changes"]):
        if not {"cr", "request"} <= x.keys() <= {"cr", "request", "approval"} or x["cr"] != k:
            raise Stop(f"{path.name}: its changes run 0, 1, 2 and on, and each names its request")
    if change.number >= len(m["changes"]) or (path.parent / m["changes"][change.number]["request"]).resolve() != change.parent.path.resolve():
        raise Stop(f"{path.name}: it does not list {change.parent.name} as change {change.number}")
    return path, m


def approved(change):
    """Stop unless the owner approved these rules, and the rules of each change before them."""
    if change.before:
        approved(change.before)
    name, owner, given = f"CR_{change.number}", change.whole_parent.block["owner"], manifest(change)[1]["changes"][change.number].get("approval")
    if not given:
        raise Stop(f"{name}: {owner} has not approved its rules. Run: generate.py approve")
    if given["by"] != owner:
        raise Stop(f"{name}: {given['by']} approved it, and only {owner} may")
    if given["rules"] != rules_of(change):
        raise Stop(f"{name}: its rules changed after {owner} approved them")


def approve(change, by):
    """Write the owner's approval into the manifest."""
    if by != (owner := change.whole_parent.block["owner"]):
        raise Stop(f"CR_{change.number}: only {owner} may approve it, and not {by}")
    if change.before:
        approved(change.before)
    path, m = manifest(change)
    m["changes"][change.number]["approval"] = {"by": by, "rules": rules_of(change)}
    out = [f"system: {m['system']}", "changes:"]
    for x in m["changes"]:
        out += [f"  - cr: {x['cr']}", f"    request: {x['request']}"]
        out += ["    approval:", *(f"      {k}: {v}" for k, v in x["approval"].items())] if x.get("approval") else []
    path.write_text("\n".join(out) + "\n")
    return path, rules_of(change)

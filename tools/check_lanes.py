"""Check every lane artifact against the machine-block definition and its kind contract.

This tool stands in for construction until the Rust construction exists. It reads a proposal,
checks each artifact the proposal lists, and names the invariant behind each refusal. It reads no
file the proposal leaves out, so nothing enters by discovery (GC-4).

A proposal has two parts. The closure is the policy that judges: the claimed profile and every
policy artifact. The candidates are the behavior being judged. Policy judges behavior, so the tool
establishes the closure first. If any part of the closure is refused, the tool refuses the whole
proposal and judges no candidate (SM-4). A candidate of a policy kind is refused: a proposal never
carries the policy that judges it (SN-7). The rules live in the artifacts, not here:
  - the claimed profile names the kind vocabulary in `refers_to.kind_vocabulary` (KV-1);
  - the one constitution whose `defines` holds `machine_block` defines the machine block;
  - the vocabulary lists the kinds and names each kind's contract;
  - each kind contract defines its declaration;
  - each invariant names the condition it refuses, in `refuses_when`.

The tool detects a condition, then finds every invariant whose `refuses_when` names it. When no
invariant names a condition, the tool reports a gap: a rule the authored set still has to write.

Construction's index holds admitted artifacts only. So after a round of checks the tool drops each
refused artifact from the index and checks again, until a round refuses nothing new. An artifact
that refers to a refused artifact is refused too.

It exits with status 1 when it refuses any artifact or finds any gap.

It reads only the YAML subset the lane artifacts use, and uses only the Python standard library.

Each entry lists an identity, its file relative to the proposal, and the sha256 of the file's
bytes. The tool refuses a candidate whose file is missing, whose bytes differ, or whose
block declares another identity.

It reads genesis proposals only, and refuses a proposal that names a baseline. The Rust
construction in `pgc-ri2-construction` judges a change against a baseline. This checker stays as the
second reader of the genesis rules until conformance moves to `pgc-ri2-conformance` (TR-24).

Usage: check_lanes.py <proposal.yaml>
"""

from __future__ import annotations

import hashlib
import re
import sys
from pathlib import Path

# Set in main from the closure itself: the profile names the vocabulary, and the one constitution
# that defines `machine_block` supplies the machine-block definition. No identity is fixed here.
MACHINE_BLOCK = ""
VOCABULARY = ""


# ---------- reading the YAML subset ----------

def split_flow(s: str) -> list[str]:
    parts, depth, cur, quote = [], 0, "", None
    for ch in s:
        if quote:
            cur += ch
            if ch == quote:
                quote = None
            continue
        if ch in "\"'":
            quote = ch
        elif ch in "[{":
            depth += 1
        elif ch in "]}":
            depth -= 1
        if ch == "," and depth == 0:
            parts.append(cur.strip())
            cur = ""
        else:
            cur += ch
    if cur.strip():
        parts.append(cur.strip())
    return parts


def scalar(s: str):
    s = s.strip()
    if s.startswith("[") and s.endswith("]"):
        return [scalar(p) for p in split_flow(s[1:-1])]
    if s.startswith("{") and s.endswith("}"):
        out = {}
        for p in split_flow(s[1:-1]):
            k, v = p.split(":", 1)
            out[k.strip()] = scalar(v)
        return out
    if len(s) >= 2 and s[0] == s[-1] and s[0] in "\"'":
        return s[1:-1]
    if s in ("true", "false"):
        return s == "true"
    if re.fullmatch(r"-?\d+", s):
        return int(s)
    return s


def parse(lines: list[str], i: int = 0, indent: int = 0):
    if i < len(lines) and lines[i].startswith(" " * indent + "- "):
        out = []
        while i < len(lines) and lines[i].startswith(" " * indent + "- "):
            rest = lines[i][indent + 2:]
            if re.match(r"^[A-Za-z_][\w.]*:( |$)", rest):
                # A block mapping as a list item: read it as a mapping indented past the dash.
                lines[i] = " " * (indent + 2) + rest
                item, i = parse(lines, i, indent + 2)
                out.append(item)
            else:
                out.append(scalar(rest))
                i += 1
        return out, i
    out = {}
    while i < len(lines):
        line = lines[i]
        ind = len(line) - len(line.lstrip(" "))
        if ind < indent:
            break
        if ind > indent:
            raise ValueError(f"bad indent: {line!r}")
        key, _, rest = line.strip().partition(":")
        if key in out:
            raise ValueError(f"duplicate key {key}")
        if rest.strip():
            out[key] = scalar(rest)
            i += 1
        else:
            nxt = lines[i + 1] if i + 1 < len(lines) else ""
            nind = len(nxt) - len(nxt.lstrip(" "))
            out[key], i = parse(lines, i + 1, nind if nind > indent else indent + 2)
    return out, i


def blocks_in(path: Path) -> list[str]:
    return re.findall(r"^```yaml\n(.*?)^```", path.read_text(), re.S | re.M)


def read_block(text: str) -> dict:
    lines = [l for l in text.splitlines() if l.strip()]
    return parse(lines)[0]


# ---------- the field language ----------

IDENT = re.compile(r"^[a-z_]+::[A-Z0-9_]+$")
REQ = re.compile(r"^[A-Z]{2,3}-\d+[a-z]?$")
WORD = re.compile(r"^\S+$")
DIGEST = re.compile(r"^[0-9a-f]{64}$")


class Run:
    def __init__(self, artifacts: dict, candidates: set, kinds: set):
        self.artifacts, self.candidates, self.kinds = artifacts, candidates, kinds
        self.root: dict = {}  # the declaration being checked, for `listed_in`


def fits(value, d: dict, path: str, run: Run, found: list) -> None:
    """Append (condition, path, detail) to `found` for each way `value` misfits definition `d`."""
    h = d.get("holds")
    if h == "word":
        ok = isinstance(value, str) and bool(WORD.match(value))
    elif h == "text":
        ok = isinstance(value, str) and bool(value.strip()) and "\n" not in value
    elif h == "number":
        ok = isinstance(value, int) and not isinstance(value, bool)
    elif h == "yes_no":
        ok = isinstance(value, bool)
    elif h == "identity":
        ok = isinstance(value, str) and bool(IDENT.match(value))
    elif h == "kind":
        ok = value in run.kinds
    elif h == "digest":
        ok = isinstance(value, str) and bool(DIGEST.match(value))
    elif h == "standard_requirement_id":
        ok = isinstance(value, str) and bool(REQ.match(value))
    elif h == "reference":
        ok = isinstance(value, str) and bool(IDENT.match(value))
        if ok:
            target = run.artifacts.get(value)
            want = d.get("to_kind", "any")
            want = want if isinstance(want, list) else [want]
            if target is None and value in run.candidates:
                found.append(("unresolved", path, f"{value} was refused, so the index leaves it out"))
            elif target is None:
                found.append(("unresolved", path, f"{value} matches no identity"))
            elif "any" not in want and target["envelope"]["kind"] not in want:
                found.append(("misfit", path, f"{value} is a {target['envelope']['kind']}, not a {' or '.join(want)}"))
    elif h == "one_of":
        ok = value in d["values"]
    elif h == "fixed":
        ok = value == d["value"]
    elif h == "list":
        ok = isinstance(value, list) and len(value) >= d.get("min_items", 0)
        if ok:
            item = {k: v for k, v in d.items() if k not in ("holds", "of", "min_items", "required", "unique")}
            item["holds"] = d["of"]
            for n, v in enumerate(value):
                fits(v, item, f"{path}[{n}]", run, found)
    elif h == "mapping":
        ok = isinstance(value, dict)
        if ok:
            fits_mapping(value, d["fields"], path, run, found)
    elif h == "either":
        # An option matches when the value has its shape. An unresolved reference inside a
        # matching option is still a resolution finding, so it passes through.
        matched = []
        for opt in d["options"]:
            sub: list = []
            fits(value, opt, path, run, sub)
            if all(x[0] == "unresolved" for x in sub):
                matched.append(sub)
        ok = len(matched) == 1
        if ok:
            found += matched[0]
    elif h == "field_definitions":
        ok = isinstance(value, dict) and all(isinstance(x, dict) and "holds" in x for x in value.values())
    elif h == "kind_declaration":
        ok = True
    else:
        found.append(("misfit", path, f"the definition uses an unknown holds {h!r}"))
        return
    if not ok:
        found.append(("misfit", path, f"{value!r} does not fit {h}"))
        return
    if h == "list" and "unique" in d:
        seen = [v.get(d["unique"]) for v in value if isinstance(v, dict)]
        for v in sorted({v for v in seen if seen.count(v) > 1}, key=str):
            found.append(("misfit", path, f"{d['unique']} {v!r} appears more than once"))
    if h != "list" and "listed_in" in d:
        target = run.root
        for part in d["listed_in"].split("."):
            target = target.get(part) if isinstance(target, dict) else None
        if value not in (target if isinstance(target, (dict, list)) else ()):
            found.append(("misfit", path, f"{value!r} is not listed in {d['listed_in']}"))


def fits_mapping(value: dict, fields: dict, path: str, run: Run, found: list) -> None:
    for k in value:
        if k not in fields:
            found.append(("unowned", f"{path}.{k}", "no definition owns this field"))
    for k, d in fields.items():
        if k in value:
            fits(value[k], d, f"{path}.{k}", run, found)
        elif d.get("required"):
            found.append(("missing", f"{path}.{k}", "required field missing"))


# ---------- naming the condition ----------

def condition(kind: str, path: str) -> str:
    """Name the condition a finding shows. Invariants refuse conditions by these names."""
    if kind == "unresolved":
        return "reference_has_no_exact_match_in_index"
    if path in ("block.envelope.identity",) and kind in ("missing", "misfit"):
        return "candidate_declares_no_identity"
    if path == "block.envelope.kind":
        return "kind_absent_or_unregistered"
    if path.startswith("block.envelope"):
        if kind in ("missing", "unowned") and path.count(".") == 2:
            return "envelope_field_missing_or_unlisted"
        return "envelope_value_misfits_definition"
    if path.startswith("declaration"):
        if kind == "unowned":
            return "declaration_field_not_defined_by_kind"
        return "declaration_value_misfits_contract"
    return "block_part_missing_or_unlisted"


# ---------- run ----------

def identities_in(value) -> set:
    """Every string in a value that has the form of an identity."""
    if isinstance(value, str):
        return {value} if IDENT.match(value) else set()
    if isinstance(value, list):
        return set().union(*(identities_in(v) for v in value)) if value else set()
    if isinstance(value, dict):
        return set().union(*(identities_in(v) for v in value.values())) if value else set()
    return set()


def check_round(blocks: dict, admitted: dict, candidates: set, policy_allowed: bool) -> dict | None:
    """Check every block against the admitted set. Return each file's refusals, or None when the
    machine-block definition or the vocabulary is itself missing from the admitted set."""
    if MACHINE_BLOCK not in admitted or VOCABULARY not in admitted:
        return None
    vocab = admitted[VOCABULARY]["declaration"]
    kinds = {e["kind"] for e in vocab["vocabulary"]}
    lane_of = {e["kind"]: e["lane"] for e in vocab["vocabulary"]}
    assertion_of = {e["kind"]: e["governance_assertion"] for e in vocab["vocabulary"]}
    category_of = {e["kind"]: e["category"] for e in vocab["vocabulary"]}
    category_rule = {c["category"]: c for c in vocab["categories"]}
    registry = {e["kind"]: e["contract"] for e in vocab["registry"]}
    machine_block = admitted[MACHINE_BLOCK]["declaration"]["defines"]["machine_block"]
    run = Run(admitted, candidates, kinds)
    refusals: dict[Path, list] = {}
    for f, b in blocks.items():
        rs: list = []
        found: list = []
        fits_mapping(b, machine_block["fields"], "block", run, found)
        kind = b.get("envelope", {}).get("kind")
        if not policy_allowed and lane_of.get(kind) in POLICY_LANES:
            rs.append(("proposal_carries_policy_artifact", "block.envelope.kind", f"{kind} belongs to the {lane_of[kind]} lane, which judges the proposal"))
        if assertion_of.get(kind) == "required" and b.get("envelope", {}).get("governance", {}).get("governed_by") == "genesis":
            rs.append(("governance_assertion_missing_where_kind_requires", "block.envelope.governance.governed_by",
                       f"{kind} must name what governs it, and may not write genesis"))
        auth = admitted.get(b.get("envelope", {}).get("governance", {}).get("authority"))
        if auth is not None and auth["envelope"]["kind"] == "authority" \
                and kind not in auth["declaration"]["jurisdiction"]["subjects"]:
            rs.append(("authority_lacks_jurisdiction_over_subject", "block.envelope.governance.authority",
                       f"{auth['envelope']['identity']} does not govern {kind}"))
        contract_id = registry.get(kind, "unlisted")
        if kind in kinds and contract_id not in admitted:
            found.append(("kind", "block.envelope.kind", f"{kind} has no admitted contract ({contract_id})"))
        elif kind in kinds and "declaration" in b:
            contract = admitted[contract_id]["declaration"]
            # The category contract: references reach only allowed categories, and only normative
            # elements govern (GO-5, GO-6 to GO-8).
            own = category_rule.get(category_of.get(kind), {})
            for ref in sorted(identities_in({k: v for k, v in b["declaration"].items() if k not in contract["trace_fields"]})):
                target = admitted.get(ref)
                if target is not None and own and category_of.get(target["envelope"]["kind"]) not in own["may_reference"]:
                    rs.append(("reference_outside_category_contract", "declaration",
                               f"{category_of.get(kind)} {kind} refers to {ref}, which is {category_of.get(target['envelope']['kind'])}"))
            gov = b.get("envelope", {}).get("governance", {}).get("governed_by")
            for ref in gov if isinstance(gov, list) else []:
                target = admitted.get(ref)
                tcat = category_of.get(target["envelope"]["kind"]) if target else None
                if target is not None and category_rule.get(tcat, {}).get("grants_authority") != "grants_authority":
                    rs.append(("governed_by_names_an_element_without_authority", "block.envelope.governance.governed_by",
                               f"{ref} is {tcat}, and only normative elements govern"))
            traced = tuple(f"declaration.{t}" for t in contract["trace_fields"])
            sub: list = []
            run.root = b["declaration"]
            fits_mapping(b["declaration"], contract["fields"], "declaration", run, sub)
            found += [x for x in sub if not (x[0] == "unresolved" and x[1].startswith(traced))]
        # A transform's `calls` points only at transforms, so a misfit there is a transform that
        # reaches an effect (CP-7).
        pure = kind == "platform_capability_transform"
        rs += [("transform_reaches_an_effecting_capability" if pure and k == "misfit" and path.startswith("declaration.calls[")
                else condition(k, path), path, detail) for k, path, detail in found]
        refusals[f] = rs
    return refusals


PROPOSAL_FIELDS = ("proposal", "baseline", "proposed_by", "closure", "candidates")
CLOSURE_FIELDS = ("claimed_profile", "policy")
ENTRY_FIELDS = ("identity", "file", "sha256")
POLICY_LANES = ("platform_policy", "domain_policy")


def read_proposal(path: Path) -> dict:
    lines = [l for l in path.read_text().splitlines() if l.strip() and not l.lstrip().startswith("#")]
    prop = parse(lines)[0]
    if sorted(prop) != sorted(PROPOSAL_FIELDS):
        raise ValueError(f"a proposal holds exactly {', '.join(PROPOSAL_FIELDS)}")
    if not isinstance(prop["closure"], dict) or sorted(prop["closure"]) != sorted(CLOSURE_FIELDS):
        raise ValueError(f"a closure holds exactly {', '.join(CLOSURE_FIELDS)}")
    entries = prop["closure"]["policy"] + prop["candidates"]
    for c in entries:
        if not isinstance(c, dict) or sorted(c) != sorted(ENTRY_FIELDS):
            raise ValueError(f"each entry holds exactly {', '.join(ENTRY_FIELDS)}: {c!r}")
    files = [c["file"] for c in entries]
    if len(set(files)) != len(files):
        raise ValueError("the proposal lists one file twice")
    return prop


def load(entries: list, base: Path, blocks: dict, early: dict) -> list[Path]:
    """Read each listed file, checking it against its entry. Return the files in listed order."""
    files = []
    for c in entries:
        f = base / c["file"]
        files.append(f)
        early[f] = []
        if not f.is_file():
            early[f].append(("candidate_differs_from_proposal", "file", f"{c['file']} does not exist"))
            continue
        actual = hashlib.sha256(f.read_bytes()).hexdigest()
        if actual != c["sha256"]:
            early[f].append(("candidate_differs_from_proposal", "file", f"the proposal lists sha256 {c['sha256'][:12]}…, the file has {actual[:12]}…"))
            continue
        found = blocks_in(f)
        if len(found) != 1:
            early[f].append(("candidate_has_no_block_or_more_than_one", "file", f"{len(found)} machine blocks"))
            continue
        blocks[f] = read_block(found[0])
        declared = blocks[f].get("envelope", {}).get("identity")
        if declared and declared != c["identity"]:
            early[f].append(("candidate_differs_from_proposal", "block.envelope.identity", f"the proposal lists {c['identity']}, the block declares {declared}"))
    return files


def settle(files: list, blocks: dict, early: dict, base_index: dict, policy_allowed: bool):
    """Check one group of files against an index that starts from `base_index`. Construction's index
    holds admitted artifacts only, so refusing one artifact can refuse the artifacts that refer to
    it. Check again until a round refuses nothing new. Return (index, refusals), or (None, reasons)
    when the machine-block definition or the vocabulary is not admitted."""
    owners: dict[str, list[Path]] = {}
    for f in files:
        ident = blocks.get(f, {}).get("envelope", {}).get("identity")
        if ident:
            owners.setdefault(ident, []).append(f)
    for ident, fs in owners.items():
        if len(fs) > 1 or ident in base_index:
            for f in fs:
                early[f].append(("two_candidates_declare_one_identity", "block.envelope.identity", ident))
    file_of = {i: fs[0] for i, fs in owners.items() if len(fs) == 1 and i not in base_index}
    group = {f: blocks[f] for f in files if f in blocks}
    known = set(owners) | set(base_index)
    admitted = dict(base_index) | {i: blocks[f] for i, f in file_of.items() if not early[f]}
    first: dict = {}
    last: dict = {}
    while True:
        late = check_round(group, admitted, known, policy_allowed)
        if late is None:
            # Name the invariant behind each reason, from the invariants admitted so far (EN-12).
            by = invariants_by_condition(admitted)
            reasons = []
            for anchor in (MACHINE_BLOCK, VOCABULARY):
                f = file_of.get(anchor)
                for cond, path, detail in (early[f] + last.get(f, [])) if f else [("", "", "no admitted artifact declares it")]:
                    named = f"{by.get(cond, 'GAP: no admitted invariant')} · " if cond else ""
                    reasons.append(f"{anchor} · {named}{cond} {path}: {detail}")
            reasons.append("")
            reasons.append("The first round found these refusals, before they spread:")
            for f in files:
                for cond, path, detail in early[f] + first.get(f, []):
                    reasons.append(f"  {f.name} · {by.get(cond, 'GAP: no admitted invariant')} · {cond} {path}: {detail}")
            return None, reasons
        if not first:
            first = late
        last = late
        still = dict(base_index) | {i: b for i, b in admitted.items()
                                    if i in file_of and not late[file_of[i]] and not early[file_of[i]]}
        if len(still) == len(admitted):
            break
        admitted = still
    return admitted, {f: early[f] + late.get(f, []) for f in files}


def referential_closure(files: list, blocks: dict, early: dict) -> None:
    """Where X supersedes Y, nothing in the composition names Y except X's `supersedes` field, in
    the machine block or in the prose (SU-5, SU-6). The check reads prose only to refuse."""
    successor_of: dict[str, Path] = {}
    owner: dict[str, Path] = {}
    for f in files:
        env = blocks.get(f, {}).get("envelope", {})
        if env.get("identity"):
            owner[env["identity"]] = f
        pred = env.get("governance", {}).get("supersedes")
        if isinstance(pred, str):
            successor_of[pred] = f
    for pred, succ in successor_of.items():
        name = re.compile(rf"\b{re.escape(pred.split('::')[-1])}\b")
        for f in files:
            if f == owner.get(pred) or not f.is_file():
                continue
            count = len(name.findall(f.read_text()))
            allowed = 1 if f == succ else 0
            if count > allowed:
                early[f].append(("reference_to_superseded_identity", "file",
                                 f"names {pred}, which {succ.name} supersedes"))


def find_anchors(profile: str, policy_files: list, blocks: dict, early: dict) -> bool:
    """Find the vocabulary through the claimed profile (KV-1), and the machine-block definition
    through the one constitution that defines it. Refuse every vocabulary the profile does not
    name. Return False, after saying why, when an anchor cannot be found."""
    global MACHINE_BLOCK, VOCABULARY
    by_id = {blocks[f]["envelope"].get("identity"): f for f in policy_files if f in blocks}
    prof = blocks.get(by_id.get(profile), {})
    named = prof.get("declaration", {}).get("refers_to", {}).get("kind_vocabulary")
    definers = [i for i, f in by_id.items()
                if "machine_block" in (blocks[f].get("declaration", {}).get("defines") or {})]
    if not named or len(definers) != 1:
        print("closure failure: the claimed profile must name a kind vocabulary, and exactly one")
        print(f"constitution must define the machine block. Found vocabulary {named!r}, definers {definers}.")
        return False
    VOCABULARY, MACHINE_BLOCK = named, definers[0]
    for f in policy_files:
        env = blocks.get(f, {}).get("envelope", {})
        if env.get("kind") == "kind_vocabulary" and env.get("identity") != named:
            early[f].append(("vocabulary_not_named_by_profile", "block.envelope.identity",
                             f"the profile names {named}, not {env.get('identity')}"))
    return True


def vocabulary_findings(vocab: dict, index: dict) -> list:
    """The vocabulary and its registry agree (KV-3, GS-2)."""
    prefix = {"platform_policy": "PP", "platform_behavior": "PB", "domain_policy": "DP", "domain_behavior": "DB"}
    out = []
    kinds = [e["kind"] for e in vocab["vocabulary"]]
    codes = [e["code"] for e in vocab["vocabulary"]]
    out += [f"kind {k} listed twice" for k in sorted({k for k in kinds if kinds.count(k) > 1})]
    out += [f"code {c} listed twice" for c in sorted({c for c in codes if codes.count(c) > 1})]
    out += [f"code {e['code']} lacks the {prefix[e['lane']]} prefix of {e['lane']}"
            for e in vocab["vocabulary"] if not e["code"].startswith(prefix[e["lane"]])]
    reg = [e["kind"] for e in vocab["registry"]]
    out += [f"registry names {k}, which the vocabulary lacks" for k in reg if k not in kinds]
    out += [f"registry lists {k} {reg.count(k)} times" for k in sorted(set(kinds)) if reg.count(k) != 1]
    for e in vocab["registry"]:
        c = index.get(e["contract"])
        if c is not None and c["declaration"].get("contract_for") != e["kind"]:
            out.append(f"{e['contract']} is for {c['declaration'].get('contract_for')}, not {e['kind']}")
    return out


def report(title: str, files: list, refusals: dict, refused_by: dict, gaps: set) -> int:
    print(title)
    for f in files:
        rs = refusals[f]
        print(("  ok      " if not rs else "  refused ") + f.name)
        for cond, path, detail in rs:
            inv = refused_by.get(cond)
            if inv is None:
                gaps.add(cond)
            print(f"            {inv or 'GAP: no admitted invariant'} · {cond}")
            print(f"              {path}: {detail}")
    return sum(bool(r) for r in refusals.values())


def invariants_by_condition(index: dict) -> dict:
    """Each condition, with every invariant that names it, sorted and joined by ", ". Several
    invariants may name one condition, and a refusal under it violates each of them. An invariant
    with a title shows it beside its identity."""
    by: dict = {}
    for i, b in index.items():
        if b["envelope"]["kind"] == "platform_invariant" and "refuses_when" in b["declaration"]:
            title = b["declaration"].get("title")
            by.setdefault(b["declaration"]["refuses_when"], []).append(f"{i} ({title})" if title else i)
    return {c: ", ".join(sorted(ids)) for c, ids in by.items()}


def main(proposal: Path) -> int:
    try:
        prop = read_proposal(proposal)
    except ValueError as e:
        print(f"refused: {proposal.name} is malformed: {e}")
        return 1
    digest = hashlib.sha256(proposal.read_bytes()).hexdigest()
    profile = prop["closure"]["claimed_profile"]
    print(f"proposal {prop['proposal']} · sha256 {digest}")
    print(f"claims {profile} · baseline {prop['baseline']}\n")
    if prop["baseline"] != "none":
        print("refused: this checker reads genesis proposals only. The Rust construction judges a")
        print("proposal against a baseline: construct <proposal> --snapshots <dir>.")
        return 1

    blocks: dict[Path, dict] = {}
    early: dict[Path, list] = {}
    policy_files = load(prop["closure"]["policy"], proposal.parent, blocks, early)
    candidate_files = load(prop["candidates"], proposal.parent, blocks, early)
    gaps: set[str] = set()
    referential_closure(policy_files + candidate_files, blocks, early)
    if not find_anchors(profile, policy_files, blocks, early):
        return 1

    # The closure judges the proposal, so construction establishes it first (SM-4). If any part of
    # the closure is refused, construction refuses the whole proposal and judges no candidate.
    closure, result = settle(policy_files, blocks, early, {}, policy_allowed=True)
    if closure is None:
        print("closure failure: the machine-block definition and the vocabulary must be admitted.")
        print("\n".join("  " + r for r in result))
        return 1
    # Every projection the profile selects needs an admitted projection contract (PJ-3).
    profile_block = closure.get(profile)
    if profile_block and profile_block["envelope"]["kind"] == "platform_profile":
        contracted = {b["declaration"]["projection"] for b in closure.values()
                      if b["envelope"]["kind"] == "projection_contract"}
        missing = [x for x in profile_block["declaration"]["projections"] if x not in contracted]
        if missing:
            f = next(f for f in policy_files if blocks.get(f) is profile_block)
            result[f].append(("selected_projection_has_no_contract", "declaration.projections",
                              f"no admitted projection contract for {', '.join(missing)}"))
    # Each projection has one contract, named after it (PJ-3).
    pj_files = {blocks[f]["envelope"]["identity"]: f for f in policy_files if f in blocks
                and blocks[f]["envelope"].get("identity") in closure
                and blocks[f]["envelope"]["kind"] == "projection_contract"}
    claims = {}
    for i, f in pj_files.items():
        claims.setdefault(blocks[f]["declaration"]["projection"], []).append(i)
    for i, f in pj_files.items():
        proj = blocks[f]["declaration"]["projection"]
        name = re.sub(r"_V\d+$", "", i.split("::", 1)[1].split("_", 1)[1])
        if name != proj.upper():
            result[f].append(("projection_contract_misnamed_or_shared", "block.envelope.identity",
                              f"{i} names {name}, but declares projection {proj}"))
        if len(claims[proj]) > 1:
            result[f].append(("projection_contract_misnamed_or_shared", "declaration.projection",
                              f"{proj} has {len(claims[proj])} contracts: {', '.join(sorted(claims[proj]))}"))
    # A profile with no interaction boundary states how its read surface is reached (IN-15).
    for f in policy_files:
        b = blocks.get(f)
        if b is None or b["envelope"].get("identity") not in closure or b["envelope"]["kind"] != "platform_profile":
            continue
        d = b["declaration"]
        if "interaction_boundary" not in d["facilities"] and d["read_surface"]["reach"] == "not_applicable":
            result[f].append(("read_surface_reach_unstated", "declaration.read_surface.reach",
                              "facilities leave out interaction_boundary, and reach is not_applicable"))
    # Each invariant's evidence fits its form (EN-5).
    for f in policy_files:
        b = blocks.get(f)
        if b is None or b["envelope"].get("identity") not in closure or b["envelope"]["kind"] != "platform_invariant":
            continue
        d = b["declaration"]
        disc, obs = d["discharge"], d["discharge"].get("observational", {})
        if d["form"] == "refusal":
            lacks = [k for k in ("admitted", "refused", "mutation", "attribution") if k not in obs]
            lacks += ["refuses_when"] if "refuses_when" not in d else []
            if lacks:
                result[f].append(("invariant_form_and_evidence_disagree", "declaration.discharge",
                                  f"a refusal lacks {', '.join(lacks)}"))
        else:
            wrong = ["names a refuses_when"] if "refuses_when" in d else []
            wrong += [f"holds the refusal case {k}" for k in obs if k != "shows"]
            if not any(k in disc for k in ("structural", "comparative", "derivational")):
                wrong.append("needs structural, comparative or derivational evidence")
            if wrong:
                result[f].append(("invariant_form_and_evidence_disagree", "declaration.discharge",
                                  f"a property {'; '.join(wrong)}"))
    # Authorities: one genesis root, none self-made, no shared decision (CA-2, CA-3); the profile's
    # authority governs no candidate (CA-4).
    auth_files = {blocks[f]["envelope"]["identity"]: f for f in policy_files
                  if f in blocks and blocks[f]["envelope"].get("identity") in closure
                  and blocks[f]["envelope"]["kind"] == "authority"}
    roots = [i for i, f in auth_files.items() if blocks[f]["declaration"]["constituted_by"] == "genesis"]
    for i, f in auth_files.items():
        d = blocks[f]["declaration"]
        if d["constituted_by"] == i:
            result[f].append(("authority_not_constituted", "declaration.constituted_by", f"{i} constitutes itself"))
        if d["constituted_by"] == "genesis" and len(roots) != 1:
            result[f].append(("authority_not_constituted", "declaration.constituted_by", f"{len(roots)} genesis roots: {', '.join(roots)}"))
        for j, g in auth_files.items():
            if j != i:
                shared = set(d["jurisdiction"]["decisions"]) & set(blocks[g]["declaration"]["jurisdiction"]["decisions"])
                if shared:
                    result[f].append(("two_authorities_claim_one_decision", "declaration.jurisdiction.decisions",
                                      f"{', '.join(sorted(shared))} also claimed by {j}"))
    prof_auth = (closure.get(profile) or {}).get("envelope", {}).get("governance", {}).get("authority")
    under_profile = [blocks[f]["envelope"]["identity"] for f in candidate_files if f in blocks
                     and blocks[f].get("envelope", {}).get("governance", {}).get("authority") == prof_auth]
    if prof_auth and under_profile:
        pf = next(f for f in policy_files if blocks.get(f, {}).get("envelope", {}).get("identity") == profile)
        result[pf].append(("profile_authority_governs_its_own_subjects", "block.envelope.governance.authority",
                           f"{prof_auth} also governs {', '.join(under_profile)}"))

    # The vocabulary and its registry agree (KV-3, GS-2).
    vocab_file = next((f for f in policy_files if blocks.get(f, {}).get("envelope", {}).get("identity") == VOCABULARY), None)
    if vocab_file is not None and VOCABULARY in closure:
        for detail in vocabulary_findings(closure[VOCABULARY]["declaration"], closure):
            result[vocab_file].append(("vocabulary_and_registry_disagree", "declaration.registry", detail))

    # Both ends of a governing relation agree (GS-2).
    file_of_id = {blocks[f]["envelope"].get("identity"): f for f in policy_files if f in blocks}
    def disagree(a: str, b: str, detail: str) -> None:
        for ident in (a, b):
            if ident in file_of_id:
                result[file_of_id[ident]].append(("governing_relation_ends_disagree", "declaration", detail))
    by_kind = lambda k: {i: b for i, b in closure.items() if b["envelope"]["kind"] == k}
    for c, cb in by_kind("platform_constitution").items():
        for i in cb["declaration"]["invariants"]:
            named = closure.get(i, {}).get("declaration", {}).get("constitution")
            if i in closure and named != c:
                disagree(c, i, f"{c} lists {i}, which names {named}")
    for i, ib in by_kind("platform_invariant").items():
        c = ib["declaration"]["constitution"]
        if c in closure and i not in closure[c]["declaration"]["invariants"]:
            disagree(c, i, f"{i} names {c}, which does not list it")
    for e, eb in by_kind("environment_profile").items():
        served = eb["declaration"]["serves"]
        back = closure.get(served, {}).get("declaration", {}).get("refers_to", {}).get("environment_profile")
        if served in closure and back != e:
            disagree(e, served, f"{e} serves {served}, which refers to {back}")
    for pr, pb in by_kind("platform_profile").items():
        env = pb["declaration"]["refers_to"]["environment_profile"]
        if env in closure and closure[env]["declaration"]["serves"] != pr:
            disagree(pr, env, f"{pr} refers to {env}, which serves {closure[env]['declaration']['serves']}")
    if VOCABULARY in closure:
        vd = closure[VOCABULARY]["declaration"]
        reg = {e["kind"]: e["contract"] for e in vd["registry"]}
        assertion = {e["kind"]: e["governance_assertion"] for e in vd["vocabulary"]}
        for k, kb in by_kind("kind_contract").items():
            kind = kb["declaration"]["contract_for"]
            if reg.get(kind) != k:
                disagree(k, VOCABULARY, f"{k} is for {kind}, but the registry names {reg.get(kind)}")
            if assertion.get(kind) != kb["declaration"]["governance_assertion"]:
                disagree(k, VOCABULARY, f"{k} says {kb['declaration']['governance_assertion']} for {kind}, the vocabulary says {assertion.get(kind)}")

    # The record field classification meets the evidence floor a constitution defines (EV-1, EV-5).
    floors = [b["declaration"]["defines"]["determination_record"] for b in closure.values()
              if b["envelope"]["kind"] == "platform_constitution"
              and "determination_record" in b["declaration"].get("defines", {})]
    for f in policy_files:
        b = blocks.get(f)
        if b is None or b["envelope"].get("identity") not in closure or not floors:
            continue
        if b["envelope"]["kind"] == "record_field_classification":
            floor = floors[0]["fields"]
            want = {}
            for cls in ("determinative", "observational"):
                for name, d in floor[cls]["fields"].items():
                    want[name] = (cls, d.get("required", False))
            have = {e["field"]: (e["class"], e["in"]) for e in b["declaration"]["fields"]}
            misses = []
            for name, (cls, required) in want.items():
                if name not in have:
                    misses.append(f"{name} left out")
                elif cls == "determinative" and have[name][0] != "determinative":
                    misses.append(f"{name} must stay determinative")
                elif required and have[name][1] != "every_record":
                    misses.append(f"{name} belongs in every record")
            misses += [f"{name} is not in the record" for name in have if name not in want]
            if misses:
                result[f].append(("classification_misses_the_evidence_floor", "declaration.fields", "; ".join(misses)))

    # Every obligation an admitted constitution lists needs an admitted invariant that cites it (EN-1).
    cited = {r for b in closure.values() if b["envelope"]["kind"] == "platform_invariant"
             for r in b["declaration"]["requirement"]}
    for f in policy_files:
        b = blocks.get(f)
        if b is None or b["envelope"].get("identity") not in closure:
            continue
        if b["envelope"]["kind"] == "platform_constitution":
            uncited = [o for o in b["declaration"]["obligations"] if o not in cited]
            if uncited:
                result[f].append(("obligation_without_assertion", "declaration.obligations",
                                  f"no admitted invariant cites {', '.join(uncited)}"))
    refused_policy = report("closure (the policy that judges the proposal)", policy_files, result,
                            invariants_by_condition(closure), gaps)
    if refused_policy or profile not in closure or closure[profile]["envelope"]["kind"] != "platform_profile":
        why = f"{refused_policy} closure artifacts refused" if refused_policy else f"{profile} is not an admitted platform profile in the closure"
        print(f"\nclosure failure: {why}.")
        print("Construction refuses the whole proposal and judges no candidate (SM-4).")
        return 1

    index, result = settle(candidate_files, blocks, early, closure, policy_allowed=False)
    # A read surface answers the four questions, one of them about a named artifact (IN-6, IN-11).
    if "inspection_read_surface" in closure[profile]["declaration"]["facilities"]:
        reads = [b["declaration"] for i, b in index.items() if b["envelope"]["kind"] == "read_operation"]
        open_q = [q for q in ("what_it_contains", "what_governs_what", "what_it_determined", "what_it_is")
                  if q not in {r["answers"] for r in reads}]
        named = any(r["answers"] == "what_it_contains" and any(isinstance(d, dict) and d.get("holds") == "identity"
                    for d in r["inputs"].values()) for r in reads)
        open_q += [] if named else ["what it contains, about one named artifact"]
        if open_q:
            ro = [f for f in candidate_files if blocks.get(f, {}).get("envelope", {}).get("kind") == "read_operation"]
            for f in ro or candidate_files:
                result.setdefault(f, []).append(("read_surface_leaves_a_question_unanswered", "declaration.answers",
                                                 f"no admitted read operation answers {', '.join(open_q)}"))
    # A placement uses only the roles its governing environment profile allows (NP-6).
    for f in candidate_files:
        b = blocks.get(f)
        if b is None or b["envelope"].get("identity") not in index or b["envelope"]["kind"] != "placement":
            continue
        gov = b["envelope"]["governance"]["governed_by"]
        for g in gov if isinstance(gov, list) else []:
            if closure.get(g, {}).get("envelope", {}).get("kind") == "environment_profile":
                extra = [r for r in b["declaration"]["roles"] if r not in closure[g]["declaration"]["allows_roles"]]
                if extra:
                    result[f].append(("placement_role_outside_environment", "declaration.roles",
                                      f"{g} does not allow {', '.join(extra)}"))
    refused = report("\nproposal (the candidates the closure judges)", candidate_files, result,
                     invariants_by_condition(closure), gaps)
    print(f"\nclosure: {len(policy_files)} admitted · proposal: {len(candidate_files)} candidates, {refused} refused")
    if gaps:
        print("conditions no admitted invariant names:")
        for g in sorted(gaps):
            print(f"  {g}")
    return 1 if refused or gaps else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(Path(sys.argv[1])))

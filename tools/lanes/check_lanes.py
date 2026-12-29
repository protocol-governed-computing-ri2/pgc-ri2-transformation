"""Check every lane artifact against the machine-block definition and its kind definition.

This tool stands in for construction until the Rust construction exists. It reads a proposal,
checks each artifact the proposal lists, and names the rule behind each refusal. It reads no
file the proposal leaves out, so nothing enters by discovery (GC-4).

A proposal has two parts. The closure is the policy that judges: the claimed profile and every
policy artifact. The candidates are the behavior being judged. Policy judges behavior, so the tool
establishes the closure first. If any part of the closure is refused, the tool refuses the whole
proposal and judges no candidate (SM-4). A candidate of a policy kind is refused: a proposal never
carries the policy that judges it (SN-7). The rules live in the artifacts, not here:
  - the claimed profile names the kind vocabulary in `refers_to.kind_vocabulary` (KV-1);
  - the one constitution whose `defines` holds `machine_block` defines the machine block;
  - the vocabulary lists the kinds and names each kind's contract;
  - each kind definition defines its declaration;
  - each constitution row names the condition it refuses, in `refuses_when`.

The tool detects a condition, then finds every row whose `refuses_when` names it. It names a row by
its constitution and requirement, as in `platform::PPCN_GOVERNANCE_ONTOLOGY#GO-5`. When no row names a
condition, the tool reports a gap: a rule the authored set still has to write.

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
import importlib.util
import re
import sys
from pathlib import Path

# Set in main from the closure itself: the profile names the vocabulary, and the one constitution
# that defines `machine_block` supplies the machine-block definition. No identity is fixed here.
MACHINE_BLOCK = ""
VOCABULARY = ""
PROFILE = ""
PROPOSED: list = []
PROPOSER = None


def _load(name: str):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).resolve().parent.parent / "lib" / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


LANGUAGE = _load("condition_language")
DEFINITIONS = _load("definitions")

# The conditions this checker's own code reports: the field language's, and those of construction's
# own steps. Every other condition is data in a constitution. Conditions read the list as `built_in`.
# The value types fits() implements. The kind definition's `field_language` declares the same list.
HOLDS = sorted(["word", "text", "number", "yes_no", "identity", "kind", "digest", "requirement_id", "reference", "fragment", "field_path",
                "one_of", "fixed", "list", "mapping", "either", "field_definitions", "kind_declaration", "trust_decision"])

BUILT_IN = sorted([
    "reference_has_no_exact_match_in_index", "candidate_declares_no_identity", "kind_absent_or_unregistered",
    "envelope_field_missing_or_unlisted", "envelope_value_misfits_definition", "declaration_field_not_defined_by_kind",
    "declaration_value_misfits_contract", "block_part_missing_or_unlisted", "relation_count_wrong",
    "proposal_carries_policy_artifact", "candidate_differs_from_proposal", "candidate_has_no_block_or_more_than_one",
    "two_candidates_declare_one_identity", "reference_to_superseded_identity", "vocabulary_not_named_by_profile",
    # what construction alone reports: it looks a federation's members up in the store
    "pinned_members", "accepted_membership", "permitted_crossing", "duty_discharged",
    # and what it alone can compare: a release with the one before it
    "compatible_change",
])


def rule_env(admitted: dict) -> dict:
    """What a condition can read: the admitted set, the vocabulary, the claimed profile's identity,
    every candidate block the proposal lists, the proposal's proposer, the rank of the last track
    being judged (a genesis holds all three, so 2), and the conditions this checker reports itself."""
    return {"admitted": admitted, "vocab": admitted[VOCABULARY]["declaration"] if VOCABULARY in admitted else None,
            "vocabulary_id": VOCABULARY, "profile_id": PROFILE, "proposed": PROPOSED,
            "proposer": PROPOSER, "judged": 2, "built_in": BUILT_IN}


def apply_conditions(over: str, admitted: dict, subjects: list, files: list, blocks: dict, result: dict) -> dict:
    """Apply the conditions the admitted constitutions define for `over`, and add each finding to
    every file whose block carries the blamed identity. A finding on an artifact the proposal builds
    on has no file here, and comes back by identity."""
    beyond: dict[str, list] = {}
    for who, finding in LANGUAGE.apply(LANGUAGE.conditions_in(admitted, over), subjects, rule_env(admitted)):
        of = [f for f in files if blocks.get(f, {}).get("envelope", {}).get("identity") == who]
        for f in of:
            result.setdefault(f, []).append(finding)
        if not of:
            beyond.setdefault(who, []).append(finding)
    return beyond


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
    # a whole number: ASCII digits within the range the canonical form keeps exactly, as
    # construction reads one; anything else stays text (H15)
    if re.fullmatch(r"-?[0-9]+", s) and abs(int(s)) <= 2**53 - 1:
        return int(s)
    return s


def parse(lines: list[str], i: int = 0, indent: int = 0):
    if i < len(lines) and lines[i].startswith(" " * indent + "- "):
        out = []
        while i < len(lines) and lines[i].startswith(" " * indent + "- "):
            rest = lines[i][indent + 2:]
            if re.match(r"^[A-Za-z_][A-Za-z0-9_.]*:( |$)", rest):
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
    """A file's machine blocks. A person's `.md` file holds one fenced `yaml` block among its prose. A
    generated `.yaml` file is its machine block, under comment lines that no reader keeps."""
    text = path.read_text()
    if path.suffix == ".yaml":
        return ["".join(l for l in text.splitlines(keepends=True) if not l.startswith("#"))]
    return re.findall(r"^```yaml\n(.*?)^```", text, re.S | re.M)


def read_block(text: str) -> dict:
    lines = [l for l in text.splitlines() if l.strip()]
    return parse(lines)[0]


# ---------- the field language ----------

IDENT = re.compile(r"^[a-z_]+::[A-Z0-9_]+$")
# a requirement of the standard, such as ID-14, or a rule of the model, such as one_owner_per_transition
REQ = re.compile(r"^([A-Z]{2,3}-\d+[a-z]?|[a-z]+(_[a-z]+)+)$")
WORD = re.compile(r"^\S+$")
DIGEST = re.compile(r"^[0-9a-f]{64}$")


class Run:
    def __init__(self, artifacts: dict, candidates: set, kinds: set):
        self.artifacts, self.candidates, self.kinds = artifacts, candidates, kinds
        self.root: dict = {}  # the declaration being checked, for `listed_in`
        self.own = ""  # the namespace of the artifact being checked, for `crosses`
        self.needs: dict = {}  # what each value type needs beside `holds`, from the definition language
        self.named_by: dict = {}  # the field that names each type of fragment, by kind and type


def resolve(ident: str, d: dict, path: str, run: Run, found: list):
    """The admitted artifact `ident` names, when it is of a kind `d` allows. Otherwise a finding says why,
    except for a target another member holds, which the federation's manifest resolves."""
    target = run.artifacts.get(ident)
    want = d.get("to_kind", "any")
    want = want if isinstance(want, list) else [want]
    if target is None:
        if d.get("crosses") and ident.split("::")[0] not in (run.own, "platform"):
            return None
        found.append(("unresolved", path, f"{ident} was refused, so the index leaves it out" if ident in run.candidates else f"{ident} matches no identity"))
        return None
    if "any" not in want and target["envelope"]["kind"] not in want:
        found.append(("misfit", path, f"{ident} is a {target['envelope']['kind']}, not a {' or '.join(want)}"))
        return None
    return target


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
    elif h == "requirement_id":
        ok = isinstance(value, str) and bool(REQ.match(value))
    elif h == "reference":
        ok = isinstance(value, str) and bool(IDENT.match(value))
        if ok:
            resolve(value, d, path, run, found)
    elif h == "fragment":
        # the identity of the artifact that holds the fragment, `#`, the fragment's type, `/` and its name
        ident, _, rest = value.partition("#") if isinstance(value, str) else ("", "", "")
        typed, _, name = rest.partition("/")
        ok = bool(IDENT.match(ident) and typed == d["fragment"] and WORD.match(name)) and not {"#", "/"} & set(name)
        if ok:
            target = resolve(ident, d, path, run, found)
            if target is not None and name not in DEFINITIONS.follow(target.get("declaration"), run.named_by.get((target["envelope"]["kind"], typed), "")):
                found.append(("unresolved", path, f"{ident} holds no {typed} {name}"))
    elif h == "field_path":
        ok = isinstance(value, str) and DEFINITIONS.holds_field(run.root.get("fields") or {}, value)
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
        if ok and d.get("positioned"):
            positions(value, path, found)
            complete(value, path, run, found)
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


def positions(defs: dict, path: str, found: list) -> None:
    """Law O1: the definitions of one `fields` mapping hold positions 1 to n, each once, at every level."""
    got = [defs[k].get("position") for k in sorted(defs)]
    whole = all(isinstance(p, int) and not isinstance(p, bool) for p in got)
    if not whole or sorted(got) != list(range(1, len(got) + 1)):
        shown = ", ".join(str(p) if isinstance(p, int) and not isinstance(p, bool) else "none" if p is None else "other" for p in got)
        found.append(("misfit", path, f"O1: the positions here are {shown}, and {len(got)} fields take each number from 1 to {len(got)} once"))
    for k in sorted(defs):
        x = defs[k]
        for sub in [x] + [o for o in x.get("options") or [] if isinstance(o, dict)]:
            if isinstance(sub.get("fields"), dict):
                positions(sub["fields"], f"{path}.{k}.fields", found)


def complete(defs: dict, path: str, run: Run, found: list) -> None:
    """Each definition names a value type of the language, and gives everything that type needs. So every
    reference says which kind it points at and how many sources may reach one target."""
    for k in sorted(defs):
        for sub in [defs[k]] + [o for o in defs[k].get("options") or [] if isinstance(o, dict)]:
            for held in [sub.get("holds")] + ([sub.get("of")] if sub.get("holds") == "list" else []):
                if held not in run.needs:
                    found.append(("misfit", f"{path}.{k}", f"the definition uses an unknown holds {held!r}"))
                for n in run.needs.get(held, []):
                    if n not in sub:
                        found.append(("misfit", f"{path}.{k}", f"a {held} needs {n}, and the definition leaves it out"))
            if isinstance(sub.get("fields"), dict):
                complete(sub["fields"], f"{path}.{k}.fields", run, found)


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
    """Name the condition a finding shows. Constitution rows refuse conditions by these names."""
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
    entry_of = {e["kind"]: e for e in vocab["vocabulary"]}
    lane_of = {k: DEFINITIONS.lane(e) for k, e in entry_of.items()}
    registry = {e["kind"]: e["definition"] for e in vocab["registry"]}
    language = DEFINITIONS.language_of(vocab, lambda i: admitted[i]["declaration"] if i in admitted else None)
    machine_block = admitted[MACHINE_BLOCK]["declaration"]["defines"]["machine_block"]
    run = Run(admitted, candidates, kinds)
    run.needs = {e["holds"]: e["needs"] for e in language.get("field_language") or []}
    run.named_by = {(k, e["fragment"]): e["named_by"] for k, i in registry.items() if i in admitted for e in admitted[i]["declaration"].get("fragments") or []}
    block_rules = LANGUAGE.conditions_in(admitted, "block")
    env = rule_env(admitted)
    refusals: dict[Path, list] = {}
    for f, b in blocks.items():
        rs: list = []
        found: list = []
        fits_mapping(b, machine_block["fields"], "block", run, found)
        kind = b.get("envelope", {}).get("kind")
        if not policy_allowed and lane_of.get(kind) in POLICY_LANES:
            rs.append(("proposal_carries_policy_artifact", "block.envelope.kind", f"{kind} belongs to the {lane_of[kind]} lane, which judges the proposal"))
        # The conditions constitutions define for every block (the condition language).
        rs += [finding for _, finding in LANGUAGE.apply(block_rules, [b], env)]
        definition_id = registry.get(kind, "unlisted")
        if kind in kinds and entry_of[kind].get("level") == 0:
            found.append(("kind", "block.envelope.kind", f"a run produces a {kind}, and nobody authors one"))
        elif kind in kinds and definition_id not in admitted:
            found.append(("kind", "block.envelope.kind", f"{kind} has no admitted definition ({definition_id})"))
        elif kind in kinds and "declaration" in b:
            definition = admitted[definition_id]["declaration"]
            traced = tuple(f"declaration.{t}" for t in definition["trace_fields"])
            sub: list = []
            run.root = b["declaration"]
            run.own = str(b.get("envelope", {}).get("identity", "")).split("::")[0]
            fields = DEFINITIONS.shaped(definition["fields"], entry_of[kind].get("road", ""), language.get("trust_decision") or {})
            fits_mapping(b["declaration"], fields, "declaration", run, sub)
            found += [x for x in sub if not (x[0] == "unresolved" and x[1].startswith(traced))]
        rs += [(condition(k, path), path, detail) for k, path, detail in found]
        refusals[f] = rs
    return refusals


PROPOSAL_FIELDS = ("proposal", "name", "baseline", "proposed_by", "closure", "candidates")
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
    it. Check again until a round refuses nothing new. An artifact refused in one round stays refused,
    for the reasons that round found: two artifacts that rule each other out keep both findings.
    Return (index, refusals), or (None, reasons) when the machine-block definition or the vocabulary is
    not admitted."""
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
    found: dict = {}
    while True:
        late = check_round({f: b for f, b in group.items() if not found.get(f)}, admitted, known, policy_allowed)
        if late is None:
            # Name the row behind each reason, from the constitutions admitted so far (EN-12).
            by = rows_by_condition(admitted)
            reasons = []
            for anchor in (MACHINE_BLOCK, VOCABULARY):
                f = file_of.get(anchor)
                for cond, path, detail in sorted(early[f] + found.get(f, [])) if f else [("", "", "no admitted artifact declares it")]:
                    named = f"{by.get(cond, 'GAP: no admitted row')} · " if cond else ""
                    reasons.append(f"{anchor} · {named}{cond} {path}: {detail}")
            reasons.append("")
            reasons.append("The first round found these refusals, before they spread:")
            for f in files:
                for cond, path, detail in sorted(early[f] + first.get(f, [])):
                    reasons.append(f"  {f.name} · {by.get(cond, 'GAP: no admitted row')} · {cond} {path}: {detail}")
            return None, reasons
        if not first:
            first = late
        found |= {f: rs for f, rs in late.items() if rs}
        still = dict(base_index) | {i: b for i, b in admitted.items()
                                    if i in file_of and not found.get(file_of[i]) and not early[file_of[i]]}
        if len(still) == len(admitted):
            break
        admitted = still
    return admitted, {f: early[f] + found.get(f, []) for f in files}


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


def counted(index: dict, files: list, blocks: dict, result: dict) -> dict:
    """Each artifact that the wrong number of others reach, and each aggregate with the wrong number of
    members (`relation_count_wrong`). The counts judge the composition as proposed, so a candidate
    refused for a reason of its own still counts, and costs no other artifact a finding. A finding on a
    listed file joins that file's refusals. The rest concern artifacts the proposal builds on, and come
    back by identity."""
    index = {**{str(b.get("envelope", {}).get("identity")): b for b in PROPOSED}, **index}
    file_of = {blocks[f]["envelope"].get("identity"): f for f in files if f in blocks}
    beyond: dict[str, list] = {}
    if VOCABULARY in index:
        vocab = index[VOCABULARY]["declaration"]
        defined = {e["kind"]: e["definition"] for e in vocab["registry"]}
        loose = DEFINITIONS.loose_members(vocab, lambda k: index[defined[k]]["declaration"] if defined.get(k) in index else None)
        for who, detail in [(VOCABULARY, d) for d in loose] + DEFINITIONS.miscounts(index, vocab):
            finding = ("relation_count_wrong", "envelope.identity", detail)
            if who in file_of:
                result.setdefault(file_of[who], []).append(finding)
            else:
                beyond.setdefault(who, []).append(finding)
    return beyond


def report_beyond(beyond: dict, refused_by: dict, gaps: set) -> int:
    """The findings on artifacts the proposal builds on, by identity."""
    if beyond:
        print("\nthe composition, beyond the candidates")
    for who in sorted(beyond):
        print(f"  refused {who}")
        for cond, path, detail in sorted(beyond[who]):
            if cond not in refused_by:
                gaps.add(cond)
            print(f"            {refused_by.get(cond) or 'GAP: no admitted row'} · {cond}")
            print(f"              {path}: {detail}")
    return len(beyond)


def report(title: str, files: list, refusals: dict, refused_by: dict, gaps: set) -> int:
    print(title)
    for f in files:
        rs = refusals[f]
        print(("  ok      " if not rs else "  refused ") + f.name)
        for cond, path, detail in sorted(rs):
            inv = refused_by.get(cond)
            if inv is None:
                gaps.add(cond)
            print(f"            {inv or 'GAP: no admitted row'} · {cond}")
            print(f"              {path}: {detail}")
    return sum(bool(r) for r in refusals.values())


CONSTITUTIONS = ("platform_constitution", "domain_constitution")


def rows_by_condition(index: dict) -> dict:
    """Each condition, with every constitution row that names it, sorted and joined by ", ". Several
    rows may name one condition, and a refusal under it violates each of them. A row shows as
    `<constitution>#<requirement>`, with its title beside it."""
    by: dict = {}
    for i, b in index.items():
        if b["envelope"]["kind"] not in CONSTITUTIONS:
            continue
        for row in b["declaration"].get("enforcement") or []:
            if isinstance(row, dict) and "refuses_when" in row:
                at = f"{i}#{row['requirement']}"
                by.setdefault(row["refuses_when"], []).append(f"{at} ({row['title']})" if row.get("title") else at)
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
    global PROFILE, PROPOSED, PROPOSER
    PROFILE, PROPOSED = profile, [blocks[f] for f in candidate_files if f in blocks]
    PROPOSER = prop["proposed_by"]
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
    # The conditions constitutions define over the closure (the condition language).
    apply_conditions("closure", closure, list(closure.values()), policy_files, blocks, result)
    refused_policy = report("closure (the policy that judges the proposal)", policy_files, result,
                            rows_by_condition(closure), gaps)
    if refused_policy or profile not in closure or closure[profile]["envelope"]["kind"] != "platform_profile":
        why = f"{refused_policy} closure artifacts refused" if refused_policy else f"{profile} is not an admitted platform profile in the closure"
        print(f"\nclosure failure: {why}.")
        print("Construction refuses the whole proposal and judges no candidate (SM-4).")
        return 1

    index, result = settle(candidate_files, blocks, early, closure, policy_allowed=False)
    # The conditions constitutions define over the candidates (the condition language).
    beyond = apply_conditions("candidates", index, list(index.values()), candidate_files, blocks, result)
    for who, more in counted(index, candidate_files, blocks, result).items():
        beyond.setdefault(who, []).extend(more)
    refused = report("\nproposal (the candidates the closure judges)", candidate_files, result,
                     rows_by_condition(closure), gaps)
    refused += report_beyond(beyond, rows_by_condition(closure), gaps)
    print(f"\nclosure: {len(policy_files)} admitted · proposal: {len(candidate_files)} candidates, {refused} refused")
    if gaps:
        print("conditions no admitted row names:")
        for g in sorted(gaps):
            print(f"  {g}")
    return 1 if refused or gaps else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    try:
        sys.exit(main(Path(sys.argv[1])))
    except LANGUAGE.Fault as e:
        print(f"fault: {e}")
        sys.exit(1)

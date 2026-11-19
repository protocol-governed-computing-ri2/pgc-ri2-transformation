# PPCN_CONSTRUCTION_V0 — Constitution: construction

identity: `platform::PPCN_CONSTRUCTION_V0`

This constitution sets how construction decides what may run. Construction takes a proposal, decides
whether its candidates may exist together, and builds what will be sealed. It decides; it never
authors, repairs or runs anything.

| | |
|---|---|
| **Kind** | `platform_constitution`, code `PPCN` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Restates** | Governed Construction (`4a`) |
| **Obligations** | GC-1 to GC-15, every requirement of `4a` |
| **Standard revision** | `06749db` |
| **Applies to** | Artifacts in all four lanes |

## What it holds

**Construction considers only what a proposal lists.** A proposal names each candidate by identity
and by the digest of its bytes. Construction never looks in a folder for more.

**Construction decides admissibility, and only that.** It decides from declarations and governance
alone. It never runs a component and never judges whether the system is good enough.

**Construction refuses and never repairs.** A refusal leaves nothing behind that anyone could
accept.

**The same proposal always builds the same snapshot.** Construction reads nothing the proposal and
its closure leave out.

**Construction checks what it wrote against what it decided**, and refuses if they differ.

## Two forms of invariant

A row that names a condition gives a **refusal**: construction refuses every candidate that shows
the condition. A row without one gives a **property**. Most properties here say how construction
itself behaves, and their gap is `by_construction`. Conformance proves such a property by examining
construction's code, by varying what must not matter, or by re-deriving its output. No candidate
shows a property, so nothing is refused under one.

## How each requirement is enforced

**The machine block's `enforcement` holds one row for each requirement of part `4a`.** A row
names where the rule runs, and the condition the checker reports when it refuses. A row with no
condition names its gap instead: `pending` when a later activity or slice refuses it,
`by_construction` when construction's own code makes it hold, and `not_platform` when it binds
the standard. `tools/derive_assertions.py` turns each row into one invariant, named after its
requirement: the row for GC-1 gives `platform::PPIV_GC_1_V0`. Read each requirement
in part `4a` of the standard, at the revision this constitution names.

## Machine block

```yaml
envelope:
  identity: platform::PPCN_CONSTRUCTION_V0
  version: 0
  kind: platform_constitution
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  restates: 4a
  obligations: [GC-1, GC-2, GC-3, GC-4, GC-5, GC-6, GC-7, GC-8, GC-9, GC-10, GC-11, GC-12, GC-13, GC-14, GC-15]
  applies_to: [platform_policy, platform_behavior, domain_policy, domain_behavior]
  invariants:
    - platform::PPIV_GC_1_V0
    - platform::PPIV_GC_2_V0
    - platform::PPIV_GC_3_V0
    - platform::PPIV_GC_4_V0
    - platform::PPIV_GC_5_V0
    - platform::PPIV_GC_6_V0
    - platform::PPIV_GC_7_V0
    - platform::PPIV_GC_8_V0
    - platform::PPIV_GC_9_V0
    - platform::PPIV_GC_10_V0
    - platform::PPIV_GC_11_V0
    - platform::PPIV_GC_12_V0
    - platform::PPIV_GC_13_V0
    - platform::PPIV_GC_14_V0
    - platform::PPIV_GC_15_V0
  standard_revision: "06749db"
  enforcement:
    - {requirement: GC-1, title: "construction decides without running anything", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "none needed", reason: "Construction never runs a realization, so it cannot judge adequacy"}
    - {requirement: GC-2, title: "construction decides without running anything", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "none needed", reason: "Construction reads only declarations and governance"}
    - {requirement: GC-3, title: "each obligation relies only on earlier ones", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "parity: every refusal case", reason: "Construction's steps run in the standard's order. A later step never feeds an earlier one"}
    - {requirement: GC-4, title: "construction considers only what the proposal lists", checked: construction.admission, refuses_when: candidate_differs_from_proposal, evidence: observational}
    - {requirement: GC-5, title: "each obligation relies only on earlier ones", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "parity: every refusal case", reason: "Construction judges every candidate before it seals anything"}
    - {requirement: GC-6, title: "a refused construction leaves nothing behind", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "parity: every refusal case", reason: "A refused construction writes no snapshot"}
    - {requirement: GC-7, title: "construction refuses and never repairs", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "parity: every refusal case", reason: "Construction refuses and never repairs. No case produces a fixed-up snapshot"}
    - {requirement: GC-8, title: "construction adds no meaning and no authority", checked: construction.throughout, evidence: derivational, gap: pending, reason: "A condition is still to write. Refuse an authority or governed_by that names an artifact carrying provenance. Same rule as EV-13, EV-14 and GO-9"}
    - {requirement: GC-9, title: "the same proposal always builds the same snapshot", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "test to write", reason: "Same inputs, same identity. Test: construct twice and compare the bytes"}
    - {requirement: GC-10, title: "the same proposal always builds the same snapshot", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "parity: bytes differ from the proposal", reason: "Construction reads only the candidates the proposal lists, and its profile"}
    - {requirement: GC-11, title: "rules about the whole are checked over the whole", checked: construction.composition, evidence: structural, gap: by_construction, proof: "parity: every closure case", reason: "Closure conditions run once over the whole admitted closure"}
    - {requirement: GC-12, title: "every copy of one artifact matches", checked: construction.composition, refuses_when: two_candidates_declare_one_identity, evidence: observational, reason: "Construction refuses every second copy, which is stricter than requiring copies to agree. It claimed `copies_of_one_identity_differ`, which nothing evaluates"}
    - {requirement: GC-13, title: "what construction wrote matches what it decided", checked: construction.verification, evidence: derivational, gap: by_construction, proof: "test to write", reason: "Check: run acceptance on the snapshot right after sealing it. It claimed `materialized_differs_from_determined`, which nothing evaluates"}
    - {requirement: GC-14, title: "construction adds no meaning and no authority", checked: construction.throughout, evidence: derivational, gap: pending, reason: "Slice 1 has no attestation. It arrives with a signed profile"}
    - {requirement: GC-15, title: "every reachable outcome has an answer", checked: construction.structure, evidence: structural, gap: pending, reason: "Slice 1 has no composed steps. Same as CP-13. It claimed `reachable_outcome_has_no_answer`, which nothing evaluates"}
```

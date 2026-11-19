# PPCN_SEMANTIC_MODEL_V0 — Constitution: the semantic model

identity: `platform::PPCN_SEMANTIC_MODEL_V0`

This constitution sets what a governed change is. A proposal meets a governed state. A
determination, made under the closure, decides it. The change follows only from that decision, and
leaves evidence. Every activity on the platform has this shape: `determine(S, π, C)`.

| | |
|---|---|
| **Kind** | `platform_constitution`, code `PPCN` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Restates** | Semantic Model (`1b`) |
| **Obligations** | SM-1 to SM-12, with SM-5a, SM-7a and SM-7b, every requirement of `1b` |
| **Standard revision** | `06749db` |
| **Applies to** | Artifacts in all four lanes |

## What it holds

**Every change is a governed transition**, the declarations included.

**The decision comes before the change**, over the complete rule set its closure supplies. Evaluating
a rule changes nothing.

**Consequences compose by dominance.** Refuse beats constrain, and constrain beats admit. Where no
closure can be established, the answer is refuse.

**A refusal is total, and an admitted change never rests half applied.**

**The same state, proposal and closure always give the same determination**, and every
determination leaves evidence a stranger can check.

**Genesis meets its own rules and the profile it claims.** It is exempt from nothing.

Most of these rules already have an invariant in another constitution. The table names where each
one lives.

## How each requirement is enforced

**The machine block's `enforcement` holds one row for each requirement of part `1b`.** A row
names where the rule runs, and the condition the checker reports when it refuses. A row with no
condition names its gap instead: `pending` when a later activity or slice refuses it,
`by_construction` when construction's own code makes it hold, and `not_platform` when it binds
the standard. `tools/derive_assertions.py` turns each row into one invariant, named after its
requirement: the row for SM-1 gives `platform::PPIV_SM_1_V0`. Read each requirement
in part `1b` of the standard, at the revision this constitution names.

## Machine block

```yaml
envelope:
  identity: platform::PPCN_SEMANTIC_MODEL_V0
  version: 0
  kind: platform_constitution
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  restates: 1b
  obligations: [SM-1, SM-2, SM-3, SM-4, SM-5, SM-5a, SM-6, SM-7, SM-7a, SM-7b, SM-8, SM-9, SM-10, SM-11, SM-12]
  applies_to: [platform_policy, platform_behavior, domain_policy, domain_behavior]
  invariants:
    - platform::PPIV_SM_1_V0
    - platform::PPIV_SM_2_V0
    - platform::PPIV_SM_3_V0
    - platform::PPIV_SM_4_V0
    - platform::PPIV_SM_5_V0
    - platform::PPIV_SM_5A_V0
    - platform::PPIV_SM_6_V0
    - platform::PPIV_SM_7_V0
    - platform::PPIV_SM_7A_V0
    - platform::PPIV_SM_7B_V0
    - platform::PPIV_SM_8_V0
    - platform::PPIV_SM_9_V0
    - platform::PPIV_SM_10_V0
    - platform::PPIV_SM_11_V0
    - platform::PPIV_SM_12_V0
  standard_revision: "06749db"
  enforcement:
    - {requirement: SM-1, title: "every change is a governed transition", checked: construction.throughout, refuses_when: proposal_carries_policy_artifact, evidence: observational, reason: "Same as GS-7"}
    - {requirement: SM-2, title: "the decision comes before the change", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "parity: every refusal case", reason: "Same as AI-4"}
    - {requirement: SM-3, title: "every supplied rule runs, before its effect", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "parity: every refusal case", reason: "Same as EN-6"}
    - {requirement: SM-4, title: "a closure is complete before anything is judged", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "test to write", reason: "Same as CA-12"}
    - {requirement: SM-5, title: "rules compose by dominance, in any order", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "parity: every refusal case", reason: "Any finding refuses. No rule admits anything"}
    - {requirement: SM-5a, title: "rules compose by dominance, in any order", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "parity: every refusal case", reason: "Same as SM-5"}
    - {requirement: SM-6, title: "evaluating a rule changes nothing", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "none needed", reason: "The condition language has no way to change anything"}
    - {requirement: SM-7, title: "a refusal is total, final and never a warning", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "parity: every refusal case", reason: "Same as GC-6"}
    - {requirement: SM-7a, title: "an admitted change never rests half applied", checked: execution, evidence: structural, gap: pending, reason: "waits for execution"}
    - {requirement: SM-7b, title: "the decision comes before the change", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "parity: every refusal case", reason: "Construction builds the closure against the baseline it changes"}
    - {requirement: SM-8, title: "the record classification meets the evidence floor", checked: construction.composition, refuses_when: classification_misses_the_evidence_floor, evidence: observational}
    - {requirement: SM-9, title: "every change is a governed transition", checked: construction.throughout, refuses_when: proposal_carries_policy_artifact, evidence: observational, reason: "Same as GS-7"}
    - {requirement: SM-10, title: "only determinative content must repeat, and only it decides", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "test to write", reason: "Same as GC-9"}
    - {requirement: SM-11, title: "genesis meets its own rules and its profile", checked: construction.composition, evidence: structural, gap: by_construction, proof: "parity: clean genesis", reason: "Construction judges genesis against its own closure and its claimed profile"}
    - {requirement: SM-12, title: "a stranger can check every record", checked: construction.throughout, evidence: structural, gap: pending, reason: "Conformance checking arrives in slice 2"}
```

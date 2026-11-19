# PPCN_ARCHITECTURAL_INVARIANTS_V0 — Constitution: the architectural invariants

identity: `platform::PPCN_ARCHITECTURAL_INVARIANTS_V0`

This constitution restates the seventeen architectural invariants of the standard. They are the
consequences of the semantic model for how a platform is built. Most of them restate a rule that
another part also states, and a row's reason names that part where it matters.

| | |
|---|---|
| **Kind** | `platform_constitution`, code `PPCN` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Restates** | Architectural Invariants (`1c`) |
| **Obligations** | AI-1 to AI-17, every requirement of `1c` |
| **Standard revision** | `06749db` |
| **Applies to** | Artifacts in all four lanes |

## How each requirement is enforced

**The machine block's `enforcement` holds one row for each requirement of part `1c`.** A row
names where the rule runs, and the condition the checker reports when it refuses. A row with no
condition names its gap instead: `pending` when a later activity or slice refuses it,
`by_construction` when construction's own code makes it hold, and `not_platform` when it binds
the standard. `tools/derive_assertions.py` turns each row into one invariant, named after its
requirement: the row for AI-1 gives `platform::PPIV_AI_1_V0`. Read each requirement
in part `1c` of the standard, at the revision this constitution names.

## Machine block

```yaml
envelope:
  identity: platform::PPCN_ARCHITECTURAL_INVARIANTS_V0
  version: 0
  kind: platform_constitution
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  restates: 1c
  obligations: [AI-1, AI-2, AI-3, AI-4, AI-5, AI-6, AI-7, AI-8, AI-9, AI-10, AI-11, AI-12, AI-13, AI-14, AI-15, AI-16, AI-17]
  applies_to: [platform_policy, platform_behavior, domain_policy, domain_behavior]
  invariants:
    - platform::PPIV_AI_1_V0
    - platform::PPIV_AI_2_V0
    - platform::PPIV_AI_3_V0
    - platform::PPIV_AI_4_V0
    - platform::PPIV_AI_5_V0
    - platform::PPIV_AI_6_V0
    - platform::PPIV_AI_7_V0
    - platform::PPIV_AI_8_V0
    - platform::PPIV_AI_9_V0
    - platform::PPIV_AI_10_V0
    - platform::PPIV_AI_11_V0
    - platform::PPIV_AI_12_V0
    - platform::PPIV_AI_13_V0
    - platform::PPIV_AI_14_V0
    - platform::PPIV_AI_15_V0
    - platform::PPIV_AI_16_V0
    - platform::PPIV_AI_17_V0
  standard_revision: "06749db"
  enforcement:
    - {requirement: AI-1, title: "Behavior originates in declaration", checked: execution, evidence: structural, gap: pending, reason: "waits for execution"}
    - {requirement: AI-2, title: "No ambient authority", checked: construction.throughout, evidence: structural, gap: pending, reason: "Capabilities run at execution. Construction's part is CA-2 and CA-3"}
    - {requirement: AI-3, title: "The activities do not trade places", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "test to write", reason: "Construction, sealing and acceptance are separate commands, and none executes"}
    - {requirement: AI-4, title: "Determination precedes effect", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "parity: every refusal case", reason: "Construction seals only after it admits. A refused proposal leaves the state nothing_proceeded"}
    - {requirement: AI-5, title: "Resolution completes before what depends on it", checked: construction.declaration, refuses_when: declaration_value_misfits_contract, evidence: observational}
    - {requirement: AI-6, title: "Absence is not permission", checked: construction.throughout, refuses_when: kind_absent_or_unregistered, evidence: observational, reason: "Construction admits only listed kinds and fields. Anything unlisted is refused, never allowed by default"}
    - {requirement: AI-7, title: "Refusal dominates", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "parity: every refusal case", reason: "One finding refuses the whole proposal"}
    - {requirement: AI-8, title: "Refusal leaves no residue", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "parity: every refusal case", reason: "A refused proposal writes no snapshot, only its record"}
    - {requirement: AI-9, title: "Identity is derived, sealing is real", checked: sealing, evidence: structural, gap: by_construction, proof: "baseline: a tampered baseline", reason: "Sealing works out the identity from the canonical form, and acceptance computes it again"}
    - {requirement: AI-10, title: "Execution consumes a verified sealed representation", checked: acceptance, evidence: structural, gap: pending, reason: "Execution does not exist yet. Acceptance itself is SN-8 and SN-9. It claimed `snapshot_fails_an_acceptance_check`, which nothing evaluates"}
    - {requirement: AI-11, title: "Structure is complete before execution", checked: execution, evidence: structural, gap: pending, reason: "waits for execution"}
    - {requirement: AI-12, title: "Nothing enters by discovery", checked: construction.admission, refuses_when: candidate_differs_from_proposal, evidence: observational}
    - {requirement: AI-13, title: "Effects occur only through declared surfaces", checked: execution, evidence: structural, gap: pending, reason: "waits for execution"}
    - {requirement: AI-14, title: "Every determination is evidenced", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "parity: record checks", reason: "Construction writes one record per determination. Check: the record is optional today (--evidence); make it required"}
    - {requirement: AI-15, title: "Evidence is output only", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "test to write", reason: "Construction writes evidence/ and never reads it. Test: run with the folder missing and get the same result"}
    - {requirement: AI-16, title: "Evidence is checkable without its producer", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "parity: record checks", reason: "The Python reader checks every record that the Rust construction writes"}
    - {requirement: AI-17, title: "Change occurs only by governed transformation", checked: construction.throughout, refuses_when: identity_kept_while_canonical_form_changed, evidence: observational, reason: "A change in place is refused. Change goes through a proposal against a sealed baseline"}
```

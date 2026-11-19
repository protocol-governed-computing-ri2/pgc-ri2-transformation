# PPCN_PLATFORM_PROFILE_V0 — Constitution: the normative platform profile

identity: `platform::PPCN_PLATFORM_PROFILE_V0`

This constitution sets what a platform profile may do. A profile selects facilities, narrows them,
fills in the values the family leaves open, and names the claims it supports. It is written outside
the system that claims it. It narrows the family and never widens it.

| | |
|---|---|
| **Kind** | `platform_constitution`, code `PPCN` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Restates** | Normative Platform Profile (`6a`) |
| **Obligations** | NP-1 to NP-12, every requirement of `6a` |
| **Standard revision** | `06749db` |
| **Applies to** | Artifacts in all four lanes |

## What it holds

**A profile narrows the family and never widens it.** It adds no meaning and no facility.

**A profile decides every item its claims need**, and decides each one itself.

**A profile's own obligations are enforced**, each by an invariant that can refuse.

**A profile is written outside the system that claims it.** A change to its obligations takes a
new identity, and a derived profile names its base.

## How each requirement is enforced

**The machine block's `enforcement` holds one row for each requirement of part `6a`.** A row
names where the rule runs, and the condition the checker reports when it refuses. A row with no
condition names its gap instead: `pending` when a later activity or slice refuses it,
`by_construction` when construction's own code makes it hold, and `not_platform` when it binds
the standard. `tools/derive_assertions.py` turns each row into one invariant, named after its
requirement: the row for NP-1 gives `platform::PPIV_NP_1_V0`. Read each requirement
in part `6a` of the standard, at the revision this constitution names.

## Machine block

```yaml
envelope:
  identity: platform::PPCN_PLATFORM_PROFILE_V0
  version: 0
  kind: platform_constitution
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  restates: 6a
  obligations: [NP-1, NP-2, NP-3, NP-4, NP-5, NP-6, NP-7, NP-8, NP-9, NP-10, NP-11, NP-12]
  applies_to: [platform_policy, platform_behavior, domain_policy, domain_behavior]
  invariants:
    - platform::PPIV_NP_1_V0
    - platform::PPIV_NP_2_V0
    - platform::PPIV_NP_3_V0
    - platform::PPIV_NP_4_V0
    - platform::PPIV_NP_5_V0
    - platform::PPIV_NP_6_V0
    - platform::PPIV_NP_7_V0
    - platform::PPIV_NP_8_V0
    - platform::PPIV_NP_9_V0
    - platform::PPIV_NP_10_V0
    - platform::PPIV_NP_11_V0
    - platform::PPIV_NP_12_V0
  standard_revision: "06749db"
  enforcement:
    - {requirement: NP-1, title: "a profile narrows the family and never widens it", checked: construction.declaration, evidence: structural, gap: pending, reason: "Checking a profile against the whole family needs the master checklist (slice 2)"}
    - {requirement: NP-2, title: "a profile narrows the family and never widens it", checked: construction.declaration, evidence: structural, gap: pending, reason: "Same as NP-1"}
    - {requirement: NP-3, title: "a profile adds no meaning and no facility", checked: construction.declaration, evidence: structural, gap: pending, reason: "Same as NP-1"}
    - {requirement: NP-4, title: "a profile narrows the family and never widens it", checked: construction.declaration, evidence: structural, gap: not_platform, reason: "the text binds the standard"}
    - {requirement: NP-5, title: "a profile adds no meaning and no facility", checked: construction.declaration, evidence: structural, gap: pending, reason: "Same as NP-1"}
    - {requirement: NP-6, title: "a profile's own obligations are enforced", checked: construction.composition, refuses_when: placement_role_outside_environment, evidence: observational}
    - {requirement: NP-7, title: "a proposal never carries the policy that judges it", checked: construction.admission, refuses_when: proposal_carries_policy_artifact, evidence: observational}
    - {requirement: NP-8, title: "a profile decides every item its claims need", checked: construction.declaration, evidence: structural, gap: pending, reason: "The master checklist (slice 2) lists every deferred item"}
    - {requirement: NP-9, title: "an amendment never changes what an artifact means", checked: construction.admission, refuses_when: identity_kept_while_canonical_form_changed, evidence: observational}
    - {requirement: NP-10, title: "a derived profile names its base and narrows it", checked: construction.declaration, evidence: structural, gap: pending, reason: "Slice 1 has no derived profile"}
    - {requirement: NP-11, title: "a profile narrows the family and never widens it", checked: construction.declaration, evidence: structural, gap: pending, reason: "Same as NP-1"}
    - {requirement: NP-12, title: "a profile decides every item its claims need", checked: construction.declaration, evidence: structural, gap: pending, reason: "Same as NP-8"}
```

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
| **Applies to** | Artifacts in all four lanes |

## What it holds

**A profile narrows the family and never widens it.** It adds no meaning and no facility.

**A profile decides every item its claims need**, and decides each one itself.

**A profile's own obligations are enforced**, each by an invariant that can refuse.

**A profile is written outside the system that claims it.** A change to its obligations takes a
new identity, and a derived profile names its base.

## Its invariants

| Invariant | Requirement | Form | Rule |
|---|---|---|---|
| `platform::PPIV_PROFILE_NARROWS_ONLY_V0` | NP-1, NP-2, NP-4, NP-11 | Property | A profile narrows the family and never widens it |
| `platform::PPIV_PROFILE_ADDS_NO_MEANING_V0` | NP-3, NP-5 | Property | A profile adds no meaning and no facility |
| `platform::PPIV_PROFILE_OBLIGATIONS_ENFORCEABLE_V0` | NP-6 | Property | A profile's own obligations are enforced |
| `platform::PPIV_PROFILE_DECIDES_ITS_ITEMS_V0` | NP-8, NP-12 | Property | A profile decides every item its claims need |
| `platform::PPIV_DERIVED_PROFILE_NAMES_BASE_V0` | NP-10 | Property | A derived profile names its base and narrows it |
| `platform::PPIV_PROFILE_EXTERNAL_V0` | SN-7, NP-7, TR-15a | Refusal | A proposal never carries the policy that judges it. Held by `PPCN_SNAPSHOT_V0` |
| `platform::PPIV_AMENDMENT_KEEPS_SEMANTICS_V0` | SU-11, ID-5, NP-9 | Refusal | An amendment never changes what an artifact means. Held by `PPCN_SUPERSESSION_V0` |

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
    - platform::PPIV_PROFILE_NARROWS_ONLY_V0
    - platform::PPIV_PROFILE_ADDS_NO_MEANING_V0
    - platform::PPIV_PROFILE_OBLIGATIONS_ENFORCEABLE_V0
    - platform::PPIV_PROFILE_DECIDES_ITS_ITEMS_V0
    - platform::PPIV_DERIVED_PROFILE_NAMES_BASE_V0
```

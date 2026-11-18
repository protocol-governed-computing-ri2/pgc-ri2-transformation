# PPIV_GOVERNANCE_IS_ARTIFACT_V0 — Every governing element is an ordinary, governed artifact

identity: `platform::PPIV_GOVERNANCE_IS_ARTIFACT_V0`

**Every governing element is an artifact: admitted, identified and superseded like any other, and
governed itself. A change to one is a governed transition.** No rule sits outside the governance it
takes part in.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_GOVERNANCE_V0` |
| **Requirement** | GS-5, GS-6, GS-7 |
| **Form** | Property |
| **Proven by** | Observation and structure |
| **Checked** | Throughout construction |
| **Accepted by** | The platform architect |

## Why

A layer that governs everything except itself puts its own change outside governance, exactly where
governance is easiest to lose.

## How construction keeps it

Construction checks every policy artifact in the closure with the same checks it applies to
candidates. Each names its authority, and each change goes through a proposal.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Observation** | A planted defect in a closure artifact | Construction refuses it under the same invariant that would refuse it in a candidate |
| **Structural** | Construction's code | No governing element skips a check that a candidate must pass |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_GOVERNANCE_IS_ARTIFACT_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_GOVERNANCE_V0
  requirement: [GS-5, GS-6, GS-7]
  form: property
  checked: construction.throughout
  discharge:
    observational:
      shows: closure_defect_refused_like_a_candidate_defect
    structural:
      absent: governing_element_exempt_from_checks
```

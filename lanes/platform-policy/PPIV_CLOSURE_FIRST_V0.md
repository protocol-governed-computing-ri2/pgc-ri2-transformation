# PPIV_CLOSURE_FIRST_V0 — A closure is complete before anything is judged

identity: `platform::PPIV_CLOSURE_FIRST_V0`

**Construction establishes the whole closure, and can list every element in it, before it judges any
candidate. No element applies unless the closure holds it.** Where the closure cannot be
established, the determination is refuse. Not knowing what governs never counts as permission. This
holds whatever the cause, an unreachable node or a partition included.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_CLOSURE_AUTHORITY_V0` |
| **Requirement** | CA-10, CA-11, SM-4, AI-6, EE-7 |
| **Form** | Property |
| **Proven by** | Observation and structure |
| **Checked** | Throughout construction |
| **Accepted by** | The platform architect |

## Why

A determination against a half-built closure judges against rules that might still change. An
element that applies without being in the closure is governance nobody admitted.

## How construction keeps it

Construction settles the closure first. It judges candidates only against what the closure holds.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Observation** | A proposal whose closure holds a defect | Construction reports a closure failure and judges no candidate |
| **Structural** | Construction's code | No candidate is judged before the closure is settled, and no rule comes from outside it |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_CLOSURE_FIRST_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_CLOSURE_AUTHORITY_V0
  requirement: [CA-10, CA-11, SM-4, AI-6, EE-7]
  form: property
  checked: construction.throughout
  discharge:
    observational:
      shows: defective_closure_judges_no_candidate
    structural:
      absent: judgment_before_the_closure_is_settled
```

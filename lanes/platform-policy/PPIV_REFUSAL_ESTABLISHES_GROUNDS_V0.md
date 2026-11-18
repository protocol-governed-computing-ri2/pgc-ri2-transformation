# PPIV_REFUSAL_ESTABLISHES_GROUNDS_V0 — A refusal shows what refused what, and why

identity: `platform::PPIV_REFUSAL_ESTABLISHES_GROUNDS_V0`

**Every refusal record shows what was proposed, which invariant refused it and which requirement
that invariant enforces, the closure and authority it applied under, and that nothing went ahead.**
A record without these is not a refusal. The platform never delivers a refusal as a value it then
acts on. An outcome is never a refusal, whatever it is named.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_ENFORCEMENT_V0` |
| **Requirement** | EN-8, EN-14, EX-16 |
| **Form** | Property |
| **Proven by** | Observation and structure |
| **Checked** | At every determination |
| **Accepted by** | The platform architect |

## Why

A refusal that says only that something failed records an event. A checker must be able to check the
refusal, not just believe it.

## How construction keeps it

The determination record carries `input_ref`, `rules_supplied`, `results`, `closure` and
`resulting_state` on every refusal (`platform::PPEC_V0`).

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Observation** | Each refusal record from the planted cases | It names the proposal, the invariant, its requirement, the closure and authority, and shows that nothing went ahead |
| **Structural** | The platform's code | No path turns a refusal into a value that execution then acts on |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_REFUSAL_ESTABLISHES_GROUNDS_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_ENFORCEMENT_V0
  requirement: [EN-8, EN-14, EX-16]
  form: property
  checked: construction.throughout
  discharge:
    observational:
      shows: refusal_record_names_proposal_invariant_requirement_and_closure
    structural:
      absent: refusal_delivered_as_a_value_acted_on
```

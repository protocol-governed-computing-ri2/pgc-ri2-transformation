# PPIV_CAUSE_DISTINGUISHED_V0 — A rule refusal and a closure failure look different

identity: `platform::PPIV_CAUSE_DISTINGUISHED_V0`

**Every refusal record says which of two causes it had: a rule refused the proposal, or the closure
could not be established.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_ENFORCEMENT_V0` |
| **Requirement** | EN-9, CA-12 |
| **Form** | Property |
| **Proven by** | Observation and structure |
| **Checked** | At every determination |
| **Accepted by** | The platform architect |

## Why

The two need opposite fixes. A rule refusal asks the author to change the proposal. A closure
failure asks someone to declare what governs. Reporting them alike sends the author to fix the wrong
thing.

## How construction keeps it

The determination record's `consequence` holds either a rule refusal, naming the invariant, or a
closure failure.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Observation** | A proposal with a defect in a candidate, and another with a defect in the closure | The first records a rule refusal. The second records a closure failure and judges no candidate |
| **Structural** | Construction's code | A rule refusal and a closure failure write different record types, and no path writes one as the other |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_CAUSE_DISTINGUISHED_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_ENFORCEMENT_V0
  requirement: [EN-9, CA-12]
  form: property
  checked: construction.throughout
  discharge:
    observational:
      shows: rule_refusal_and_closure_failure_records_differ
    structural:
      absent: one_record_type_for_both_causes
```

# PPIV_REFUSALS_EVIDENCED_V0 — Refusals leave full evidence, and evidence decides nothing

identity: `platform::PPIV_REFUSALS_EVIDENCED_V0`

**A refusal leaves evidence as full as an admission. No determination reads earlier evidence to
decide.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_ENFORCEMENT_V0` |
| **Requirement** | EN-12, EN-13, EV-3, EV-4, AI-15 |
| **Form** | Property |
| **Proven by** | Observation and structure |
| **Checked** | At every determination |
| **Accepted by** | The platform architect |

## Why

A record of admissions alone shows work going ahead, not governance at work. A platform that refused
more gently because it refused recently would have made its history its governance.

## How construction keeps it

Every determination writes the same record shape, whatever its consequence. Determinations read the
closure and the proposal, never the evidence store.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Observation** | A refusal record and an admission record | Both hold every determinative field of `platform::PPEC_V0` |
| **Structural** | The platform's code | No path leads from the evidence store into a determination |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_REFUSALS_EVIDENCED_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_ENFORCEMENT_V0
  requirement: [EN-12, EN-13, EV-3, EV-4, AI-15]
  form: property
  checked: construction.throughout
  discharge:
    observational:
      shows: refusal_record_as_full_as_admission_record
    structural:
      absent: path_from_evidence_into_a_determination
```

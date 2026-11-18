# PPIV_CONTENT_CLASSIFIED_V0 — Only determinative content must repeat, and only it decides

identity: `platform::PPIV_CONTENT_CLASSIFIED_V0`

**The same state, proposal and closure always give the same determinative content. Observational
content may differ between runs, and no determination ever reads it.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_EVIDENCE_V0` |
| **Requirement** | EV-6, EV-7, SM-10 |
| **Form** | Property |
| **Proven by** | Structure and comparison |
| **Checked** | At every determination |
| **Accepted by** | The platform architect |

## Why

A checker replays a decision and compares the determinative content. If that content varied, the
decision varied. If an observational value could change a consequence, it would be an undeclared
input.

## How construction keeps it

Every determination reads the closure, the proposal and the captured inputs. None reads a field
`platform::PPEC_V0` classes as observational.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Comparative** | The same determination run twice, at another time on another node | Every determinative field matches. Only observational fields differ |
| **Structural** | The platform's code | No determination reads an observational field |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_CONTENT_CLASSIFIED_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_EVIDENCE_V0
  requirement: [EV-6, EV-7, SM-10]
  form: property
  checked: construction.throughout
  discharge:
    structural:
      absent: determination_reads_an_observational_field
    comparative:
      vary: time_node_and_environment_readings
      unchanged: every_determinative_field
```

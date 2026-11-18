# PPIV_EVIDENCE_AT_DETERMINATION_V0 — Evidence is written as the decision is made

identity: `platform::PPIV_EVIDENCE_AT_DETERMINATION_V0`

**Every determination writes its evidence as it decides. Nothing rebuilds a record afterwards.** The
consequence and its record are one value.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_EVIDENCE_V0` |
| **Requirement** | EV-2, AI-14, RT-8 |
| **Form** | Property |
| **Proven by** | Structure |
| **Checked** | At every determination |
| **Accepted by** | The platform architect |

## Why

A record rebuilt later records what someone believes happened. Only a record written as the decision
is made records what did happen.

## How construction keeps it

Each activity returns the consequence and the record together, as one value.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Structural** | The platform's code | No path writes a determination record after its determination returns, or rebuilds one from logs |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_EVIDENCE_AT_DETERMINATION_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_EVIDENCE_V0
  requirement: [EV-2, AI-14, RT-8]
  form: property
  checked: construction.throughout
  discharge:
    structural:
      absent: record_written_after_or_rebuilt_from_logs
```

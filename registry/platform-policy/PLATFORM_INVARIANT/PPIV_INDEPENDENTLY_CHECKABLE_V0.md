# PPIV_INDEPENDENTLY_CHECKABLE_V0 — A stranger can check every record

identity: `platform::PPIV_INDEPENDENTLY_CHECKABLE_V0`

**A checker with no access to the platform, and no reason to trust it, can establish what each
record says was decided.** The checker needs only the record, the sealed snapshot and the captured
inputs.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_EVIDENCE_V0` |
| **Requirement** | EV-16, SM-12, AI-16 |
| **Form** | Property |
| **Proven by** | Structure and re-derivation |
| **Checked** | At every determination |
| **Accepted by** | The platform architect |

## Why

A record that can be checked only by asking the system that wrote it is a claim by that system, not
evidence.

## How construction keeps it

Each record carries the closure and rules it was decided under, and names the snapshot that holds
them.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Derivational** | A determination record, the sealed snapshot and the captured inputs, on a machine that never ran the platform | A checker re-derives the same consequence |
| **Structural** | The checker's code | It queries no live system and rebuilds no environment |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_INDEPENDENTLY_CHECKABLE_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_EVIDENCE_V0
  requirement: [EV-16, SM-12, AI-16]
  form: property
  checked: construction.throughout
  discharge:
    structural:
      absent: check_that_queries_the_live_system
    derivational:
      rederive: consequence_from_record_snapshot_and_captured_inputs
```

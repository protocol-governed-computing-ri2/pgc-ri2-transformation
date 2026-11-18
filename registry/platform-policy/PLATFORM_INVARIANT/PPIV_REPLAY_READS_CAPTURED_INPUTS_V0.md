# PPIV_REPLAY_READS_CAPTURED_INPUTS_V0 — Replay reads captured inputs, never evidence

identity: `platform::PPIV_REPLAY_READS_CAPTURED_INPUTS_V0`

**Each captured input lives in its own record. The determination record names it, and replay reads
the captured-input record, never the evidence.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_EVIDENCE_V0` |
| **Requirement** | EV-18 |
| **Form** | Property |
| **Proven by** | Structure |
| **Checked** | At every run |
| **Accepted by** | The platform architect |

## Why

Evidence is output only. If replay read it, evidence would become an input, and a record could shape
the decision it records.

## How construction keeps it

Execution writes each captured input to its own record before it decides, and names that record in
`captured_inputs`.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Structural** | The replay code | It reads captured-input records and the snapshot, and nothing from the evidence store |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_REPLAY_READS_CAPTURED_INPUTS_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_EVIDENCE_V0
  requirement: [EV-18]
  form: property
  checked: execution
  discharge:
    structural:
      absent: replay_reads_the_evidence_store
```

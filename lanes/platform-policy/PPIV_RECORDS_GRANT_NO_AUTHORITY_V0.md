# PPIV_RECORDS_GRANT_NO_AUTHORITY_V0 — Evidence, attestation and provenance grant nothing

identity: `platform::PPIV_RECORDS_GRANT_NO_AUTHORITY_V0`

**Evidence, attestation and provenance never grant authority. Known provenance never proves
correctness.** Authority comes only from declarations someone accepted.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_EVIDENCE_V0` |
| **Requirement** | EV-13, EV-14 |
| **Form** | Property |
| **Proven by** | Structure |
| **Checked** | At every determination |
| **Accepted by** | The platform architect |

## Why

Each record tempts a shortcut: it happened, so it is allowed; it is vouched for, so it is
admissible; it came from an authoritative source, so it is authoritative. Each shortcut skips a
determination.

## How construction keeps it

Every rule check reads authority from the closure. None reads it from a record.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Structural** | The platform's code | No path reads authority from evidence, an attestation or provenance, or treats provenance as proof of correctness |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_RECORDS_GRANT_NO_AUTHORITY_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_EVIDENCE_V0
  requirement: [EV-13, EV-14]
  form: property
  checked: construction.throughout
  discharge:
    structural:
      absent: authority_read_from_evidence_attestation_or_provenance
```

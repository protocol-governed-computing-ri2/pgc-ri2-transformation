# PPIV_DOSSIER_IS_EVIDENCE_V0 — A dossier records a change and never joins the system

identity: `platform::PPIV_DOSSIER_IS_EVIDENCE_V0`

**A transformation is a governed transition from one baseline to the next. Its dossier is the
evidence of how the change was reached. No snapshot admits a dossier document, and no run executes
one.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_GOVERNED_TRANSFORMATION_V0` |
| **Requirement** | TR-1 |
| **Form** | Property |
| **Proven by** | Observation and structure |
| **Checked** | At every transformation, when its phases are judged |
| **Accepted by** | The platform architect |

## Why

A dossier that joined the system would govern the system it describes. The record of a decision
would become a second source of the decision.

## How construction keeps it

Dossier documents live in `dossiers/<system>/`, outside every lane, and carry no machine block. A
proposal lists lane artifacts only.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Observation** | A proposal that lists a checklist as a candidate | Construction refuses it under `platform::PPIV_SINGLE_BLOCK_V0`, because the checklist has no machine block |
| **Structural** | The transformation's and construction's code | No path admits, seals or executes a dossier document |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_DOSSIER_IS_EVIDENCE_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_GOVERNED_TRANSFORMATION_V0
  requirement: [TR-1]
  form: property
  checked: transformation
  discharge:
    observational:
      shows: dossier_document_as_candidate_is_refused
    structural:
      absent: dossier_document_in_a_snapshot
```

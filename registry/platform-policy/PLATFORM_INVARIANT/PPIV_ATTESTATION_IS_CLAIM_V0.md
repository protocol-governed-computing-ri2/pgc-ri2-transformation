# PPIV_ATTESTATION_IS_CLAIM_V0 — An attestation is a claim, never a proof

identity: `platform::PPIV_ATTESTATION_IS_CLAIM_V0`

**The platform treats an attestation as a claim by its party, never as proof of what it asserts.**
Where the platform can recompute something, it recomputes it.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_EVIDENCE_V0` |
| **Requirement** | EV-9 |
| **Form** | Property |
| **Proven by** | Observation and structure |
| **Checked** | At acceptance, before anything runs |
| **Accepted by** | The platform architect |

## Why

Treating an attestation as proof silently adopts the attesting party's judgment, and leaves the
platform unable to say what it relies on.

## How construction keeps it

Acceptance recomputes every digest from the bytes, even where an attestation covers it.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Observation** | A snapshot whose attested digest no longer matches its bytes | Acceptance refuses it under `platform::PPIV_ACCEPTANCE_VERIFIES_V0`. The attestation does not save it |
| **Structural** | Acceptance's code | No path skips a recomputation because an attestation covers it |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_ATTESTATION_IS_CLAIM_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_EVIDENCE_V0
  requirement: [EV-9]
  form: property
  checked: acceptance
  discharge:
    observational:
      shows: attested_but_changed_snapshot_is_refused
    structural:
      absent: recomputation_skipped_for_an_attestation
```

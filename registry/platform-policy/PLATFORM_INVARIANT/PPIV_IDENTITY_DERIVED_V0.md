# PPIV_IDENTITY_DERIVED_V0 — A snapshot's identity comes from its content

identity: `platform::PPIV_IDENTITY_DERIVED_V0`

**Sealing works out the snapshot's identity from its content, over every part. Nobody assigns,
chooses or carries an identity forward.** Two snapshots with one identity hold the same content.
The snapshot identity is a composite, so it changes whenever any part changes.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_SNAPSHOT_V0` |
| **Requirement** | SN-2, SN-3, ID-15, AI-9 |
| **Form** | Property |
| **Proven by** | Structure and re-derivation |
| **Checked** | At sealing |
| **Accepted by** | The platform architect |

## Why

An assigned identity says what the assigner intended. A derived identity says what is actually
there, and anyone holding the content can recompute it.

## How construction keeps it

Sealing computes the identity from the parts. No input to sealing names an identity.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Derivational** | A sealed snapshot | A checker recomputes the identity from every part, and gets the identity the snapshot bears |
| **Structural** | Sealing's code | No path assigns an identity or copies one from a predecessor |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_IDENTITY_DERIVED_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_SNAPSHOT_V0
  requirement: [SN-2, SN-3, ID-15, AI-9]
  form: property
  checked: sealing
  discharge:
    structural:
      absent: path_that_assigns_or_carries_forward_an_identity
    derivational:
      rederive: snapshot_identity_from_every_part
```

# PPIV_ATTESTATION_IDENTIFIED_V0 — An attestation names who, what and which property

identity: `platform::PPIV_ATTESTATION_IDENTIFIED_V0`

**Every attestation names the attesting party, its subject by identity, and the property it asserts.
Every chain of attestations ends in the trust root the profile names.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_EVIDENCE_V0` |
| **Requirement** | EV-8, EV-10 |
| **Form** | Property |
| **Proven by** | Observation and structure |
| **Checked** | At acceptance, before anything runs |
| **Accepted by** | The platform architect |

## Why

An attestation that leaves out its party, subject or property cannot be weighed. A chain that ends
nowhere establishes nothing, however long it is.

## How construction keeps it

The profile names its trust root in `trust_root`. A profile with `trust_root: none` admits no
attestation, so it has no chain to end.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Observation** | The local profile | It names its trust root as `none`, and the genesis snapshot carries no attestation |
| **Structural** | The platform's code | No path accepts an attestation that lacks a party, a subject or a property, or a chain that ends outside the named trust root |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_ATTESTATION_IDENTIFIED_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_EVIDENCE_V0
  requirement: [EV-8, EV-10]
  form: property
  checked: acceptance
  discharge:
    observational:
      shows: profile_names_its_trust_root
    structural:
      absent: attestation_without_party_subject_or_property
```

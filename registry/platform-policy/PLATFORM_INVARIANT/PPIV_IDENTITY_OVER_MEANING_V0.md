# PPIV_IDENTITY_OVER_MEANING_V0 — Identity and digests follow meaning, not form

identity: `platform::PPIV_IDENTITY_OVER_MEANING_V0`

**Identity, equality and every digest are worked out over the canonical form of the machine block.
Rewording prose, reformatting or reordering keys changes none of them.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_IDENTITY_V0` |
| **Requirement** | ID-3, MB-3 |
| **Form** | Property |
| **Proven by** | Structure and comparison |
| **Checked** | At construction, when it brings each meaning to one normal form |
| **Accepted by** | The platform architect |

## Why

If a change of form changed a digest, two artifacts that mean the same thing would look different,
and a harmless edit would look like a change of meaning.

## How construction keeps it

Construction computes every digest over `platform::PPPJ_CANONICAL_FORM_V0`, which leaves out prose
and formatting and sorts every key.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Comparative** | An artifact with its prose reworded, its YAML reindented and its keys reordered | Its canonical-form digest and the snapshot identity stay the same |
| **Structural** | Construction's code | No digest is computed over anything but the canonical form |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_IDENTITY_OVER_MEANING_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_IDENTITY_V0
  requirement: [ID-3, MB-3]
  form: property
  checked: construction.normalization
  discharge:
    structural:
      absent: digest_over_anything_but_the_canonical_form
    comparative:
      vary: prose_formatting_and_key_order
      unchanged: digests_and_identity
```

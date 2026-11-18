# PPIV_SELF_DESCRIBED_V0 — A snapshot says what it holds and what it claims

identity: `platform::PPIV_SELF_DESCRIBED_V0`

**Every snapshot carries a self-description: its identity, every part, each part's integrity value
and the whole's, its provenance, and the profile it claims. The self-description is itself a part,
and the identity covers it.** It declares which set the whole integrity value covers, and that set
leaves out the value itself.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_SNAPSHOT_V0` |
| **Requirement** | SN-5, SN-6, SN-14 |
| **Form** | Property |
| **Proven by** | Observation and re-derivation |
| **Checked** | At sealing |
| **Accepted by** | The platform architect |

## Why

A checker must learn what a snapshot holds and claims from the snapshot alone. If the
self-description sat outside the identity, its claims could change while the identity stayed the
same.

## How construction keeps it

Sealing writes the self-description as a part, then computes the identity over every part, the
self-description included.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Derivational** | A sealed snapshot | A checker rebuilds the list of parts and recomputes every integrity value from the declared covered set, and gets the values the self-description carries |
| **Observation** | The same snapshot with one word of its self-description changed | The identity changes |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_SELF_DESCRIBED_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_SNAPSHOT_V0
  requirement: [SN-5, SN-6, SN-14]
  form: property
  checked: sealing
  discharge:
    observational:
      shows: changing_the_self_description_changes_the_identity
    derivational:
      rederive: part_list_and_integrity_values_from_the_parts
```

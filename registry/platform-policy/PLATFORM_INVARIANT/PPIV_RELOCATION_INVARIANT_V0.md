# PPIV_RELOCATION_INVARIANT_V0 — Moving an artifact changes nothing about it

identity: `platform::PPIV_RELOCATION_INVARIANT_V0`

**An address is a way to reach an artifact, never a claim about what it is. Moving an artifact to
another file, folder or position changes no identity and no governance.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_IDENTITY_V0` |
| **Requirement** | ID-7, ID-8, ID-9, MB-6 |
| **Form** | Property |
| **Proven by** | Structure and comparison |
| **Checked** | Throughout construction |
| **Accepted by** | The platform architect |

## Why

Relocation is the decisive test (`4c` §10). A scheme that changes anything when a file moves has
been working out identity from the address, however it describes itself.

## How construction keeps it

The proposal pins each candidate by identity and digest. Construction reads the identity from the
block, and never from the file name or folder the proposal lists.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Comparative** | The same proposal with every file renamed and moved to other folders | Every identity, every determination and the snapshot identity stay the same |
| **Structural** | Construction's code | No path works out an identity, kind or governance from a file name, folder or position |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_RELOCATION_INVARIANT_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_IDENTITY_V0
  requirement: [ID-7, ID-8, ID-9, MB-6]
  form: property
  checked: construction.throughout
  discharge:
    structural:
      absent: identity_or_governance_from_an_address
    comparative:
      vary: file_names_folders_and_positions
      unchanged: identities_determinations_and_snapshot_identity
```

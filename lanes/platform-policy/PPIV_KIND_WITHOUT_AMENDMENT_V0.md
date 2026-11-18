# PPIV_KIND_WITHOUT_AMENDMENT_V0 — Adding a kind leaves the machine block alone

identity: `platform::PPIV_KIND_WITHOUT_AMENDMENT_V0`

**Adding a kind changes only the kind vocabulary and adds a kind contract. The machine-block
definition and the six categories stay the same.** A new kind only names the category it belongs to.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_MACHINE_BLOCK_V0` |
| **Requirement** | MB-14, GO-12 |
| **Form** | Property |
| **Proven by** | Observation and structure |
| **Checked** | Throughout construction |
| **Accepted by** | The platform architect |

## Why

If each new kind needed a change to the shape every artifact shares, the shared shape would belong
to no one, and every addition would re-judge every artifact.

## How construction keeps it

The machine-block definition holds no field for any particular kind. Each kind's fields live in its
own contract.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Observation** | The addition of `projection_contract` | It changed `platform::PPKV_V0` and added `platform::PPKC_PROJECTION_CONTRACT_V0`. `platform::PPCN_MACHINE_BLOCK_V0` did not change |
| **Structural** | The machine-block definition | It holds no field that belongs to one kind |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_KIND_WITHOUT_AMENDMENT_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_MACHINE_BLOCK_V0
  requirement: [MB-14, GO-12]
  form: property
  checked: construction.throughout
  discharge:
    observational:
      shows: adding_a_kind_left_the_machine_block_unchanged
    structural:
      absent: kind_specific_field_in_the_machine_block
```

# PPIV_NESTED_ELEMENTS_UNKINDED_V0 — Only artifacts carry a kind

identity: `platform::PPIV_NESTED_ELEMENTS_UNKINDED_V0`

**An element carries a kind only when it is an artifact in its own right. A field inside a
declaration never carries its own envelope or kind.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_MACHINE_BLOCK_V0` |
| **Requirement** | MB-15 |
| **Form** | Property |
| **Proven by** | Observation and structure |
| **Checked** | At construction, when it checks each declaration |
| **Accepted by** | The platform architect |

## Why

A nested element with its own kind would be an artifact hiding inside another one, admitted without
its own identity, contract or governance.

## How construction keeps it

The machine block has one envelope, at the top. No kind contract defines an envelope inside a
declaration.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Observation** | A declaration with a nested `envelope` holding a `kind` | Construction refuses it under `platform::PPIV_ELEMENT_OWNED_V0` |
| **Structural** | Every kind contract | None defines an envelope or a kind discriminator inside a declaration |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_NESTED_ELEMENTS_UNKINDED_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_MACHINE_BLOCK_V0
  requirement: [MB-15]
  form: property
  checked: construction.declaration
  discharge:
    observational:
      shows: nested_envelope_is_refused
    structural:
      absent: envelope_inside_a_declaration
```

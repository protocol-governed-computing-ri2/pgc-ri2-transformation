# PPIV_BINDING_DECLARED_V0 — A binding is declared and changes nothing

identity: `platform::PPIV_BINDING_DECLARED_V0`

**Each capability's binding to its realization is declared, by the digest of the component's bytes,
and resolves before anything dispatches to it. The binding never changes what the contract
declares.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_CAPABILITY_V0` |
| **Requirement** | CP-9 |
| **Form** | Property |
| **Proven by** | Observation and structure |
| **Checked** | At construction, when it resolves every reference |
| **Accepted by** | The platform architect |

## Why

A binding found at run time would let the platform run code nobody named. A binding that changed the
contract would let a realization rewrite its own interface.

## How construction keeps it

Construction resolves every binding to a component digest in the snapshot. The binding names only
the digest.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Structural** | Construction's and the runtime's code | No dispatch happens to an unresolved binding, and no binding carries a field the contract owns |
| **Observation** | A capability whose binding names a digest absent from the snapshot | Construction refuses it under `platform::PPIV_RESOLUTION_EXACT_V0` |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_BINDING_DECLARED_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_CAPABILITY_V0
  requirement: [CP-9]
  form: property
  checked: construction.resolution
  discharge:
    observational:
      shows: unresolved_binding_is_refused
    structural:
      absent: dispatch_before_binding_resolves
```

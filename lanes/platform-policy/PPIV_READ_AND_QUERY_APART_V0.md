# PPIV_READ_AND_QUERY_APART_V0 — A read operation says whether it reads or queries

identity: `platform::PPIV_READ_AND_QUERY_APART_V0`

**Every read operation declares its class. A read returns published material and computes no
relationship. A query derives its answer from declared structure only.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_INSPECTION_V0` |
| **Requirement** | IN-4, IN-5 |
| **Form** | Property |
| **Proven by** | Structure |
| **Checked** | At every read |
| **Accepted by** | The platform architect |

## Why

A read that computes a relationship is a query in disguise. It carries authority it never declared,
and a caller cannot tell which answers the system determined and which the inspection derived.

## How construction keeps it

`platform::PPKC_READ_OPERATION_V0` requires the class. The read tool runs a read as a lookup in one projection,
and a query as a traversal of declared structure.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Structural** | The read tool's code | A read holds no traversal or evaluation, and a query reads nothing beyond declared structure |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_READ_AND_QUERY_APART_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_INSPECTION_V0
  requirement: [IN-4, IN-5]
  form: property
  checked: inspection
  discharge:
    structural:
      absent: relationship_computed_by_a_read
```

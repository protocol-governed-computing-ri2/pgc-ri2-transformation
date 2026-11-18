# PPIV_CONCEPTS_SEPARATE_V0 — Authority, ownership, scope and concern stay apart

identity: `platform::PPIV_CONCEPTS_SEPARATE_V0`

**Authority, ownership, scope, concern, admission, inheritance and import each have their own place,
and construction never reads one from another.** A kind classifies an artifact. It never grants
authority over it. An element's semantic category neither sets nor changes what it governs.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_CLOSURE_AUTHORITY_V0` |
| **Requirement** | CA-1, CA-6, GS-9, GO-10 |
| **Form** | Property |
| **Proven by** | Structure |
| **Checked** | Throughout construction |
| **Accepted by** | The platform architect |

## Why

Each pair merged gives one answer to two questions: whoever wrote it governs it, or whatever reaches
a subject is entitled to it. After that, no check can tell them apart.

## How construction keeps it

Authority sits in `governance.authority`, the people in `proposed_by` and `accepted_by`, scope in a
constitution's `applies_to`, and concern in the kind. Admission is construction's determination.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Structural** | Construction's code | No path reads authority from a kind, a scope, a proposer or an acceptor |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_CONCEPTS_SEPARATE_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_CLOSURE_AUTHORITY_V0
  requirement: [CA-1, CA-6, GS-9, GO-10]
  form: property
  checked: construction.throughout
  discharge:
    structural:
      absent: one_concept_read_from_another
```

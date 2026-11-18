# PPIV_VOCABULARY_REVISION_GOVERNED_V0 — Kinds change only through a new vocabulary

identity: `platform::PPIV_VOCABULARY_REVISION_GOVERNED_V0`

**A kind enters, leaves or changes only through a new version of the vocabulary, accepted like any
other governed change. The profile selects the kinds. No code requires or adds one.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_KIND_VOCABULARY_V0` |
| **Requirement** | KV-6, KV-9 |
| **Form** | Property |
| **Proven by** | Observation and structure |
| **Checked** | Throughout construction |
| **Accepted by** | The platform architect |

## Why

A kind that exists because code recognizes it is a kind nobody declared. The standard requires no
particular kind, so every kind the platform admits is a choice its profile made and a person
accepted.

## How construction keeps it

Construction takes the list of kinds from the named vocabulary only. Checklist item A-2 seeds that
list.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Structural** | Construction's code | No path admits a kind the named vocabulary does not list |
| **Observation** | The addition of `projection_contract` | It changed the vocabulary and added a kind contract, and nothing else |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_VOCABULARY_REVISION_GOVERNED_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_KIND_VOCABULARY_V0
  requirement: [KV-6, KV-9]
  form: property
  checked: construction.throughout
  discharge:
    observational:
      shows: adding_a_kind_changed_only_the_vocabulary_and_a_contract
    structural:
      absent: kind_admitted_outside_the_vocabulary
```

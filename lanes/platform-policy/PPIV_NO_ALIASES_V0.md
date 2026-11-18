# PPIV_NO_ALIASES_V0 — A kind has one name

identity: `platform::PPIV_NO_ALIASES_V0`

**The vocabulary accepts no aliases. A kind has one canonical name, and construction never
translates another name into it.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_KIND_VOCABULARY_V0` |
| **Requirement** | KV-7 |
| **Form** | Property |
| **Proven by** | Observation and structure |
| **Checked** | Throughout construction |
| **Accepted by** | The platform architect |

## Why

Two names that both stay valid are two kinds that agree for now. Accepting none keeps every
artifact's kind exactly as written.

## How construction keeps it

`platform::PPKV_V0` declares `aliases: none`. Construction refuses any other name under
`platform::PPIV_KIND_DECLARED_V0`.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Observation** | A block that writes `kind: PPIV` or `kind: invariant` | Construction refuses it under `platform::PPIV_KIND_DECLARED_V0` |
| **Structural** | Construction's code | No path translates one kind name into another |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_NO_ALIASES_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_KIND_VOCABULARY_V0
  requirement: [KV-7]
  form: property
  checked: construction.throughout
  discharge:
    observational:
      shows: code_or_old_name_as_kind_is_refused
    structural:
      absent: alias_translation_path
```

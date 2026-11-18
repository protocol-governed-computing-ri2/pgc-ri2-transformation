# PPCN_KIND_VOCABULARY_V0 — Constitution: the kind vocabulary

identity: `platform::PPCN_KIND_VOCABULARY_V0`

This constitution sets how the platform decides which kinds of artifact exist. The profile names one
vocabulary. The vocabulary lists the kinds, and its registry names each kind's contract. Nothing
else admits a kind.

| | |
|---|---|
| **Kind** | `platform_constitution`, code `PPCN` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Restates** | Kind Vocabulary (`2d`) |
| **Obligations** | KV-1 to KV-10, every requirement of `2d` |
| **Applies to** | Artifacts in all four lanes |

## What it holds

**The profile names the one vocabulary in force.** Construction finds the vocabulary through the
profile, never by a fixed name.

**Only the vocabulary admits a kind.** The registry binds each admitted kind to its contract, and
invents none. The vocabulary and its registry must agree.

**A kind has one name**, and the envelope writes it in full. Construction never works one out from a
code or a convention.

**Kinds change only through a new vocabulary**, accepted like any other governed change. The
standard requires no particular kind. The profile chooses them.

**A new version needs a new meaning.** Rewriting how an artifact is written keeps its version.

## Its invariants

| Invariant | Requirement | Form | Rule |
|---|---|---|---|
| `platform::PPIV_VOCABULARY_NAMED_V0` | KV-1 | Refusal | The profile names the one vocabulary in force |
| `platform::PPIV_VOCABULARY_CONSISTENT_V0` | KV-3, GS-2 | Refusal | The vocabulary and its registry agree |
| `platform::PPIV_VERSION_FOLLOWS_MEANING_V0` | KV-8 | Refusal | A new version needs a new meaning |
| `platform::PPIV_VOCABULARY_REVISION_GOVERNED_V0` | KV-6, KV-9 | Property | Kinds change only through a new vocabulary |
| `platform::PPIV_NO_ALIASES_V0` | KV-7 | Property | A kind has one name |
| `platform::PPIV_KIND_DECLARED_V0` | MB-8, MB-9, KV-2, KV-4, KV-5 | Refusal | The envelope names one listed kind. Held by the machine-block constitution |
| `platform::PPIV_GOVERNANCE_ASSERTION_KEPT_V0` | MB-10, KV-10 | Refusal | A kind that must name its governance always does. Held by the machine-block constitution |

## Machine block

```yaml
envelope:
  identity: platform::PPCN_KIND_VOCABULARY_V0
  version: 0
  kind: platform_constitution
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  restates: 2d
  obligations: [KV-1, KV-2, KV-3, KV-4, KV-5, KV-6, KV-7, KV-8, KV-9, KV-10]
  applies_to: [platform_policy, platform_behavior, domain_policy, domain_behavior]
  invariants:
    - platform::PPIV_VOCABULARY_NAMED_V0
    - platform::PPIV_VOCABULARY_CONSISTENT_V0
    - platform::PPIV_VERSION_FOLLOWS_MEANING_V0
    - platform::PPIV_VOCABULARY_REVISION_GOVERNED_V0
    - platform::PPIV_NO_ALIASES_V0
```

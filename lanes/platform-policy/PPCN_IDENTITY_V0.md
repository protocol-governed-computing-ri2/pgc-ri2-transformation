# PPCN_IDENTITY_V0 — Constitution: identity

identity: `platform::PPCN_IDENTITY_V0`

This constitution sets how the platform knows what each thing is. Identity answers *what is this?*
Addressing answers *where is it?* The platform keeps the two apart. If a thing's location named it,
moving the thing would turn it into something else.

| | |
|---|---|
| **Kind** | `platform_constitution`, code `PPCN` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Restates** | Identity and Addressing (`4c`) |
| **Obligations** | ID-1 to ID-15, every requirement of `4c` |
| **Applies to** | Artifacts in all four lanes |

## What it holds

**Each artifact defines what it is.** The platform ignores file names and folder paths, reading only
the identity written inside the artifact itself.

**Each identity names exactly one thing.** When two artifacts carry the same identity, the platform
refuses both. It never picks one.

**Each reference finds exactly one thing, or the platform refuses it.** The platform looks the
identity up. It never searches, never takes the closest match, and never falls back to a default.

## Why the platform needs this

Every other rule depends on identity. A rule about `DBWF_CREATE_WALLET_V1` means nothing if the
platform can mistake which artifact that is. Evidence that names an identity proves nothing if two
things can carry it. So construction checks identity first, before any other rule.

## Its invariants

| Invariant | Requirement | Rule |
|---|---|---|
| `platform::PPIV_IDENTITY_DECLARED_V0` | ID-1, ID-2 | Each artifact declares its own identity |
| `platform::PPIV_IDENTITY_UNIQUE_V0` | ID-4 | Each identity belongs to one artifact |
| `platform::PPIV_RESOLUTION_EXACT_V0` | ID-14, ID-10, ID-13 | Each reference matches one identity exactly |
| `platform::PPIV_IDENTITY_OVER_MEANING_V0` | ID-3, MB-3 | Identity and digests follow meaning, not form |
| `platform::PPIV_RELOCATION_INVARIANT_V0` | ID-7, ID-8, ID-9, MB-6 | Moving an artifact changes nothing about it |
| `platform::PPIV_NO_ORDER_FROM_IDENTITY_V0` | ID-6 | Identities carry no order |
| `platform::PPIV_NAMESPACE_CARRIES_NOTHING_V0` | ID-12, MB-7, GO-11 | A namespace names, and grants nothing |

## Machine block

```yaml
envelope:
  identity: platform::PPCN_IDENTITY_V0
  version: 0
  kind: platform_constitution
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  restates: 4c
  obligations: [ID-1, ID-2, ID-3, ID-4, ID-5, ID-6, ID-7, ID-8, ID-9, ID-10, ID-11, ID-12, ID-13, ID-14, ID-15]
  applies_to: [platform_policy, platform_behavior, domain_policy, domain_behavior]
  invariants:
    - platform::PPIV_IDENTITY_DECLARED_V0
    - platform::PPIV_IDENTITY_UNIQUE_V0
    - platform::PPIV_RESOLUTION_EXACT_V0
    - platform::PPIV_IDENTITY_OVER_MEANING_V0
    - platform::PPIV_RELOCATION_INVARIANT_V0
    - platform::PPIV_NO_ORDER_FROM_IDENTITY_V0
    - platform::PPIV_NAMESPACE_CARRIES_NOTHING_V0
```

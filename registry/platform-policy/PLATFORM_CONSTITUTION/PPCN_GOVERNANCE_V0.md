# PPCN_GOVERNANCE_V0 — Constitution: governance

identity: `platform::PPCN_GOVERNANCE_V0`

This constitution sets what governance is on this platform. Governance is a declared relation
between a governing element and a subject. Both ends must agree. Only what is authorized exists, and
the rules are ordinary artifacts, governed like everything else.

| | |
|---|---|
| **Kind** | `platform_constitution`, code `PPCN` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Restates** | Governance Standard (`2a`) |
| **Obligations** | GS-1 to GS-9, every requirement of `2a` |
| **Applies to** | Artifacts in all four lanes |

## What it holds

**A governing relation exists only by declaration**, and both of its ends must agree.

**Nothing exists that was not authorized.** Construction settles what may exist. Later
determinations settle what may happen now.

**Every rule is an ordinary artifact**: admitted, identified, superseded and governed like any other.

**Rules compose by dominance, in any order.** Refuse dominates constrain, and constrain dominates
admit.

## Its invariants

| Invariant | Requirement | Form | Rule |
|---|---|---|---|
| `platform::PPIV_BOTH_ENDS_AGREE_V0` | GS-2 | Refusal | Both ends of a governing relation agree |
| `platform::PPIV_RELATION_DECLARED_V0` | GS-1, AI-2 | Property | A governing relation exists only by declaration |
| `platform::PPIV_POSITIVE_AUTHORIZATION_V0` | GS-3 | Property | Nothing exists that was not authorized |
| `platform::PPIV_AUTHORIZATION_NOT_PROHIBITION_V0` | GS-4, AI-3 | Property | Authorization decides existence, prohibition decides occurrence |
| `platform::PPIV_GOVERNANCE_IS_ARTIFACT_V0` | GS-5, GS-6, GS-7 | Property | Every governing element is an ordinary, governed artifact |
| `platform::PPIV_DOMINANCE_COMPOSITION_V0` | GS-8, SM-5, SM-5a, AI-7 | Property | Rules compose by dominance, in any order |
| `platform::PPIV_CONCEPTS_SEPARATE_V0` | CA-1, CA-6, GS-9, GO-10 | Property | Authority, ownership, scope and concern stay apart. Held by the closure-and-authority constitution |

## Machine block

```yaml
envelope:
  identity: platform::PPCN_GOVERNANCE_V0
  version: 0
  kind: platform_constitution
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  restates: 2a
  obligations: [GS-1, GS-2, GS-3, GS-4, GS-5, GS-6, GS-7, GS-8, GS-9]
  applies_to: [platform_policy, platform_behavior, domain_policy, domain_behavior]
  invariants:
    - platform::PPIV_BOTH_ENDS_AGREE_V0
    - platform::PPIV_RELATION_DECLARED_V0
    - platform::PPIV_POSITIVE_AUTHORIZATION_V0
    - platform::PPIV_AUTHORIZATION_NOT_PROHIBITION_V0
    - platform::PPIV_GOVERNANCE_IS_ARTIFACT_V0
    - platform::PPIV_DOMINANCE_COMPOSITION_V0
```

# PPCN_CLOSURE_AUTHORITY_V0 — Constitution: governance closure and authority

identity: `platform::PPCN_CLOSURE_AUTHORITY_V0`

This constitution sets who may decide, and what governs each artifact. An authority exists only by
a declared act. Each artifact names the authority that governs it, and that authority must govern
its kind. Construction settles the whole closure before it judges anything.

| | |
|---|---|
| **Kind** | `platform_constitution`, code `PPCN` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Restates** | Governance Closure & Authority (`2e`) |
| **Obligations** | CA-1 to CA-12, every requirement of `2e` |
| **Applies to** | Artifacts in all four lanes |

## What it holds

**An authority exists only by a declared act.** Each `authority` artifact answers the five questions
of `2e` §3.2. At genesis, the owner is the one root authority. It constitutes the platform authority.

**Each authority has decisions of its own**, and governs only the kinds in its jurisdiction.

**The profile's authority is not the platform's.** The owner accepts the profiles. The platform
authority builds the platform the profiles judge.

**A scope is a stated set**, and governance moves only by declaration: never by folder, namespace
or lane.

**A closure is complete before anything is judged.** When it cannot be established, construction
refuses, and says so differently from a rule refusal.

## Its invariants

| Invariant | Requirement | Form | Rule |
|---|---|---|---|
| `platform::PPIV_AUTHORITY_CONSTITUTED_V0` | CA-2, CA-3 | Refusal | Every authority comes from a declared act |
| `platform::PPIV_JURISDICTION_EXCLUSIVE_V0` | CA-3 | Refusal | Each authority has decisions of its own |
| `platform::PPIV_AUTHORITY_HAS_JURISDICTION_V0` | CA-11, CA-2 | Refusal | An artifact's authority governs its kind |
| `platform::PPIV_PROFILE_AUTHORITY_DISTINCT_V0` | CA-4 | Refusal | The profile's authority is not the platform's |
| `platform::PPIV_CONCEPTS_SEPARATE_V0` | CA-1, CA-6, GS-9, GO-10 | Property | Authority, ownership, scope and concern stay apart |
| `platform::PPIV_DELEGATION_BOUNDED_V0` | CA-5 | Property | No delegation exceeds its source |
| `platform::PPIV_SCOPE_STATED_V0` | CA-7 | Property | A scope is a stated set |
| `platform::PPIV_INHERITANCE_AND_IMPORT_DECLARED_V0` | CA-8, CA-9 | Property | Governance moves only by declaration |
| `platform::PPIV_CLOSURE_FIRST_V0` | CA-10, CA-11, SM-4, AI-6, EE-7 | Property | A closure is complete before anything is judged |
| `platform::PPIV_CAUSE_DISTINGUISHED_V0` | EN-9, CA-12 | Property | A rule refusal and a closure failure look different. Held by the enforcement constitution |

## Machine block

```yaml
envelope:
  identity: platform::PPCN_CLOSURE_AUTHORITY_V0
  version: 0
  kind: platform_constitution
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  restates: 2e
  obligations: [CA-1, CA-2, CA-3, CA-4, CA-5, CA-6, CA-7, CA-8, CA-9, CA-10, CA-11, CA-12]
  applies_to: [platform_policy, platform_behavior, domain_policy, domain_behavior]
  invariants:
    - platform::PPIV_AUTHORITY_CONSTITUTED_V0
    - platform::PPIV_JURISDICTION_EXCLUSIVE_V0
    - platform::PPIV_AUTHORITY_HAS_JURISDICTION_V0
    - platform::PPIV_PROFILE_AUTHORITY_DISTINCT_V0
    - platform::PPIV_CONCEPTS_SEPARATE_V0
    - platform::PPIV_DELEGATION_BOUNDED_V0
    - platform::PPIV_SCOPE_STATED_V0
    - platform::PPIV_INHERITANCE_AND_IMPORT_DECLARED_V0
    - platform::PPIV_CLOSURE_FIRST_V0
```

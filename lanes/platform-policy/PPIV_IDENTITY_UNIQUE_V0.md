# PPIV_IDENTITY_UNIQUE_V0 — Each identity belongs to one artifact

identity: `platform::PPIV_IDENTITY_UNIQUE_V0`

**Construction admits each identity once. When two artifacts declare the same identity, construction
refuses the whole set.** It never keeps the newer one, the first one, or the one whose content
matches.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_IDENTITY_V0` |
| **Requirement** | ID-4 |
| **Obligation class** | Structural: construction checks the whole set of artifacts at once |
| **Checked** | At construction, over the whole set, before it resolves any reference |
| **Accepted by** | The platform architect |

## Why

A reference names an identity. If two artifacts carry it, the reference could mean either one, and
nothing shows which. Keeping the newer or the first one would let file order decide what the
platform does. Identical copies count too: the next edit to one copy makes the two differ, and
nobody notices.

## How it refuses

Construction refuses the set and names every artifact that carries the repeated identity. It seals
nothing.

## Evidence that it can refuse

| Case | Input | Expected |
|---|---|---|
| **Admitted** | Two artifacts that declare `platform::PPNP_LOCAL_UNSIGNED_V0` and `platform::PPEP_LOCAL_UNSIGNED_V0` | Construction admits both |
| **Refused** | Two artifacts that both declare `platform::PPNP_LOCAL_UNSIGNED_V0`, with different evidence retention | Construction refuses the set. The record names both artifacts |
| **Refused, identical copy** | The same artifact saved twice, byte for byte | Construction refuses the set. A copy is still a second artifact |
| **Mutation** | We change construction to keep the most recently modified artifact | Construction now admits both refused cases. This shows the invariant does the refusing |
| **Attribution** | Each refused case's refusal record | It names `platform::PPIV_IDENTITY_UNIQUE_V0`, and no other invariant |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_IDENTITY_UNIQUE_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform_authority
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_IDENTITY_V0
  requirement: [ID-4]
  obligation_class: structural
  checked: construction.composition
  refuses_when: two_candidates_declare_one_identity
  evidence:
    admitted: distinct_identities
    refused:
      - same_identity_different_content
      - same_identity_identical_copy
    mutation: keep_most_recent_candidate
    attribution: refusal_record_names_this_invariant
```

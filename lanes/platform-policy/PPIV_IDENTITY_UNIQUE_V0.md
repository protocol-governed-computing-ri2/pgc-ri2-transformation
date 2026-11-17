# PPIV_IDENTITY_UNIQUE_V0 — One identity, one thing

identity: `platform::PPIV_IDENTITY_UNIQUE_V0`

**Construction never admits two artifacts that bear the same identity.** Where two candidates
declare one identity, construction refuses the composition. It never picks one by recency, by
position, or because their content happens to match.

| | |
|---|---|
| **Kind** | `PPIV`, invariant |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_IDENTITY_V0` |
| **Requirement** | ID-4 |
| **Obligation class** | Structural: a finite check over the whole candidate set |
| **Checked** | At construction, over the whole composition, before any reference is resolved |
| **Accepted by** | The platform architect |

## Why

A reference names an identity. If two artifacts bear it, the reference means either one, and nothing
can show which. Choosing the newer or the first one found would let the order of files decide what
the platform does. A copy is no exception: two identical copies are still two admitted things, and
the next edit to one of them makes them differ without anyone noticing.

## How it refuses

Construction refuses the composition and names every candidate that declares the duplicated
identity. Nothing is sealed.

## Evidence that it can refuse

| Case | Input | Expected |
|---|---|---|
| **Admitted** | Two artifacts declaring `platform::PPNP_LOCAL_UNSIGNED_V0` and `platform::PPEP_LOCAL_UNSIGNED_V0` | Both admitted |
| **Refused** | Two artifacts both declaring `platform::PPNP_LOCAL_UNSIGNED_V0`, with different evidence retention | Refused. The record names both candidates |
| **Refused, identical copy** | The same artifact stored twice, byte for byte | Refused. A copy is still a second admitted thing |
| **Mutation** | Construction changed to keep the most recently modified candidate | Both refused cases are admitted. So this invariant is what refuses them |
| **Attribution** | Each refused case's refusal record | Names `platform::PPIV_IDENTITY_UNIQUE_V0`, not another invariant |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_IDENTITY_UNIQUE_V0
  version: 0
  kind: PPIV
  governance:
    authority: platform_authority
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_IDENTITY_V0
  requirement: ID-4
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

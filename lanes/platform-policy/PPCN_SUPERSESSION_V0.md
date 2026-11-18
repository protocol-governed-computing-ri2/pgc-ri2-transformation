# PPCN_SUPERSESSION_V0 — Constitution: supersession

identity: `platform::PPCN_SUPERSESSION_V0`

This constitution sets how one artifact retires another. A successor declares the artifact it
supersedes. From then on, nothing may name the predecessor, execution no longer reaches it, and the
record still keeps it.

| | |
|---|---|
| **Kind** | `platform_constitution`, code `PPCN` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Restates** | Supersession (`4e`) |
| **Obligations** | SU-1 to SU-12, every requirement of `4e` |
| **Applies to** | Artifacts in all four lanes |

## What it holds

**The successor declares the supersession once**, in the `supersedes` field of its envelope's
governance.

**Supersession never moves a reference.** A reference keeps naming its exact identity.

**Nothing names a superseded artifact** except the successor's declaration. Retiring an artifact is
complete only when every referrer names the successor.

**A superseded artifact leaves execution and stays in the record.** No mechanism deletes it. Only a
person deletes it, through a governed transformation, when nothing still depends on it.

**An amendment keeps meaning.** A change to what an artifact means takes a new identity.

Supersession is optional. Most changes amend in place. A designer chooses supersession when the old
identity must stay distinct: when something claimed it, ran under it, or must name it later.

## Its invariants

| Invariant | Requirement | Form | Rule |
|---|---|---|---|
| `platform::PPIV_REFERENTIAL_CLOSURE_V0` | SU-5, SU-6 | Refusal | Nothing refers to a superseded artifact |
| `platform::PPIV_AMENDMENT_KEEPS_SEMANTICS_V0` | SU-11, ID-5, NP-9 | Refusal | An amendment never changes what an artifact means |
| `platform::PPIV_NOT_REDIRECTION_V0` | SU-1, SU-2 | Property | Supersession never moves a reference |
| `platform::PPIV_DECLARED_ON_SUCCESSOR_V0` | SU-3, SU-4 | Property | Only the successor records a supersession |
| `platform::PPIV_UNREACHABLE_BUT_RETAINED_V0` | SU-7 | Property | A superseded artifact leaves execution and stays in the record |
| `platform::PPIV_NO_MECHANISM_DELETES_V0` | SU-8, SU-12 | Property | Only a recorded human decision deletes |
| `platform::PPIV_BLAST_RADIUS_DETERMINED_V0` | SU-9 | Property | A supersession lists everything it invalidates |
| `platform::PPIV_NO_RETROACTIVE_CLAIMS_V0` | SU-10 | Property | A superseded profile leaves past claims as they were |

## Machine block

```yaml
envelope:
  identity: platform::PPCN_SUPERSESSION_V0
  version: 0
  kind: platform_constitution
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  restates: 4e
  obligations: [SU-1, SU-2, SU-3, SU-4, SU-5, SU-6, SU-7, SU-8, SU-9, SU-10, SU-11, SU-12]
  applies_to: [platform_policy, platform_behavior, domain_policy, domain_behavior]
  invariants:
    - platform::PPIV_REFERENTIAL_CLOSURE_V0
    - platform::PPIV_AMENDMENT_KEEPS_SEMANTICS_V0
    - platform::PPIV_NOT_REDIRECTION_V0
    - platform::PPIV_DECLARED_ON_SUCCESSOR_V0
    - platform::PPIV_UNREACHABLE_BUT_RETAINED_V0
    - platform::PPIV_NO_MECHANISM_DELETES_V0
    - platform::PPIV_BLAST_RADIUS_DETERMINED_V0
    - platform::PPIV_NO_RETROACTIVE_CLAIMS_V0
```

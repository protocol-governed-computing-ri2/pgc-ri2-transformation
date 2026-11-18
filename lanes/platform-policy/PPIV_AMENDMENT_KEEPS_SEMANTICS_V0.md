# PPIV_AMENDMENT_KEEPS_SEMANTICS_V0 — An amendment never changes what an artifact means

identity: `platform::PPIV_AMENDMENT_KEEPS_SEMANTICS_V0`

**An artifact that keeps its identity keeps its canonical form. Construction refuses a candidate
whose identity is already in the baseline with a different canonical form.** A change to what an
artifact means takes a new identity. A change to a profile's obligations therefore takes a new
profile identity.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_SUPERSESSION_V0` |
| **Requirement** | SU-11, ID-5, NP-9 |
| **Form** | Refusal |
| **Proven by** | Observation |
| **Checked** | At construction, when it admits the candidates |
| **Accepted by** | The platform architect |

## Why

Every reference to an identity was admitted against what that identity meant. If the meaning changed
under the same identity, every one of those references would point at something it was never checked
against. Rewording prose changes no canonical form, so it stays an amendment.

## How it refuses

Construction compares each candidate's canonical-form digest with the baseline's digest for the same
identity, and refuses a mismatch. The record shows both digests.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Admitted** | A candidate that rewords the prose of an artifact in the baseline | Construction admits it. The canonical form is unchanged |
| **Refused** | A candidate that changes one declaration field under the same identity | Construction refuses it. The record shows both digests |
| **Mutation** | We change construction to compare identities only | Construction now admits the refused case. This shows the invariant does the refusing |
| **Attribution** | The refused case's refusal record | It names `platform::PPIV_AMENDMENT_KEEPS_SEMANTICS_V0`, and no other invariant |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_AMENDMENT_KEEPS_SEMANTICS_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_SUPERSESSION_V0
  requirement: [SU-11, ID-5, NP-9]
  form: refusal
  checked: construction.admission
  refuses_when: identity_kept_while_canonical_form_changed
  discharge:
    observational:
      admitted: prose_reworded_under_same_identity
      refused:
        - field_changed_under_same_identity
      mutation: compare_identities_only
      attribution: refusal_record_names_this_invariant
```

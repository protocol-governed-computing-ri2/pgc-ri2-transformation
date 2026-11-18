# PPIV_AUTHORITY_HAS_JURISDICTION_V0 — An artifact's authority governs its kind

identity: `platform::PPIV_AUTHORITY_HAS_JURISDICTION_V0`

**Each artifact names its authority in `governance.authority`, and that authority's
`jurisdiction.subjects` includes the artifact's kind. Construction refuses an artifact whose
authority does not govern its kind.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_CLOSURE_AUTHORITY_V0` |
| **Requirement** | CA-11, CA-2 |
| **Form** | Refusal |
| **Proven by** | Observation |
| **Checked** | At construction, after it confirms the kind |
| **Accepted by** | The platform architect |

## Why

An authority that reaches a subject outside its jurisdiction has scope without right. That is a
defect, not a grant (`2e` §5).

## How it refuses

Construction refuses the artifact. The record names the artifact's kind and its authority.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Admitted** | `platform::PPNP_LOCAL_UNSIGNED_V0`, a platform profile under the owner | Construction admits it |
| **Refused** | The same profile naming `platform::PPAU_PLATFORM_V0` as its authority | Construction refuses it. The platform authority does not govern platform profiles |
| **Mutation** | We change construction to accept any admitted authority | Construction now admits the refused case. This shows the invariant does the refusing |
| **Attribution** | The refused case's refusal record | It names `platform::PPIV_AUTHORITY_HAS_JURISDICTION_V0`, and no other invariant |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_AUTHORITY_HAS_JURISDICTION_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_CLOSURE_AUTHORITY_V0
  requirement: [CA-11, CA-2]
  form: refusal
  checked: construction.classification
  refuses_when: authority_lacks_jurisdiction_over_subject
  discharge:
    observational:
      admitted: authority_governs_the_kind
      refused:
        - authority_outside_its_jurisdiction
      mutation: accept_any_admitted_authority
      attribution: refusal_record_names_this_invariant
```

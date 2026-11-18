# PPIV_GOVERNANCE_ASSERTION_KEPT_V0 — A kind that must name its governance always does

identity: `platform::PPIV_GOVERNANCE_ASSERTION_KEPT_V0`

**The kind vocabulary says, for each kind, whether its artifacts must name what governs them.
Construction refuses an artifact of a `required` kind that writes `governed_by: genesis`.** A
`genesis_may_omit` kind may write `genesis` only at genesis, and naming no governance never exempts
it from governance.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_MACHINE_BLOCK_V0` |
| **Requirement** | MB-10, KV-10 |
| **Form** | Refusal |
| **Proven by** | Observation |
| **Checked** | At construction, after it confirms the kind |
| **Accepted by** | The platform architect |

## Why

Genesis is the one moment with nothing earlier to govern it. Every other artifact must show what
judges it, or it would sit outside governance while looking admitted.

## How it refuses

Construction reads the kind's `governance_assertion` from the vocabulary, and refuses the artifact.
The record names the kind and its assertion.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Admitted** | `platform::PBPL_LOCAL_UNSIGNED_V0`, a `placement`, governed by both profiles | Construction admits it |
| **Refused, genesis on a required kind** | The same placement with `governed_by: genesis` | Construction refuses it. The record names `placement` and `required` |
| **Refused, genesis after genesis** | A new `platform_invariant` with `governed_by: genesis`, in a proposal that has a baseline | Construction refuses it |
| **Mutation** | We change construction to accept `genesis` for every kind | Construction now admits the refused cases. This shows the invariant does the refusing |
| **Attribution** | Each refused case's refusal record | It names `platform::PPIV_GOVERNANCE_ASSERTION_KEPT_V0`, and no other invariant |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_GOVERNANCE_ASSERTION_KEPT_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_MACHINE_BLOCK_V0
  requirement: [MB-10, KV-10]
  form: refusal
  checked: construction.classification
  refuses_when: governance_assertion_missing_where_kind_requires
  discharge:
    observational:
      admitted: required_kind_names_its_governance
      refused:
        - genesis_on_required_kind
        - genesis_after_genesis
      mutation: accept_genesis_for_every_kind
      attribution: refusal_record_names_this_invariant
```

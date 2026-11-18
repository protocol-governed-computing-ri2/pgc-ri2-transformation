# PPIV_OBLIGATION_COVERED_V0 — Every obligation in force has an invariant

identity: `platform::PPIV_OBLIGATION_COVERED_V0`

**Every obligation that an admitted constitution lists is cited by at least one admitted invariant.
Construction refuses a constitution whose obligation no invariant cites.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_ENFORCEMENT_V0` |
| **Requirement** | EN-1 |
| **Form** | Refusal |
| **Proven by** | Observation |
| **Checked** | At construction, over the whole closure |
| **Accepted by** | The platform architect |

## Why

An obligation that nothing checks is an intention. It is present, quotable and reviewed, and nothing
reports that it constrains nothing, because a check cannot notice a missing check. Listing the
obligations in each constitution lets construction notice.

## How it refuses

Construction collects the obligations of every admitted constitution and the requirements every
admitted invariant cites. It refuses each constitution with an obligation left over, and names the
obligation.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Admitted** | The construction constitution, whose eleven invariants cite GC-1 to GC-15 | Construction admits it |
| **Refused** | The same constitution with `PPIV_REPRODUCIBLE_V0` removed, so nothing cites GC-9 or GC-10 | Construction refuses it. The record names GC-9 and GC-10 |
| **Mutation** | We change construction to skip the coverage check | Construction now admits the refused case. This shows the invariant does the refusing |
| **Attribution** | The refused case's refusal record | It names `platform::PPIV_OBLIGATION_COVERED_V0`, and no other invariant |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_OBLIGATION_COVERED_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_ENFORCEMENT_V0
  requirement: [EN-1]
  form: refusal
  checked: construction.composition
  refuses_when: obligation_without_assertion
  discharge:
    observational:
      admitted: every_obligation_cited
      refused:
        - obligation_left_uncited
      mutation: skip_the_coverage_check
      attribution: refusal_record_names_this_invariant
```

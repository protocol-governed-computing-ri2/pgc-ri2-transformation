# PPIV_CARRIED_MATCHES_DETERMINED_V0 — What construction wrote matches what it decided

identity: `platform::PPIV_CARRIED_MATCHES_DETERMINED_V0`

**Construction checks what it wrote against what it decided. If they differ, it refuses and discards
what it wrote.** Construction never patches the output to match.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_CONSTRUCTION_V0` |
| **Requirement** | GC-13 |
| **Form** | Refusal |
| **Proven by** | Observation and re-derivation |
| **Checked** | At construction, after it writes its output |
| **Accepted by** | The platform architect |

## Why

Every later guarantee speaks about what construction wrote. A truncated or garbled write can follow
a correct decision, and nothing that reads the output can tell. Only this check catches it.

## How it refuses

Construction refuses and discards its output. The record names each part that differs.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Admitted** | A construction whose written snapshot matches what it decided | Construction admits it |
| **Refused** | The same construction with one written part cut short by an injected fault | Construction refuses it. The record names the part |
| **Mutation** | We change construction to skip the check | Construction now admits the refused case. This shows the invariant does the refusing |
| **Attribution** | The refused case's refusal record | It names `platform::PPIV_CARRIED_MATCHES_DETERMINED_V0`, and no other invariant |
| **Derivational** | The written snapshot | A checker recomputes each part's digest from what construction decided, and gets the same digests |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_CARRIED_MATCHES_DETERMINED_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_CONSTRUCTION_V0
  requirement: [GC-13]
  form: refusal
  checked: construction.verification
  refuses_when: materialized_differs_from_determined
  discharge:
    observational:
      admitted: written_output_matches_decision
      refused:
        - written_part_cut_short
      mutation: skip_verification
      attribution: refusal_record_names_this_invariant
    derivational:
      rederive: digest_of_each_written_part_from_the_decision
```

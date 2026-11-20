# DBCT_WORK_OUT_THE_SEQUENCE_V0 — Transform: work out the sequence

identity: `collatz_conjecture::DBCT_WORK_OUT_THE_SEQUENCE_V0`

`tools/generate_behavior.py` wrote this artifact from `collatz_conjecture::LEDGER_COLLATZ_CONJECTURE_V0`. Nobody edits this file. A change of mind is a change
to the ledger.

| | |
|---|---|
| **Kind** | `domain_capability_transform` |
| **Lane** | Domain behavior |
| **Authority** | `platform::PPAU_DOMAINS_V0` |
| **Governed by** | `collatz_conjecture::DPNP_COLLATZ_CONJECTURE_V0` |

## Machine block

```yaml
envelope:
  identity: collatz_conjecture::DBCT_WORK_OUT_THE_SEQUENCE_V0
  version: 0
  kind: domain_capability_transform
  governance:
    authority: platform::PPAU_DOMAINS_V0
    governed_by:
      - collatz_conjecture::DPNP_COLLATZ_CONJECTURE_V0
    proposed_by: domain_designer
    accepted_by: [collatz_owner]
declaration:
  realizes: collatz_conjecture::DBCC_WORK_OUT_THE_SEQUENCE_V0
  inputs:
    start: {required: true, holds: text}
    step_budget: {required: false, holds: text}
  outputs:
    sequence: {required: true, holds: list, of: number}
    largest_value: {required: true, holds: number}
  outcomes:
    - outcome: reaches_1
      failure: false
      outputs:
        sequence: {required: true, holds: list, of: number}
        largest_value: {required: true, holds: number}
    - outcome: step_budget_runs_out
      failure: false
      outputs:
        sequence: {required: true, holds: list, of: number}
        largest_value: {required: true, holds: number}
    - outcome: loop_detected
      failure: false
      outputs:
        sequence: {required: true, holds: list, of: number}
        largest_value: {required: true, holds: number}
    - outcome: number_too_large
      failure: false
      outputs:
        sequence: {required: true, holds: list, of: number}
        largest_value: {required: true, holds: number}
  budget:
    default_steps: 1000
    request_may_set: true
    maximum_steps: unlimited
  determinism: deterministic
  imports: none
  provenance:
    ledger: collatz_conjecture::LEDGER_COLLATZ_CONJECTURE_V0
    answers:
      - {question: C-2, digest: 745a45047426dedd9a8d59a443de1340e29c99f1012d75831bf0d69480ae5c02}
```

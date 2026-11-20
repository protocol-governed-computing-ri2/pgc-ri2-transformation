# DBCS_APPEND_THE_RUN_V0 — Side effect: append the run

identity: `collatz_conjecture::DBCS_APPEND_THE_RUN_V0`

`tools/generate_behavior.py` wrote this artifact from `collatz_conjecture::LEDGER_COLLATZ_CONJECTURE_V0`. Nobody edits this file. A change of mind is a change
to the ledger.

| | |
|---|---|
| **Kind** | `domain_capability_side_effect` |
| **Lane** | Domain behavior |
| **Authority** | `platform::PPAU_DOMAINS_V0` |
| **Governed by** | `collatz_conjecture::DPNP_COLLATZ_CONJECTURE_V0` |

## Machine block

```yaml
envelope:
  identity: collatz_conjecture::DBCS_APPEND_THE_RUN_V0
  version: 0
  kind: domain_capability_side_effect
  governance:
    authority: platform::PPAU_DOMAINS_V0
    governed_by:
      - collatz_conjecture::DPNP_COLLATZ_CONJECTURE_V0
    proposed_by: domain_designer
    accepted_by: [collatz_owner]
declaration:
  realizes: collatz_conjecture::DBCC_APPEND_THE_RUN_V0
  inputs:
    start: {required: true, holds: number}
    step_budget: {required: true, holds: number}
    sequence: {required: true, holds: list, of: number}
    largest_value: {required: true, holds: number}
  outcomes:
    - outcome: appended
      failure: false
      outputs: {}
    - outcome: not_appended
      failure: true
      outputs: {}
  effect:
    external: mutating
    mode: append_only
    removed_by: "a person, by hand"
  determinism: deterministic
  idempotent: false
  imports: [mutate_external]
  provenance:
    ledger: collatz_conjecture::LEDGER_COLLATZ_CONJECTURE_V0
    answers:
      - {question: C-3, digest: 3c534d148fd139ad083dd8ffd772da698d94a7912d3b1c49ea60972f650ade55}
```

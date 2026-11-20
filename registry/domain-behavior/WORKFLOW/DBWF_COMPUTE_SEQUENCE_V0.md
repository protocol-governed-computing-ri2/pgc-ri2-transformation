# DBWF_COMPUTE_SEQUENCE_V0 — Workflow: compute sequence

identity: `collatz_conjecture::DBWF_COMPUTE_SEQUENCE_V0`

`tools/generate_behavior.py` wrote this artifact from `collatz_conjecture::LEDGER_COLLATZ_CONJECTURE_V0`. Nobody edits this file. A change of mind is a change
to the ledger.

| | |
|---|---|
| **Kind** | `workflow` |
| **Lane** | Domain behavior |
| **Authority** | `platform::PPAU_DOMAINS_V0` |
| **Governed by** | `collatz_conjecture::DPNP_COLLATZ_CONJECTURE_V0` |

## Machine block

```yaml
envelope:
  identity: collatz_conjecture::DBWF_COMPUTE_SEQUENCE_V0
  version: 0
  kind: workflow
  governance:
    authority: platform::PPAU_DOMAINS_V0
    governed_by:
      - collatz_conjecture::DPNP_COLLATZ_CONJECTURE_V0
    proposed_by: domain_designer
    accepted_by: [collatz_owner]
declaration:
  intent: collatz_conjecture::DBIN_COMPUTE_SEQUENCE_V0
  outcomes: [shows_the_sequence, stopped_by_the_step_budget, stopped_by_a_loop, stopped_number_too_large, refused]
  steps:
    - contract: collatz_conjecture::DBCC_CHECK_COMPUTE_SEQUENCE_V0
      on:
        - {outcome: passed, next: collatz_conjecture::DBCC_WORK_OUT_THE_SEQUENCE_V0}
        - {outcome: refused, next: {end: refused}}
    - contract: collatz_conjecture::DBCC_WORK_OUT_THE_SEQUENCE_V0
      on:
        - {outcome: reaches_1, next: collatz_conjecture::DBCC_APPEND_THE_RUN_V0}
        - {outcome: step_budget_runs_out, next: {end: stopped_by_the_step_budget}}
        - {outcome: loop_detected, next: {end: stopped_by_a_loop}}
        - {outcome: number_too_large, next: {end: stopped_number_too_large}}
    - contract: collatz_conjecture::DBCC_APPEND_THE_RUN_V0
      on:
        - {outcome: appended, next: {end: shows_the_sequence}}
        - {outcome: not_appended, next: {end: shows_the_sequence}}
  provenance:
    ledger: collatz_conjecture::LEDGER_COLLATZ_CONJECTURE_V0
    answers:
      - {question: O-1, digest: e9f7ef39f6d7cf7b9a3909a15fa38823b8417d20c511b03e37177e41f6f2163c}
      - {question: C-3, digest: 3c534d148fd139ad083dd8ffd772da698d94a7912d3b1c49ea60972f650ade55}
```

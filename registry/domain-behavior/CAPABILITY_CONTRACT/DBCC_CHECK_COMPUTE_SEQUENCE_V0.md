# DBCC_CHECK_COMPUTE_SEQUENCE_V0 — Contract: check compute sequence

identity: `collatz_conjecture::DBCC_CHECK_COMPUTE_SEQUENCE_V0`

`tools/generate_behavior.py` wrote this artifact from `collatz_conjecture::LEDGER_COLLATZ_CONJECTURE_V0`. Nobody edits this file. A change of mind is a change
to the ledger.

| | |
|---|---|
| **Kind** | `capability_contract` |
| **Lane** | Domain behavior |
| **Authority** | `platform::PPAU_DOMAINS_V0` |
| **Governed by** | `collatz_conjecture::DPNP_COLLATZ_CONJECTURE_V0` |

## Machine block

```yaml
envelope:
  identity: collatz_conjecture::DBCC_CHECK_COMPUTE_SEQUENCE_V0
  version: 0
  kind: capability_contract
  governance:
    authority: platform::PPAU_DOMAINS_V0
    governed_by:
      - collatz_conjecture::DPNP_COLLATZ_CONJECTURE_V0
    proposed_by: domain_designer
    accepted_by: [collatz_owner]
declaration:
  inputs:
    start: {required: true, holds: text}
    step_budget: {required: false, holds: text}
  blocks: [check]
  outcomes:
    - outcome: passed
      failure: false
      outputs:
        start: {required: true, holds: text}
        step_budget: {required: false, holds: text}
    - outcome: refused
      failure: true
      outputs: {}
  provenance:
    ledger: collatz_conjecture::LEDGER_COLLATZ_CONJECTURE_V0
    answers:
      - {question: O-1, digest: e9f7ef39f6d7cf7b9a3909a15fa38823b8417d20c511b03e37177e41f6f2163c}
      - {question: O-2, digest: a22f85b462c5fa57a806aef51e600457bcc9d02d3f7c94ca0fdc5878edf23b4d}
      - {question: O-2, digest: ce363a278e30c51b96cb282db90a37cbcde25207e4b52211683e86866d2bbedf}
```

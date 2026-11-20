# DBIN_COMPUTE_SEQUENCE_V0 — Intent: compute sequence

identity: `collatz_conjecture::DBIN_COMPUTE_SEQUENCE_V0`

`tools/generate_behavior.py` wrote this artifact from `collatz_conjecture::LEDGER_COLLATZ_CONJECTURE_V0`. Nobody edits this file. A change of mind is a change
to the ledger.

| | |
|---|---|
| **Kind** | `intent` |
| **Lane** | Domain behavior |
| **Authority** | `platform::PPAU_DOMAINS_V0` |
| **Governed by** | `collatz_conjecture::DPNP_COLLATZ_CONJECTURE_V0` |

## Machine block

```yaml
envelope:
  identity: collatz_conjecture::DBIN_COMPUTE_SEQUENCE_V0
  version: 0
  kind: intent
  governance:
    authority: platform::PPAU_DOMAINS_V0
    governed_by:
      - collatz_conjecture::DPNP_COLLATZ_CONJECTURE_V0
    proposed_by: domain_designer
    accepted_by: [collatz_owner]
declaration:
  operation: compute_sequence
  inputs:
    start: {required: true, holds: text}
    step_budget: {required: false, holds: text}
  provenance:
    ledger: collatz_conjecture::LEDGER_COLLATZ_CONJECTURE_V0
    answers:
      - {question: O-1, digest: e9f7ef39f6d7cf7b9a3909a15fa38823b8417d20c511b03e37177e41f6f2163c}
```

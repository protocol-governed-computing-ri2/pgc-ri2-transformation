# DBTE_COMPUTE_SEQUENCE_V0 — Egress: collatz.sequence

identity: `collatz_conjecture::DBTE_COMPUTE_SEQUENCE_V0`

`tools/generate_behavior.py` wrote this artifact from `collatz_conjecture::LEDGER_COLLATZ_CONJECTURE_V0`. Nobody edits this file. A change of mind is a change
to the ledger.

| | |
|---|---|
| **Kind** | `transport_egress` |
| **Lane** | Domain behavior |
| **Authority** | `platform::PPAU_DOMAINS_V0` |
| **Governed by** | `collatz_conjecture::DPNP_COLLATZ_CONJECTURE_V0` |

## Machine block

```yaml
envelope:
  identity: collatz_conjecture::DBTE_COMPUTE_SEQUENCE_V0
  version: 0
  kind: transport_egress
  governance:
    authority: platform::PPAU_DOMAINS_V0
    governed_by:
      - collatz_conjecture::DPNP_COLLATZ_CONJECTURE_V0
    proposed_by: domain_designer
    accepted_by: [collatz_owner]
declaration:
  operation_identity: collatz.sequence
  intent: collatz_conjecture::DBIN_COMPUTE_SEQUENCE_V0
  result_classes:
    - {outcome: shows_the_sequence, result_class: accepted}
    - {outcome: stopped_by_the_step_budget, result_class: accepted}
    - {outcome: stopped_by_a_loop, result_class: accepted}
    - {outcome: stopped_number_too_large, result_class: accepted}
    - {outcome: refused, result_class: refused}
  normalization:
    - {output: reaches_1, to: "the sequence, and a graph marking its largest value"}
    - {output: append_fails, to: "the sequence and its graph, with the note: Result not saved."}
    - {output: step_budget_runs_out, to: "the step budget reached, the last number, and a graph of the numbers so far"}
    - {output: loop_detected, to: "Loop detected."}
    - {output: number_too_large, to: "Number too large to continue., and the last number when a run started"}
    - {output: bad_entry, to: "Enter a positive integer."}
    - {output: not_a_collatz_user, to: "Not authorized."}
  provenance:
    ledger: collatz_conjecture::LEDGER_COLLATZ_CONJECTURE_V0
    answers:
      - {question: B-6, digest: febbbd95bbba313fd3b8395815436229aadacf38c20c099649a5b8e57fb6fc94}
      - {question: P-3, digest: d077b7943657ef53d69d6059546c020a52fc5e4fc590df02f24908c0a177f67c}
      - {question: O-1, digest: e9f7ef39f6d7cf7b9a3909a15fa38823b8417d20c511b03e37177e41f6f2163c}
```

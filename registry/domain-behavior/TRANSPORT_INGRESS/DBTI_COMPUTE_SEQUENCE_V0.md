# DBTI_COMPUTE_SEQUENCE_V0 — Ingress: collatz.sequence

identity: `collatz_conjecture::DBTI_COMPUTE_SEQUENCE_V0`

`tools/generate_behavior.py` wrote this artifact from `collatz_conjecture::LEDGER_COLLATZ_CONJECTURE_V0`. Nobody edits this file. A change of mind is a change
to the ledger.

| | |
|---|---|
| **Kind** | `transport_ingress` |
| **Lane** | Domain behavior |
| **Authority** | `platform::PPAU_DOMAINS_V0` |
| **Governed by** | `collatz_conjecture::DPNP_COLLATZ_CONJECTURE_V0` |

## Machine block

```yaml
envelope:
  identity: collatz_conjecture::DBTI_COMPUTE_SEQUENCE_V0
  version: 0
  kind: transport_ingress
  governance:
    authority: platform::PPAU_DOMAINS_V0
    governed_by:
      - collatz_conjecture::DPNP_COLLATZ_CONJECTURE_V0
    proposed_by: domain_designer
    accepted_by: [collatz_owner]
declaration:
  operation_identity: collatz.sequence
  intent: collatz_conjecture::DBIN_COMPUTE_SEQUENCE_V0
  authorization:
    when: "actor.name == 'collatz user'"
    refuses_with: "Not authorized."
    checked: before_the_entries
  normalization:
    - {input: start, from: "the start entry, as the person typed it: required"}
    - {input: step_budget, from: "the step budget entry, as the person typed it: optional, and 1000 when left empty"}
  provenance:
    ledger: collatz_conjecture::LEDGER_COLLATZ_CONJECTURE_V0
    answers:
      - {question: B-5, digest: efdfcb954f42120c6dd5d35e4de735aea6cba7b61f4c3da078cf193e2a492939}
      - {question: B-6, digest: febbbd95bbba313fd3b8395815436229aadacf38c20c099649a5b8e57fb6fc94}
      - {question: P-3, digest: d077b7943657ef53d69d6059546c020a52fc5e4fc590df02f24908c0a177f67c}
      - {question: O-1, digest: e9f7ef39f6d7cf7b9a3909a15fa38823b8417d20c511b03e37177e41f6f2163c}
```

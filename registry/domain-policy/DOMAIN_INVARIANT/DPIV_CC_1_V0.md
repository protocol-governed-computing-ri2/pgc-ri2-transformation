# DPIV_CC_1_V0 — compute sequence, rule 1

identity: `collatz_conjecture::DPIV_CC_1_V0`

This invariant asserts rule CC-1 of `collatz_conjecture::DPCN_COLLATZ_CONJECTURE_V0`: `start.matches('^ *[1-9][0-9]* *$')`. When it fails, the request is refused with "Enter a positive integer." `tools/generate_policy.py` wrote it from the domain's ledger. Nobody edits this file.

| | |
|---|---|
| **Kind** | `domain_invariant`, code `DPIV` |
| **Lane** | Domain policy |
| **Constitution** | `collatz_conjecture::DPCN_COLLATZ_CONJECTURE_V0` |
| **Requirement** | CC-1 |
| **Checked** | `execution`, against each request |
| **Refused when** | `compute_sequence_rule_1` |

## Machine block

```yaml
envelope:
  identity: collatz_conjecture::DPIV_CC_1_V0
  version: 0
  kind: domain_invariant
  governance:
    authority: platform::PPAU_DOMAINS_V0
    governed_by:
      - collatz_conjecture::DPCN_COLLATZ_CONJECTURE_V0
    proposed_by: domain_designer
    accepted_by: [collatz_owner]
declaration:
  constitution: collatz_conjecture::DPCN_COLLATZ_CONJECTURE_V0
  requirement: [CC-1]
  checked: execution
  refuses_when: compute_sequence_rule_1
  title: "compute sequence, rule 1"
```

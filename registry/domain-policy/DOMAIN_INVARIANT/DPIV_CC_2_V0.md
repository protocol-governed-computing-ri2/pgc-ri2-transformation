# DPIV_CC_2_V0 — compute sequence, rule 2

identity: `collatz_conjecture::DPIV_CC_2_V0`

This invariant asserts rule CC-2 of `collatz_conjecture::DPCN_COLLATZ_CONJECTURE_V0`: `step_budget.matches('^ *$') || step_budget.matches('^ *[1-9][0-9]* *$')`. When it fails, the request is refused with "Enter a positive integer." `tools/generate_policy.py` wrote it from the domain's ledger. Nobody edits this file.

| | |
|---|---|
| **Kind** | `domain_invariant`, code `DPIV` |
| **Lane** | Domain policy |
| **Constitution** | `collatz_conjecture::DPCN_COLLATZ_CONJECTURE_V0` |
| **Requirement** | CC-2 |
| **Checked** | `execution`, against each request |
| **Refused when** | `compute_sequence_rule_2` |

## Machine block

```yaml
envelope:
  identity: collatz_conjecture::DPIV_CC_2_V0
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
  requirement: [CC-2]
  checked: execution
  refuses_when: compute_sequence_rule_2
  title: "compute sequence, rule 2"
```

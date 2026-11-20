# DPCN_COLLATZ_CONJECTURE_V0 — Domain constitution: collatz_conjecture

identity: `collatz_conjecture::DPCN_COLLATZ_CONJECTURE_V0`

This constitution holds the rules of the domain `collatz_conjecture`. `tools/generate_policy.py` wrote it from the domain's ledger. Nobody edits this file.

| | |
|---|---|
| **Kind** | `domain_constitution`, code `DPCN` |
| **Lane** | Domain policy |
| **Authority** | `platform::PPAU_DOMAINS_V0` |
| **Governed by** | `collatz_conjecture::DPNP_COLLATZ_CONJECTURE_V0` |
| **Restates** | `collatz_conjecture::LEDGER_COLLATZ_CONJECTURE_V0`, question O-2 |

## Its rules

**Each rule of the ledger's O-2 is one row, and one condition in the condition language.** The
condition runs against each request, and refuses it when the check fails.

| Rule | Operation | Holds when | Otherwise |
|---|---|---|---|
| CC-1 | `compute sequence` | `start.matches('^ *[1-9][0-9]* *$')` | Enter a positive integer. |
| CC-2 | `compute sequence` | `step_budget.matches('^ *$') || step_budget.matches('^ *[1-9][0-9]* *$')` | Enter a positive integer. |

## Machine block

```yaml
envelope:
  identity: collatz_conjecture::DPCN_COLLATZ_CONJECTURE_V0
  version: 0
  kind: domain_constitution
  governance:
    authority: platform::PPAU_DOMAINS_V0
    governed_by:
      - collatz_conjecture::DPNP_COLLATZ_CONJECTURE_V0
    proposed_by: domain_designer
    accepted_by: [collatz_owner]
declaration:
  restates:
    ledger: collatz_conjecture::LEDGER_COLLATZ_CONJECTURE_V0
    digest: 4676ef1b8c2f146e0d5fd7b59e4dcc13ade5873e2ee64bec72788a097b025a04
  applies_to: [domain_behavior]
  enforcement:
    - {requirement: CC-1, title: "compute sequence, rule 1", checked: execution, refuses_when: compute_sequence_rule_1, evidence: observational}
    - {requirement: CC-2, title: "compute sequence, rule 2", checked: execution, refuses_when: compute_sequence_rule_2, evidence: observational}
  conditions:
    - condition: compute_sequence_rule_1
      over: request
      operation: compute_sequence
      check: "start.matches('^ *[1-9][0-9]* *$')"
      says: "'Enter a positive integer.'"
    - condition: compute_sequence_rule_2
      over: request
      operation: compute_sequence
      check: "step_budget.matches('^ *$') || step_budget.matches('^ *[1-9][0-9]* *$')"
      says: "'Enter a positive integer.'"
```

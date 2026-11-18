# PPAD_V0 — Admissibility table

identity: `platform::PPAD_V0`

A decision uses values in four roles. This table names, for each role, the sources that may supply
a value. The platform refuses a value from any other source. Policy supplies every rule. A
requester supplies only what it asks for.

| | |
|---|---|
| **Kind** | `admissibility_table`, code `PPAD` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Requirement** | AI-2, SM-3, EV-4, EV-7 |
| **Checklist answer** | A-20: the default admissibility table |

## Why

A rule decides the outcome. If a requester could supply a rule, or a number a rule uses, the
requester would decide its own outcome. Authority comes only from what someone declared and
accepted (AI-2). So rules and their parameters come from policy, or from state that a governed
change wrote.

## The table

| Role | What it is | Allowed sources |
|---|---|---|
| **Rule** | A condition the decision checks, and what follows from each result | Policy |
| **Rule parameter** | A value a rule uses, such as a limit or a threshold | Policy, or governed state |
| **Proposal content** | What the requester asks for | The requester |
| **Captured input** | A fact about the environment that may change a result | An environment input the environment profile declares |

**Governed state** here means state that an admitted transition wrote (SM-1). **A declared
environment input** is one the environment profile lists in `governed_environment_inputs`. The
platform keeps each captured input in its own record, and the determination record names it.

## Sources that fill no role

- **Evidence.** Evidence is output only. No decision reads it (EV-4).
- **Observational content.** No decision reads it (EV-7). The record field classification,
  `platform::PPEC_V0`, names the observational fields.

## Machine block

```yaml
envelope:
  identity: platform::PPAD_V0
  version: 0
  kind: admissibility_table
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  requirement: [AI-2, SM-3, EV-4, EV-7]
  roles:
    - {role: rule, sources: [policy]}
    - {role: rule_parameter, sources: [policy, governed_state]}
    - {role: proposal_content, sources: [requester]}
    - {role: captured_input, sources: [declared_environment_input]}
  fills_no_role: [evidence, observational_content]
  unlisted_source: refused
  provenance:
    seed: platform::SEED_POLICY_LOCAL_UNSIGNED_V0
    items: [A-20]
```

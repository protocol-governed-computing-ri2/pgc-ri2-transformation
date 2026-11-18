# PPCN_GOVERNED_TRANSFORMATION_V0 — Constitution: governed transformation

identity: `platform::PPCN_GOVERNED_TRANSFORMATION_V0`

This constitution sets how a stated need becomes governed artifacts. A transformation takes one
baseline to the next. People answer the questions only they can answer. Declared rules judge every
phase. The design must fix every fact before anything is realized, and the result must run against
real state before the transformation is complete.

| | |
|---|---|
| **Kind** | `platform_constitution`, code `PPCN` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Restates** | Governed Transformation (`4d`) |
| **Obligations** | TR-1 to TR-25, with TR-3a, TR-5a and TR-15a, every requirement of `4d` |
| **Applies to** | Artifacts in all four lanes |

## What it holds

**A transformation is a governed transition.** Its dossier is evidence and never joins the system.

**Declared registers carry every decision, and declared rules judge them.** Every rule runs, and
each one shows a document it refuses.

**People decide; workers draft.** A question is asked, never guessed. Human content enters once and
survives both ways, and a person accepts at a declared gate.

**A transformation is judged against a frozen baseline**, and its claims about that baseline are
read, never asserted. Genesis alone has no baseline, and names a profile it did not author.

**Realization follows the design alone**, covers everything asked, and never narrows an amendment.

**A transformation is complete only when its result runs against real state.**

## Its invariants

| Invariant | Requirement | Form | Rule |
|---|---|---|---|
| `platform::PPIV_DOSSIER_IS_EVIDENCE_V0` | TR-1 | Property | A dossier records a change and never joins the system |
| `platform::PPIV_REGISTERS_CARRY_CONTENT_V0` | TR-2, TR-5, TR-5a, TR-25 | Property | Governed content lives in declared registers |
| `platform::PPIV_RULES_ARE_DATA_V0` | TR-3, TR-4 | Property | Phase rules are declared data, and every one runs |
| `platform::PPIV_RUNGS_KEPT_APART_V0` | TR-6, TR-7 | Property | Business language stays apart from bound identity |
| `platform::PPIV_ADMISSION_BY_RULES_ALONE_V0` | TR-8 | Property | Only the rule set decides whether a document proceeds |
| `platform::PPIV_QUESTIONS_ASKED_V0` | TR-9 | Property | An open question is asked, never guessed |
| `platform::PPIV_CONTENT_ENTERS_ONCE_V0` | TR-10, TR-11 | Property | Human content enters once and survives both ways |
| `platform::PPIV_GATES_DECLARED_V0` | TR-12 | Property | A person accepts at a declared gate |
| `platform::PPIV_WORKERS_INTERCHANGEABLE_V0` | TR-13 | Property | Any worker gives the same registers from the same answers |
| `platform::PPIV_PROJECTED_PHASE_MECHANICAL_V0` | TR-14 | Property | A projected phase is generated, never hand-written |
| `platform::PPIV_FROZEN_BASELINE_V0` | TR-15 | Property | A transformation is judged against a frozen baseline |
| `platform::PPIV_CLAIMS_GROUNDED_V0` | TR-16, IN-6 | Property | A claim about the system is read, never asserted |
| `platform::PPIV_SUFFICIENT_BEFORE_REALIZATION_V0` | TR-17, TR-18 | Property | Realization follows the design alone |
| `platform::PPIV_AMENDMENT_NEVER_NARROWS_V0` | TR-19 | Property | An amendment never states less than it replaces |
| `platform::PPIV_REALIZATION_COMPLETE_V0` | TR-20, TR-21 | Property | Realization covers everything asked, and nothing else |
| `platform::PPIV_PROVEN_AGAINST_REAL_STATE_V0` | TR-22, TR-23 | Property | A transformation is complete only when its result runs |
| `platform::PPIV_ONE_RULE_SET_TWO_READERS_V0` | TR-24 | Property | Two readers of a rule set read one declaration |
| `platform::PPIV_EVERY_CHANGE_GOVERNED_V0` | SM-1, SM-9, AI-17, EX-8, TR-1 | Property | Every change is a governed transition. Held by `PPCN_SEMANTIC_MODEL_V0` |
| `platform::PPIV_ASSERTION_CAN_REFUSE_V0` | EN-5, TR-3a | Property | Every refusal invariant can actually refuse. Held by `PPCN_ENFORCEMENT_V0` |
| `platform::PPIV_GENESIS_TWO_CONDITIONS_V0` | SM-11, TR-15a | Property | Genesis meets its own rules and its profile. Held by `PPCN_SEMANTIC_MODEL_V0` |
| `platform::PPIV_PROFILE_EXTERNAL_V0` | SN-7, NP-7, TR-15a | Refusal | A proposal never carries the policy that judges it. Held by `PPCN_SNAPSHOT_V0` |

## Machine block

```yaml
envelope:
  identity: platform::PPCN_GOVERNED_TRANSFORMATION_V0
  version: 0
  kind: platform_constitution
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  restates: 4d
  obligations: [TR-1, TR-2, TR-3, TR-3a, TR-4, TR-5, TR-5a, TR-6, TR-7, TR-8, TR-9, TR-10, TR-11, TR-12, TR-13, TR-14, TR-15, TR-15a, TR-16, TR-17, TR-18, TR-19, TR-20, TR-21, TR-22, TR-23, TR-24, TR-25]
  applies_to: [platform_policy, platform_behavior, domain_policy, domain_behavior]
  invariants:
    - platform::PPIV_DOSSIER_IS_EVIDENCE_V0
    - platform::PPIV_REGISTERS_CARRY_CONTENT_V0
    - platform::PPIV_RULES_ARE_DATA_V0
    - platform::PPIV_RUNGS_KEPT_APART_V0
    - platform::PPIV_ADMISSION_BY_RULES_ALONE_V0
    - platform::PPIV_QUESTIONS_ASKED_V0
    - platform::PPIV_CONTENT_ENTERS_ONCE_V0
    - platform::PPIV_GATES_DECLARED_V0
    - platform::PPIV_WORKERS_INTERCHANGEABLE_V0
    - platform::PPIV_PROJECTED_PHASE_MECHANICAL_V0
    - platform::PPIV_FROZEN_BASELINE_V0
    - platform::PPIV_CLAIMS_GROUNDED_V0
    - platform::PPIV_SUFFICIENT_BEFORE_REALIZATION_V0
    - platform::PPIV_AMENDMENT_NEVER_NARROWS_V0
    - platform::PPIV_REALIZATION_COMPLETE_V0
    - platform::PPIV_PROVEN_AGAINST_REAL_STATE_V0
    - platform::PPIV_ONE_RULE_SET_TWO_READERS_V0
```

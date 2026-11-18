# PPCN_SEMANTIC_MODEL_V0 — Constitution: the semantic model

identity: `platform::PPCN_SEMANTIC_MODEL_V0`

This constitution sets what a governed change is. A proposal meets a governed state. A
determination, made under the closure, decides it. The change follows only from that decision, and
leaves evidence. Every activity on the platform has this shape: `determine(S, π, C)`.

| | |
|---|---|
| **Kind** | `platform_constitution`, code `PPCN` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Restates** | Semantic Model (`1b`) |
| **Obligations** | SM-1 to SM-12, with SM-5a, SM-7a and SM-7b, every requirement of `1b` |
| **Applies to** | Artifacts in all four lanes |

## What it holds

**Every change is a governed transition**, the declarations included.

**The decision comes before the change**, over the complete rule set its closure supplies. Evaluating
a rule changes nothing.

**Consequences compose by dominance.** Refuse beats constrain, and constrain beats admit. Where no
closure can be established, the answer is refuse.

**A refusal is total, and an admitted change never rests half applied.**

**The same state, proposal and closure always give the same determination**, and every
determination leaves evidence a stranger can check.

**Genesis meets its own rules and the profile it claims.** It is exempt from nothing.

Most of these rules already have an invariant in another constitution. The table names where each
one lives.

## Its invariants

| Invariant | Requirement | Form | Rule |
|---|---|---|---|
| `platform::PPIV_EVERY_CHANGE_GOVERNED_V0` | SM-1, SM-9, AI-17, EX-8, TR-1 | Property | Every change is a governed transition |
| `platform::PPIV_DETERMINATION_BEFORE_CHANGE_V0` | SM-2, SM-7b, AI-4 | Property | The decision comes before the change |
| `platform::PPIV_EVALUATION_PURE_V0` | SM-6 | Property | Evaluating a rule changes nothing |
| `platform::PPIV_NO_PARTIAL_REST_V0` | SM-7a | Property | An admitted change never rests half applied |
| `platform::PPIV_GENESIS_TWO_CONDITIONS_V0` | SM-11, TR-15a | Property | Genesis meets its own rules and its profile |
| `platform::PPIV_EVALUATED_WHEREVER_SUPPLIED_V0` | EN-6, EN-7, SM-3 | Property | Every supplied rule runs, before its effect. Held by the enforcement constitution |
| `platform::PPIV_CLOSURE_FIRST_V0` | CA-10, CA-11, SM-4, AI-6, EE-7 | Property | A closure is complete before anything is judged. Held by the closure-and-authority constitution |
| `platform::PPIV_DOMINANCE_COMPOSITION_V0` | GS-8, SM-5, SM-5a, AI-7 | Property | Rules compose by dominance, in any order. Held by the governance constitution |
| `platform::PPIV_REFUSAL_TOTAL_V0` | EN-10, EN-11, SM-7 | Property | A refusal is total, final and never a warning. Held by the enforcement constitution |
| `platform::PPIV_EVIDENCE_FIELDS_CLASSIFIED_V0` | EV-1, EV-5, EV-17, EV-18, EV-19, SM-8, EX-15 | Refusal | The record classification meets the evidence floor. Held by the evidence constitution |
| `platform::PPIV_CONTENT_CLASSIFIED_V0` | EV-6, EV-7, SM-10 | Property | Only determinative content must repeat, and only it decides. Held by the evidence constitution |
| `platform::PPIV_INDEPENDENTLY_CHECKABLE_V0` | EV-16, SM-12, AI-16 | Property | A stranger can check every record. Held by the evidence constitution |

## Machine block

```yaml
envelope:
  identity: platform::PPCN_SEMANTIC_MODEL_V0
  version: 0
  kind: platform_constitution
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  restates: 1b
  obligations: [SM-1, SM-2, SM-3, SM-4, SM-5, SM-5a, SM-6, SM-7, SM-7a, SM-7b, SM-8, SM-9, SM-10, SM-11, SM-12]
  applies_to: [platform_policy, platform_behavior, domain_policy, domain_behavior]
  invariants:
    - platform::PPIV_EVERY_CHANGE_GOVERNED_V0
    - platform::PPIV_DETERMINATION_BEFORE_CHANGE_V0
    - platform::PPIV_EVALUATION_PURE_V0
    - platform::PPIV_NO_PARTIAL_REST_V0
    - platform::PPIV_GENESIS_TWO_CONDITIONS_V0
```

# PPCN_ENFORCEMENT_V0 — Constitution: enforcement and refusal

identity: `platform::PPCN_ENFORCEMENT_V0`

This constitution sets how the platform turns obligations into refusals. An obligation is a
requirement of the standard. An invariant is the form the platform checks. A refusal is what happens
when the check fails. Each step can fail on its own while the platform still looks governed, so each
step has its own rule.

| | |
|---|---|
| **Kind** | `platform_constitution`, code `PPCN` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Restates** | Enforcement & Refusal (`2f`) |
| **Obligations** | EN-1 to EN-14, every requirement of `2f` |
| **Applies to** | Artifacts in all four lanes |

## What it holds

**Every obligation in force has an invariant.** Each constitution lists its obligations, and
construction refuses one that no invariant cites.

**Every invariant names its obligation, refuses only what it forbids, and can actually refuse.**

**Every determination runs every rule its closure supplies, before the effect it governs.**

**A refusal shows its grounds and its cause.** A rule refusal and a closure failure look different.

**A refusal is total.** Nothing overrides it, nothing partly goes ahead, and no rule only warns.

## Two ways an obligation is covered

`2f` speaks of assertions that refuse a proposal. A **refusal** invariant is such an assertion.
Some obligations constrain the platform's own mechanism instead, such as "construction is
reproducible". No proposal can violate those, so no determination can refuse one. A **property**
invariant covers them, and conformance proves it by structure, comparison or re-derivation
(`7a` §7). Either form counts as coverage.

## Its invariants

| Invariant | Requirement | Form | Rule |
|---|---|---|---|
| `platform::PPIV_OBLIGATION_COVERED_V0` | EN-1 | Refusal | Every obligation in force has an invariant |
| `platform::PPIV_ASSERTION_NAMES_OBLIGATION_V0` | EN-2 | Property | Every invariant names the obligation it enforces |
| `platform::PPIV_ASSERTION_BOUNDED_V0` | EN-3, EN-4 | Property | An invariant refuses only what its obligation forbids |
| `platform::PPIV_ASSERTION_CAN_REFUSE_V0` | EN-5, TR-3a | Property | Every refusal invariant can actually refuse |
| `platform::PPIV_EVALUATED_WHEREVER_SUPPLIED_V0` | EN-6, EN-7, SM-3 | Property | Every supplied rule runs, before its effect |
| `platform::PPIV_REFUSAL_ESTABLISHES_GROUNDS_V0` | EN-8, EN-14, EX-16 | Property | A refusal shows what refused what, and why |
| `platform::PPIV_CAUSE_DISTINGUISHED_V0` | EN-9, CA-12 | Property | A rule refusal and a closure failure look different |
| `platform::PPIV_REFUSAL_TOTAL_V0` | EN-10, EN-11, SM-7 | Property | A refusal is total, final and never a warning |
| `platform::PPIV_REFUSALS_EVIDENCED_V0` | EN-12, EN-13, EV-3, EV-4, AI-15 | Property | Refusals leave full evidence, and evidence decides nothing |
| `platform::PPIV_INVARIANT_FORM_KEPT_V0` | EN-5 | Refusal | Each invariant's evidence fits its form |

## Conditions it defines

**This constitution states each rule below as a condition, in the condition language.**
The checker evaluates the condition, and refuses where it finds a violation.

| Condition | Refuses |
|---|---|
| `invariant_form_and_evidence_disagree` | A refusal lacks its observational cases or its condition |
| `invariant_form_and_evidence_disagree` | A property names a condition, holds refusal cases, or lacks non-observational evidence |
| `obligation_without_assertion` | An obligation no admitted invariant cites |

## Machine block

```yaml
envelope:
  identity: platform::PPCN_ENFORCEMENT_V0
  version: 0
  kind: platform_constitution
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  restates: 2f
  obligations: [EN-1, EN-2, EN-3, EN-4, EN-5, EN-6, EN-7, EN-8, EN-9, EN-10, EN-11, EN-12, EN-13, EN-14]
  applies_to: [platform_policy, platform_behavior, domain_policy, domain_behavior]
  invariants:
    - platform::PPIV_OBLIGATION_COVERED_V0
    - platform::PPIV_ASSERTION_NAMES_OBLIGATION_V0
    - platform::PPIV_ASSERTION_BOUNDED_V0
    - platform::PPIV_ASSERTION_CAN_REFUSE_V0
    - platform::PPIV_EVALUATED_WHEREVER_SUPPLIED_V0
    - platform::PPIV_REFUSAL_ESTABLISHES_GROUNDS_V0
    - platform::PPIV_CAUSE_DISTINGUISHED_V0
    - platform::PPIV_REFUSAL_TOTAL_V0
    - platform::PPIV_REFUSALS_EVIDENCED_V0
    - platform::PPIV_INVARIANT_FORM_KEPT_V0
  conditions:
    - condition: invariant_form_and_evidence_disagree
      over: closure
      kind: platform_invariant
      let:
        - name: lacks
          value: '["admitted", "refused", "mutation", "attribution"].filter(k, !(k in keys(get(x, "declaration.discharge.observational")))) + (has(x.declaration.refuses_when) ? [] : ["refuses_when"])'
      when: 'x.declaration.form == "refusal"'
      check: 'size(lacks) == 0'
      at: declaration.discharge
      says: '"a refusal lacks " + join(lacks, ", ")'
    - condition: invariant_form_and_evidence_disagree
      over: closure
      kind: platform_invariant
      let:
        - name: wrong
          value: '(has(x.declaration.refuses_when) ? ["names a refuses_when"] : []) + keys(get(x, "declaration.discharge.observational")).filter(k, k != "shows").map(k, "holds the refusal case " + k) + (keys(x.declaration.discharge).exists(k, k in ["structural", "comparative", "derivational"]) ? [] : ["needs structural, comparative or derivational evidence"])'
      when: 'x.declaration.form != "refusal"'
      check: 'size(wrong) == 0'
      at: declaration.discharge
      says: '"a property " + join(wrong, "; ")'
    - condition: obligation_without_assertion
      over: closure
      kind: platform_constitution
      let:
        - name: cited
          value: 'flatten(artifacts("platform_invariant").map(i, i.declaration.requirement))'
        - name: uncited
          value: 'x.declaration.obligations.filter(o, !(o in cited))'
      check: 'size(uncited) == 0'
      at: declaration.obligations
      says: '"no admitted invariant cites " + join(uncited, ", ")'
```

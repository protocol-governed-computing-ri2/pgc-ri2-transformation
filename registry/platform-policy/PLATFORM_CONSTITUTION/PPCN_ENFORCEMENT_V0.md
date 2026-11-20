# PPCN_ENFORCEMENT_V0 — Constitution: enforcement and refusal

identity: `platform::PPCN_ENFORCEMENT_V0`

This constitution sets how the platform turns obligations into refusals. An obligation is a
requirement of the standard. A row of a constitution is the form the platform checks. A refusal is what happens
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
| **Standard revision** | `06749db` |
| **Applies to** | Artifacts in all four lanes |

## What it holds

**Every obligation in force has an assertion.** Each row of a constitution's decision table is
one obligation. Its condition is the assertion, or its gap says why none exists yet.

**Every assertion names its obligation, refuses only what it forbids, and can actually refuse.**

**Every determination runs every rule its closure supplies, before the effect it governs.**

**A refusal shows its grounds and its cause.** A rule refusal and a closure failure look different.

**A refusal is total.** Nothing overrides it, nothing partly goes ahead, and no rule only warns.

## Two ways an obligation is covered

`2f` speaks of assertions that refuse a proposal. A **refusal** row, one that names a condition, is such an assertion.
Some obligations constrain the platform's own mechanism instead, such as "construction is
reproducible". No proposal can violate those, so no determination can refuse one. A **property**
row covers them, and conformance proves it by structure, comparison or re-derivation
(`7a` §7). Such a property names its gap `by_construction`, and the test that proves it. A property
with the gap `pending` covers nothing yet: it marks a check a later activity or slice must build.

## How each requirement is enforced

**The machine block's `enforcement` holds one row for each requirement of part `2f`.** A row
names where the rule runs, and the condition the checker reports when it refuses. A row with no
condition names its gap instead: `pending` when a later activity or slice refuses it,
`by_construction` when construction's own code makes it hold, and `not_platform` when it binds
the standard. A refusal names the row by its constitution and requirement:
`platform::PPCN_ENFORCEMENT_V0#EN-1`. Read each requirement
in part `2f` of the standard, at the revision this constitution names.

## Conditions it defines

**This constitution states each rule below as a condition, in the condition language.**
The checker evaluates the condition, and refuses where it finds a violation.

| Condition | Refuses |
|---|---|
| `row_form_and_evidence_disagree` | A row that names a condition takes evidence other than observational, or a gap; a row without one takes observational evidence |
| `obligation_without_assertion` | A row names neither a condition nor a gap |
| `condition_has_no_home` | A row names a condition that construction does not report itself and no constitution defines |
| `condition_has_no_home` | A constitution defines a condition construction reports itself, or one another constitution also defines |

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
  applies_to: [platform_policy, platform_behavior, domain_policy, domain_behavior]
  standard_revision: "06749db"
  enforcement:
    - {requirement: EN-1, title: "every obligation in force has an assertion", checked: construction.composition, refuses_when: obligation_without_assertion, evidence: observational}
    - {requirement: EN-2, title: "every assertion names the obligation it enforces", checked: construction.throughout, refuses_when: declaration_value_misfits_contract, evidence: observational, reason: "Each condition sits in the row of the requirement it enforces, and the constitution contract requires the requirement field"}
    - {requirement: EN-3, title: "an assertion refuses only what its obligation forbids", checked: construction.throughout, evidence: derivational, gap: pending, reason: "Conformance compares each condition with its requirement. Nothing does yet; the reading view shows the two side by side"}
    - {requirement: EN-4, title: "an assertion refuses only what its obligation forbids", checked: construction.throughout, evidence: derivational, gap: pending, reason: "Same as EN-3"}
    - {requirement: EN-5, title: "every refusal row can actually refuse", checked: construction.composition, refuses_when: row_form_and_evidence_disagree, evidence: observational}
    - {requirement: EN-6, title: "every supplied rule runs, before its effect", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "parity: every refusal case", reason: "Construction applies every condition of the closure to every proposal"}
    - {requirement: EN-7, title: "every supplied rule runs, before its effect", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "parity: every refusal case", reason: "Same as AI-4"}
    - {requirement: EN-8, title: "a refusal shows what refused what, and why", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "parity: record checks", reason: "Check: the record must name the closure and the authority, not only the proposal and the violations"}
    - {requirement: EN-9, title: "a rule refusal and a closure failure look different", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "test to write", reason: "Same as CA-12"}
    - {requirement: EN-10, title: "a refusal is total, final and never a warning", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "parity: every refusal case", reason: "Same as AI-7 and GC-6"}
    - {requirement: EN-11, title: "a refusal is total, final and never a warning", checked: construction.composition, refuses_when: condition_has_no_home, evidence: observational, reason: "Construction refuses a row whose condition nothing evaluates. Its violation would produce not even a report"}
    - {requirement: EN-12, title: "refusals leave full evidence, and evidence decides nothing", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "parity: record checks", reason: "Same as AI-14"}
    - {requirement: EN-13, title: "refusals leave full evidence, and evidence decides nothing", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "test to write", reason: "Same as AI-15"}
    - {requirement: EN-14, title: "a refusal shows what refused what, and why", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "parity: every refusal case", reason: "A refusal exits with failure and writes no snapshot"}
  conditions:
    - condition: condition_has_no_home
      over: closure
      kind: platform_constitution
      each: 'as_list(get(x, "declaration.enforcement")).filter(r, has(r.refuses_when)).map(r, r.refuses_when)'
      check: 'it in built_in || artifacts("platform_constitution").exists(c, it in as_list(get(c, "declaration.conditions")).map(e, e.condition))'
      at: declaration.enforcement
      says: '"nothing evaluates " + it'
    - condition: condition_has_no_home
      over: closure
      kind: platform_constitution
      each: 'distinct(as_list(get(x, "declaration.conditions")).map(e, e.condition))'
      check: '!(it in built_in) && size(artifacts("platform_constitution").filter(c, it in as_list(get(c, "declaration.conditions")).map(e, e.condition))) == 1'
      at: declaration.conditions
      says: 'it in built_in ? it + " is reported by construction itself, and defined again here" : it + " is defined by more than one constitution"'
    - condition: row_form_and_evidence_disagree
      over: closure
      kind: platform_constitution
      each: 'as_list(get(x, "declaration.enforcement"))'
      check: 'has(it.refuses_when) ? (it.evidence == "observational" && !has(it.gap)) : it.evidence != "observational"'
      at: declaration.enforcement
      says: 'it.requirement + (has(it.refuses_when) ? " names a condition, so it takes observational evidence and no gap" : " names no condition, so it takes evidence other than observational")'
    - condition: obligation_without_assertion
      over: closure
      kind: platform_constitution
      each: 'as_list(get(x, "declaration.enforcement"))'
      check: 'has(it.refuses_when) || has(it.gap)'
      at: declaration.enforcement
      says: 'it.requirement + " names neither a condition nor a gap"'
```

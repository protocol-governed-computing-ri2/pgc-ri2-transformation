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
| **Standard revision** | `06749db` |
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

## How each requirement is enforced

**The machine block's `enforcement` holds one row for each requirement of part `4d`.** A row
names where the rule runs, and the condition the checker reports when it refuses. A row with no
condition names its gap instead: `pending` when a later activity or slice refuses it,
`by_construction` when construction's own code makes it hold, and `not_platform` when it binds
the standard. `tools/derive_assertions.py` turns each row into one invariant, named after its
requirement: the row for TR-1 gives `platform::PPIV_TR_1_V0`. Read each requirement
in part `4d` of the standard, at the revision this constitution names.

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
    - platform::PPIV_TR_1_V0
    - platform::PPIV_TR_2_V0
    - platform::PPIV_TR_3_V0
    - platform::PPIV_TR_3A_V0
    - platform::PPIV_TR_4_V0
    - platform::PPIV_TR_5_V0
    - platform::PPIV_TR_5A_V0
    - platform::PPIV_TR_6_V0
    - platform::PPIV_TR_7_V0
    - platform::PPIV_TR_8_V0
    - platform::PPIV_TR_9_V0
    - platform::PPIV_TR_10_V0
    - platform::PPIV_TR_11_V0
    - platform::PPIV_TR_12_V0
    - platform::PPIV_TR_13_V0
    - platform::PPIV_TR_14_V0
    - platform::PPIV_TR_15_V0
    - platform::PPIV_TR_15A_V0
    - platform::PPIV_TR_16_V0
    - platform::PPIV_TR_17_V0
    - platform::PPIV_TR_18_V0
    - platform::PPIV_TR_19_V0
    - platform::PPIV_TR_20_V0
    - platform::PPIV_TR_21_V0
    - platform::PPIV_TR_22_V0
    - platform::PPIV_TR_23_V0
    - platform::PPIV_TR_24_V0
    - platform::PPIV_TR_25_V0
  standard_revision: "06749db"
  enforcement:
    - {requirement: TR-1, title: "a dossier records a change and never joins the system", checked: transformation, evidence: structural, gap: pending, reason: "waits for transformation"}
    - {requirement: TR-2, title: "governed content lives in declared registers", checked: transformation, evidence: structural, gap: pending, reason: "waits for transformation"}
    - {requirement: TR-3, title: "phase rules are declared data, and every one runs", checked: transformation, evidence: structural, gap: pending, reason: "waits for transformation"}
    - {requirement: TR-3a, title: "every refusal invariant can actually refuse", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "test to write", reason: "The planted-defect suite. Test: every condition has at least one planted defect"}
    - {requirement: TR-4, title: "phase rules are declared data, and every one runs", checked: transformation, evidence: structural, gap: pending, reason: "waits for transformation"}
    - {requirement: TR-5, title: "governed content lives in declared registers", checked: transformation, evidence: structural, gap: pending, reason: "waits for transformation"}
    - {requirement: TR-5a, title: "governed content lives in declared registers", checked: transformation, evidence: structural, gap: pending, reason: "waits for transformation"}
    - {requirement: TR-6, title: "business language stays apart from bound identity", checked: transformation, evidence: comparative, gap: pending, reason: "waits for transformation"}
    - {requirement: TR-7, title: "business language stays apart from bound identity", checked: transformation, evidence: comparative, gap: pending, reason: "waits for transformation"}
    - {requirement: TR-8, title: "only the rule set decides whether a document proceeds", checked: transformation, evidence: structural, gap: pending, reason: "waits for transformation"}
    - {requirement: TR-9, title: "an open question is asked, never guessed", checked: transformation, evidence: structural, gap: pending, reason: "waits for transformation"}
    - {requirement: TR-10, title: "human content enters once and survives both ways", checked: transformation, evidence: comparative, gap: pending, reason: "waits for transformation"}
    - {requirement: TR-11, title: "human content enters once and survives both ways", checked: transformation, evidence: comparative, gap: pending, reason: "waits for transformation"}
    - {requirement: TR-12, title: "a person accepts at a declared gate", checked: transformation, evidence: structural, gap: pending, reason: "waits for transformation"}
    - {requirement: TR-13, title: "any worker gives the same registers from the same answers", checked: transformation, evidence: comparative, gap: pending, reason: "waits for transformation"}
    - {requirement: TR-14, title: "a projected phase is generated, never hand-written", checked: transformation, evidence: derivational, gap: pending, reason: "waits for transformation"}
    - {requirement: TR-15, title: "a transformation is judged against a frozen baseline", checked: transformation, evidence: structural, gap: pending, reason: "waits for transformation"}
    - {requirement: TR-15a, title: "genesis meets its own rules and its profile", checked: construction.admission, refuses_when: proposal_carries_policy_artifact, evidence: observational}
    - {requirement: TR-16, title: "a claim about the system is read, never asserted", checked: transformation, evidence: structural, gap: pending, reason: "waits for transformation"}
    - {requirement: TR-17, title: "realization follows the design alone", checked: transformation, evidence: comparative, gap: pending, reason: "waits for transformation"}
    - {requirement: TR-18, title: "realization follows the design alone", checked: transformation, evidence: comparative, gap: pending, reason: "waits for transformation"}
    - {requirement: TR-19, title: "an amendment never states less than it replaces", checked: transformation, evidence: structural, gap: pending, reason: "waits for transformation"}
    - {requirement: TR-20, title: "realization covers everything asked, and nothing else", checked: transformation, evidence: structural, gap: pending, reason: "waits for transformation"}
    - {requirement: TR-21, title: "realization covers everything asked, and nothing else", checked: transformation, evidence: structural, gap: pending, reason: "waits for transformation"}
    - {requirement: TR-22, title: "a transformation is complete only when its result runs", checked: transformation, evidence: structural, gap: pending, reason: "waits for transformation"}
    - {requirement: TR-23, title: "a transformation is complete only when its result runs", checked: transformation, evidence: structural, gap: pending, reason: "waits for transformation"}
    - {requirement: TR-24, title: "two readers of a rule set read one declaration", checked: transformation, evidence: structural, gap: pending, reason: "waits for transformation"}
    - {requirement: TR-25, title: "governed content lives in declared registers", checked: transformation, evidence: structural, gap: pending, reason: "waits for transformation"}
```

# PPCN_EXECUTION_V0 — Constitution: execution

identity: `platform::PPCN_EXECUTION_V0`

This constitution sets how a run behaves. Execution carries out what the sealed snapshot already
decided. It moves only on declared outcomes, by routing the snapshot holds, and refuses wherever the
declarations give no answer. It decides nothing of its own.

| | |
|---|---|
| **Kind** | `platform_constitution`, code `PPCN` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Restates** | Execution Model (`3a`) |
| **Obligations** | EX-1 to EX-18, every requirement of `3a` |
| **Standard revision** | `06749db` |
| **Applies to** | Artifacts in all four lanes |

## What it holds

**Execution originates nothing.** Every step carries out behavior the snapshot already holds.

**Routing comes from the snapshot alone**, and only a declared outcome moves a run forward.

**An undeclared or unrouted outcome stops the run**, at every level of a composition. So does a
result that does not fit its contract.

**Where the declarations are silent, the run refuses.** Nothing retries, falls back or picks a
default on its own.

**Only a store's owner writes it**, every effect leaves through a declared surface, an event never
starts a run, and how a request arrived changes nothing.

**Every run leaves evidence of its path**, so a stranger can check it against the snapshot.

## How each requirement is enforced

**The machine block's `enforcement` holds one row for each requirement of part `3a`.** A row
names where the rule runs, and the condition the checker reports when it refuses. A row with no
condition names its gap instead: `pending` when a later activity or slice refuses it,
`by_construction` when construction's own code makes it hold, and `not_platform` when it binds
the standard. `tools/derive_assertions.py` turns each row into one invariant, named after its
requirement: the row for EX-1 gives `platform::PPIV_EX_1_V0`. Read each requirement
in part `3a` of the standard, at the revision this constitution names.

## Machine block

```yaml
envelope:
  identity: platform::PPCN_EXECUTION_V0
  version: 0
  kind: platform_constitution
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  restates: 3a
  obligations: [EX-1, EX-2, EX-3, EX-4, EX-5, EX-6, EX-7, EX-8, EX-9, EX-10, EX-11, EX-12, EX-13, EX-14, EX-15, EX-16, EX-17, EX-18]
  applies_to: [platform_policy, platform_behavior, domain_policy, domain_behavior]
  invariants:
    - platform::PPIV_EX_1_V0
    - platform::PPIV_EX_2_V0
    - platform::PPIV_EX_3_V0
    - platform::PPIV_EX_4_V0
    - platform::PPIV_EX_5_V0
    - platform::PPIV_EX_6_V0
    - platform::PPIV_EX_7_V0
    - platform::PPIV_EX_8_V0
    - platform::PPIV_EX_9_V0
    - platform::PPIV_EX_10_V0
    - platform::PPIV_EX_11_V0
    - platform::PPIV_EX_12_V0
    - platform::PPIV_EX_13_V0
    - platform::PPIV_EX_14_V0
    - platform::PPIV_EX_15_V0
    - platform::PPIV_EX_16_V0
    - platform::PPIV_EX_17_V0
    - platform::PPIV_EX_18_V0
  standard_revision: "06749db"
  enforcement:
    - {requirement: EX-1, title: "execution uses only what the snapshot holds", checked: execution, evidence: structural, gap: pending, reason: "waits for execution"}
    - {requirement: EX-2, title: "routing comes from the snapshot alone", checked: execution, evidence: structural, gap: pending, reason: "waits for execution"}
    - {requirement: EX-3, title: "routing comes from the snapshot alone", checked: execution, evidence: structural, gap: pending, reason: "waits for execution"}
    - {requirement: EX-4, title: "routing comes from the snapshot alone", checked: execution, evidence: structural, gap: pending, reason: "waits for execution"}
    - {requirement: EX-5, title: "an undeclared or unrouted outcome stops the run", checked: execution, evidence: structural, gap: pending, reason: "Execution does not exist yet. It claimed `outcome_undeclared_or_unrouted`, which nothing evaluates"}
    - {requirement: EX-6, title: "where the declarations are silent, the run refuses", checked: execution, evidence: structural, gap: pending, reason: "waits for execution"}
    - {requirement: EX-7, title: "execution uses only what the snapshot holds", checked: execution, evidence: structural, gap: pending, reason: "waits for execution"}
    - {requirement: EX-8, title: "every change is a governed transition", checked: construction.throughout, evidence: structural, gap: pending, reason: "Transitions happen at execution"}
    - {requirement: EX-9, title: "only a store's owner writes it", checked: execution, evidence: structural, gap: pending, reason: "waits for execution"}
    - {requirement: EX-10, title: "effects leave only through declared surfaces", checked: execution, evidence: structural, gap: pending, reason: "waits for execution"}
    - {requirement: EX-11, title: "an event never starts a run", checked: execution, evidence: structural, gap: pending, reason: "waits for execution"}
    - {requirement: EX-12, title: "a step's result fits its contract", checked: execution, evidence: structural, gap: pending, reason: "Execution does not exist yet. It claimed `step_result_misfits_contract`, which nothing evaluates"}
    - {requirement: EX-13, title: "how a request arrived changes nothing", checked: execution, evidence: structural, gap: pending, reason: "waits for execution"}
    - {requirement: EX-14, title: "where the declarations are silent, the run refuses", checked: execution, evidence: structural, gap: pending, reason: "waits for execution"}
    - {requirement: EX-15, title: "the record classification meets the evidence floor", checked: construction.composition, refuses_when: classification_misses_the_evidence_floor, evidence: observational}
    - {requirement: EX-16, title: "a refusal shows what refused what, and why", checked: construction.throughout, evidence: structural, gap: pending, reason: "Outcomes exist at execution"}
    - {requirement: EX-17, title: "routing comes from the snapshot alone", checked: execution, evidence: structural, gap: pending, reason: "waits for execution"}
    - {requirement: EX-18, title: "an undeclared or unrouted outcome stops the run", checked: execution, evidence: structural, gap: pending, reason: "Execution does not exist yet. It claimed `outcome_undeclared_or_unrouted`, which nothing evaluates"}
```

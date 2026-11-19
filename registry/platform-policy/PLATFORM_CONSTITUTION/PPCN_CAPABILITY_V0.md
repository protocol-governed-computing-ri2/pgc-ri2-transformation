# PPCN_CAPABILITY_V0 — Constitution: capabilities

identity: `platform::PPCN_CAPABILITY_V0`

This constitution sets what a capability is: a unit of behavior reached only through its declared
contract. The contract closes the capability's inputs, outputs and outcomes, and says whether it has
effects and whether it is deterministic. A binding names the component that realizes it, by digest.
On the platform side, `PBCT` declares a transform and `PBCS` a side effect.

| | |
|---|---|
| **Kind** | `platform_constitution`, code `PPCN` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Restates** | Capability (`3d`) |
| **Obligations** | CP-1 to CP-13, every requirement of `3d` |
| **Standard revision** | `06749db` |
| **Applies to** | Artifacts in all four lanes |

## What it holds

**A capability is reached only through its contract**, and the contract closes everything it
exposes.

**A transform never reaches an effect**, directly or through other capabilities. Every effect
passes through a declared side effect.

**A binding is declared by digest, resolves before dispatch, and changes nothing the contract
says.** Any realization of a contract gives the same consequences.

**A result that is not a declared outcome is never routed on**, and a composed step answers for its
contract's whole outcome set.

**A capability grants no authority**, and being reachable is not permission.

## How each requirement is enforced

**The machine block's `enforcement` holds one row for each requirement of part `3d`.** A row
names where the rule runs, and the condition the checker reports when it refuses. A row with no
condition names its gap instead: `pending` when a later activity or slice refuses it,
`by_construction` when construction's own code makes it hold, and `not_platform` when it binds
the standard. `tools/derive_assertions.py` turns each row into one invariant, named after its
requirement: the row for CP-1 gives `platform::PPIV_CP_1_V0`. Read each requirement
in part `3d` of the standard, at the revision this constitution names.

## Machine block

```yaml
envelope:
  identity: platform::PPCN_CAPABILITY_V0
  version: 0
  kind: platform_constitution
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  restates: 3d
  obligations: [CP-1, CP-2, CP-3, CP-4, CP-5, CP-6, CP-7, CP-8, CP-9, CP-10, CP-11, CP-12, CP-13]
  applies_to: [platform_policy, platform_behavior, domain_policy, domain_behavior]
  invariants:
    - platform::PPIV_CP_1_V0
    - platform::PPIV_CP_2_V0
    - platform::PPIV_CP_3_V0
    - platform::PPIV_CP_4_V0
    - platform::PPIV_CP_5_V0
    - platform::PPIV_CP_6_V0
    - platform::PPIV_CP_7_V0
    - platform::PPIV_CP_8_V0
    - platform::PPIV_CP_9_V0
    - platform::PPIV_CP_10_V0
    - platform::PPIV_CP_11_V0
    - platform::PPIV_CP_12_V0
    - platform::PPIV_CP_13_V0
  standard_revision: "06749db"
  enforcement:
    - {requirement: CP-1, title: "a capability is reached only through its contract", checked: execution, evidence: structural, gap: pending, reason: "waits for execution"}
    - {requirement: CP-2, title: "a capability contract closes its inputs, outputs and outcomes", checked: construction.declaration, evidence: structural, gap: pending, reason: "A condition is still to write. Check that the capability contract kind requires closed inputs, outputs, outcomes and an effect disposition. If it does, this is mechanical"}
    - {requirement: CP-3, title: "a capability is reached only through its contract", checked: execution, evidence: structural, gap: pending, reason: "waits for execution"}
    - {requirement: CP-4, title: "an undeclared or unrouted outcome stops the run", checked: execution, evidence: structural, gap: pending, reason: "Routing happens at execution. It claimed `outcome_undeclared_or_unrouted`, which nothing evaluates"}
    - {requirement: CP-5, title: "execution uses only what the snapshot holds", checked: execution, evidence: structural, gap: pending, reason: "waits for execution"}
    - {requirement: CP-6, title: "a capability is reached only through its contract", checked: execution, evidence: structural, gap: pending, reason: "waits for execution"}
    - {requirement: CP-7, title: "a transform never reaches an effect", checked: construction.declaration, refuses_when: transform_reaches_an_effecting_capability, evidence: observational}
    - {requirement: CP-8, title: "effects leave only through declared surfaces", checked: execution, evidence: structural, gap: pending, reason: "waits for execution"}
    - {requirement: CP-9, title: "a binding is declared and changes nothing", checked: construction.resolution, evidence: structural, gap: pending, reason: "Bindings dispatch at execution"}
    - {requirement: CP-10, title: "any realization of a contract gives the same consequences", checked: execution, evidence: comparative, gap: pending, reason: "waits for execution"}
    - {requirement: CP-11, title: "only normative elements govern", checked: construction.composition, refuses_when: governed_by_names_an_element_without_authority, evidence: observational}
    - {requirement: CP-12, title: "a capability contract closes its inputs, outputs and outcomes", checked: construction.declaration, evidence: structural, gap: pending, reason: "Captured inputs are recorded at execution. Declaring non-determinism becomes a contract field then"}
    - {requirement: CP-13, title: "every reachable outcome has an answer", checked: construction.structure, evidence: structural, gap: pending, reason: "Slice 1 has no composed steps. Construction refuses this once the kind exists. It claimed `reachable_outcome_has_no_answer`, which nothing evaluates"}
```

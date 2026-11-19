# PPCN_RUNTIME_V0 — Constitution: the runtime

identity: `platform::PPCN_RUNTIME_V0`

This constitution sets what the runtime is: the part of the platform that carries out runs. It is
defined by what it may not do. It checks the snapshot, runs what the snapshot determines, records
what happened, and refuses wherever the declarations run out. It decides nothing that could change a
governed consequence.

| | |
|---|---|
| **Kind** | `platform_constitution`, code `PPCN` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Restates** | Runtime (`3c`) |
| **Obligations** | RT-1 to RT-13, every requirement of `3c` |
| **Standard revision** | `06749db` |
| **Applies to** | Artifacts in all four lanes |

## What it holds

**The runtime consumes only an accepted snapshot, an interaction and declared governed state.** It
checks the snapshot whole before it runs anything, and never changes it.

**The runtime holds no domain meaning**, offers no extension point, and never works out what governs.

**The runtime decides only what cannot change a consequence**, so any conforming runtime gives the
same consequences.

**Where the declarations run out, the runtime refuses.** It never defaults, retries or interprets.

**The runtime carries nothing between runs**, and evidences every determination it makes.

## How each requirement is enforced

**The machine block's `enforcement` holds one row for each requirement of part `3c`.** A row
names where the rule runs, and the condition the checker reports when it refuses. A row with no
condition names its gap instead: `pending` when a later activity or slice refuses it,
`by_construction` when construction's own code makes it hold, and `not_platform` when it binds
the standard. `tools/derive_assertions.py` turns each row into one invariant, named after its
requirement: the row for RT-1 gives `platform::PPIV_RT_1_V0`. Read each requirement
in part `3c` of the standard, at the revision this constitution names.

## Machine block

```yaml
envelope:
  identity: platform::PPCN_RUNTIME_V0
  version: 0
  kind: platform_constitution
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  restates: 3c
  obligations: [RT-1, RT-2, RT-3, RT-4, RT-5, RT-6, RT-7, RT-8, RT-9, RT-10, RT-11, RT-12, RT-13]
  applies_to: [platform_policy, platform_behavior, domain_policy, domain_behavior]
  invariants:
    - platform::PPIV_RT_1_V0
    - platform::PPIV_RT_2_V0
    - platform::PPIV_RT_3_V0
    - platform::PPIV_RT_4_V0
    - platform::PPIV_RT_5_V0
    - platform::PPIV_RT_6_V0
    - platform::PPIV_RT_7_V0
    - platform::PPIV_RT_8_V0
    - platform::PPIV_RT_9_V0
    - platform::PPIV_RT_10_V0
    - platform::PPIV_RT_11_V0
    - platform::PPIV_RT_12_V0
    - platform::PPIV_RT_13_V0
  standard_revision: "06749db"
  enforcement:
    - {requirement: RT-1, title: "the runtime holds no domain meaning", checked: execution, evidence: structural, gap: pending, reason: "waits for execution"}
    - {requirement: RT-2, title: "execution uses only what the snapshot holds", checked: execution, evidence: structural, gap: pending, reason: "waits for execution"}
    - {requirement: RT-3, title: "acceptance checks the whole snapshot before anything runs", checked: acceptance, evidence: structural, gap: by_construction, proof: "acceptance: every case", reason: "Acceptance refuses the whole snapshot on any failure. It claimed `snapshot_fails_an_acceptance_check`, which nothing evaluates"}
    - {requirement: RT-4, title: "a sealed snapshot never changes", checked: sealing, evidence: structural, gap: by_construction, proof: "none needed", reason: "Acceptance only reads the snapshot"}
    - {requirement: RT-5, title: "a snapshot means the same on every agent", checked: execution, evidence: comparative, gap: pending, reason: "waits for execution"}
    - {requirement: RT-6, title: "where the declarations are silent, the run refuses", checked: execution, evidence: structural, gap: pending, reason: "waits for execution"}
    - {requirement: RT-7, title: "effects leave only through declared surfaces", checked: execution, evidence: structural, gap: pending, reason: "waits for execution"}
    - {requirement: RT-8, title: "evidence is written as the decision is made", checked: construction.throughout, evidence: structural, gap: pending, reason: "The runtime arrives in a later slice"}
    - {requirement: RT-9, title: "where the declarations are silent, the run refuses", checked: execution, evidence: structural, gap: pending, reason: "waits for execution"}
    - {requirement: RT-10, title: "the runtime carries nothing between runs", checked: execution, evidence: structural, gap: pending, reason: "waits for execution"}
    - {requirement: RT-11, title: "the runtime holds no domain meaning", checked: execution, evidence: structural, gap: pending, reason: "waits for execution"}
    - {requirement: RT-12, title: "a snapshot means the same on every agent", checked: execution, evidence: comparative, gap: pending, reason: "waits for execution"}
    - {requirement: RT-13, title: "the runtime never works out what governs", checked: execution, evidence: structural, gap: pending, reason: "waits for execution"}
```

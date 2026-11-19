# PPCN_SNAPSHOT_V0 — Constitution: the snapshot

identity: `platform::PPCN_SNAPSHOT_V0`

This constitution sets what a snapshot is: the sealed, self-describing whole that execution runs
against. Construction decides what may run. Sealing fixes it. Acceptance checks it before anything
runs, and execution uses nothing else.

| | |
|---|---|
| **Kind** | `platform_constitution`, code `PPCN` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Restates** | Snapshot (`3b`) |
| **Obligations** | SN-1 to SN-14, every requirement of `3b` |
| **Standard revision** | `06749db` |
| **Applies to** | Artifacts in all four lanes |

## What it holds

**A sealed snapshot never changes.** A change builds a successor with a new identity.

**A snapshot's identity comes from its content**, over every part, the self-description included.

**A snapshot says what it holds and what it claims**: its parts, their integrity, its provenance and
its profile.

**The snapshot does not write the profile it claims.** The profile and every policy artifact reach
construction in the closure, never among the candidates.

**Acceptance checks the whole snapshot before anything runs**, and refuses it whole if any check
fails.

**Execution uses only what the snapshot holds**, and means the same on every agent.

**The first snapshot meets every one of these rules.**

## How each requirement is enforced

**The machine block's `enforcement` holds one row for each requirement of part `3b`.** A row
names where the rule runs, and the condition the checker reports when it refuses. A row with no
condition names its gap instead: `pending` when a later activity or slice refuses it,
`by_construction` when construction's own code makes it hold, and `not_platform` when it binds
the standard. `tools/derive_assertions.py` turns each row into one invariant, named after its
requirement: the row for SN-1 gives `platform::PPIV_SN_1_V0`. Read each requirement
in part `3b` of the standard, at the revision this constitution names.

## Machine block

```yaml
envelope:
  identity: platform::PPCN_SNAPSHOT_V0
  version: 0
  kind: platform_constitution
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  restates: 3b
  obligations: [SN-1, SN-2, SN-3, SN-4, SN-5, SN-6, SN-7, SN-8, SN-9, SN-10, SN-11, SN-12, SN-13, SN-14]
  applies_to: [platform_policy, platform_behavior, domain_policy, domain_behavior]
  invariants:
    - platform::PPIV_SN_1_V0
    - platform::PPIV_SN_2_V0
    - platform::PPIV_SN_3_V0
    - platform::PPIV_SN_4_V0
    - platform::PPIV_SN_5_V0
    - platform::PPIV_SN_6_V0
    - platform::PPIV_SN_7_V0
    - platform::PPIV_SN_8_V0
    - platform::PPIV_SN_9_V0
    - platform::PPIV_SN_10_V0
    - platform::PPIV_SN_11_V0
    - platform::PPIV_SN_12_V0
    - platform::PPIV_SN_13_V0
    - platform::PPIV_SN_14_V0
  standard_revision: "06749db"
  enforcement:
    - {requirement: SN-1, title: "a sealed snapshot never changes", checked: sealing, evidence: structural, gap: by_construction, proof: "baseline: a tampered baseline", reason: "Snapshots are named by their digest, so any change gives a different one"}
    - {requirement: SN-2, title: "a snapshot's identity comes from its content", checked: sealing, evidence: structural, gap: by_construction, proof: "acceptance: the sealed genesis", reason: "Acceptance computes the identity from every leaf"}
    - {requirement: SN-3, title: "a snapshot's identity comes from its content", checked: sealing, evidence: structural, gap: by_construction, proof: "format tests", reason: "Same as SN-2"}
    - {requirement: SN-4, title: "execution uses only what the snapshot holds", checked: execution, evidence: structural, gap: pending, reason: "waits for execution"}
    - {requirement: SN-5, title: "a snapshot says what it holds and what it claims", checked: sealing, evidence: derivational, gap: by_construction, proof: "acceptance: the profile names a discharge acceptance cannot perform", reason: "The self-description lists leaves, integrity, provenance and profile"}
    - {requirement: SN-6, title: "a snapshot says what it holds and what it claims", checked: sealing, evidence: derivational, gap: by_construction, proof: "acceptance: the sealed genesis", reason: "Check: the identity covers the self-description"}
    - {requirement: SN-7, title: "a proposal never carries the policy that judges it", checked: construction.admission, refuses_when: proposal_carries_policy_artifact, evidence: observational}
    - {requirement: SN-8, title: "acceptance checks the whole snapshot before anything runs", checked: acceptance, evidence: structural, gap: by_construction, proof: "acceptance: every case", reason: "Acceptance checks integrity, identity, totality and profile. It claimed `snapshot_fails_an_acceptance_check`, which nothing evaluates"}
    - {requirement: SN-9, title: "acceptance checks the whole snapshot before anything runs", checked: acceptance, evidence: structural, gap: by_construction, proof: "acceptance: every case", reason: "Same as RT-3. It claimed `snapshot_fails_an_acceptance_check`, which nothing evaluates"}
    - {requirement: SN-10, title: "execution uses only what the snapshot holds", checked: execution, evidence: structural, gap: pending, reason: "waits for execution"}
    - {requirement: SN-11, title: "a snapshot means the same on every agent", checked: execution, evidence: comparative, gap: pending, reason: "waits for execution"}
    - {requirement: SN-12, title: "a sealed snapshot never changes", checked: sealing, evidence: structural, gap: by_construction, proof: "baseline: a baseline artifact changed in place", reason: "Change goes through a successor snapshot"}
    - {requirement: SN-13, title: "the first snapshot meets every snapshot rule", checked: acceptance, evidence: structural, gap: by_construction, proof: "acceptance: the sealed genesis", reason: "Genesis passes the same acceptance as any snapshot"}
    - {requirement: SN-14, title: "a snapshot says what it holds and what it claims", checked: sealing, evidence: derivational, gap: by_construction, proof: "format tests", reason: "Check: the specification states what the whole digest covers"}
```

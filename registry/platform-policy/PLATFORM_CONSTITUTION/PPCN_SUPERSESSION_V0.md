# PPCN_SUPERSESSION_V0 — Constitution: supersession

identity: `platform::PPCN_SUPERSESSION_V0`

This constitution sets how one artifact retires another. A successor declares the artifact it
supersedes. From then on, nothing may name the predecessor, execution no longer reaches it, and the
record still keeps it.

| | |
|---|---|
| **Kind** | `platform_constitution`, code `PPCN` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Restates** | Supersession (`4e`) |
| **Obligations** | SU-1 to SU-12, every requirement of `4e` |
| **Standard revision** | `06749db` |
| **Applies to** | Artifacts in all four lanes |

## What it holds

**The successor declares the supersession once**, in the `supersedes` field of its envelope's
governance.

**Supersession never moves a reference.** A reference keeps naming its exact identity.

**Nothing names a superseded artifact** except the successor's declaration. Retiring an artifact is
complete only when every referrer names the successor.

**A superseded artifact leaves execution and stays in the record.** No mechanism deletes it. Only a
person deletes it, through a governed transformation, when nothing still depends on it.

**An amendment keeps meaning.** A change to what an artifact means takes a new identity.

Supersession is optional. Most changes amend in place. A designer chooses supersession when the old
identity must stay distinct: when something claimed it, ran under it, or must name it later.

## How each requirement is enforced

**The machine block's `enforcement` holds one row for each requirement of part `4e`.** A row
names where the rule runs, and the condition the checker reports when it refuses. A row with no
condition names its gap instead: `pending` when a later activity or slice refuses it,
`by_construction` when construction's own code makes it hold, and `not_platform` when it binds
the standard. `tools/derive_assertions.py` turns each row into one invariant, named after its
requirement: the row for SU-1 gives `platform::PPIV_SU_1_V0`. Read each requirement
in part `4e` of the standard, at the revision this constitution names.

## Machine block

```yaml
envelope:
  identity: platform::PPCN_SUPERSESSION_V0
  version: 0
  kind: platform_constitution
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  restates: 4e
  obligations: [SU-1, SU-2, SU-3, SU-4, SU-5, SU-6, SU-7, SU-8, SU-9, SU-10, SU-11, SU-12]
  applies_to: [platform_policy, platform_behavior, domain_policy, domain_behavior]
  invariants:
    - platform::PPIV_SU_1_V0
    - platform::PPIV_SU_2_V0
    - platform::PPIV_SU_3_V0
    - platform::PPIV_SU_4_V0
    - platform::PPIV_SU_5_V0
    - platform::PPIV_SU_6_V0
    - platform::PPIV_SU_7_V0
    - platform::PPIV_SU_8_V0
    - platform::PPIV_SU_9_V0
    - platform::PPIV_SU_10_V0
    - platform::PPIV_SU_11_V0
    - platform::PPIV_SU_12_V0
  standard_revision: "06749db"
  enforcement:
    - {requirement: SU-1, title: "supersession never moves a reference", checked: construction.throughout, refuses_when: reference_to_superseded_identity, evidence: observational, reason: "Baseline case: a candidate that still names the superseded artifact"}
    - {requirement: SU-2, title: "supersession never moves a reference", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "none needed", reason: "Construction has no deletion or renaming. Only a declared supersession supersedes"}
    - {requirement: SU-3, title: "only the successor records a supersession", checked: construction.throughout, evidence: structural, gap: pending, reason: "A condition is still to write. Check: baseline case 'a supersession of an identity the baseline lacks' may already cover it"}
    - {requirement: SU-4, title: "only the successor records a supersession", checked: construction.throughout, evidence: structural, gap: pending, reason: "A condition is still to write. Check: same baseline case as SU-3"}
    - {requirement: SU-5, title: "nothing refers to a superseded artifact", checked: construction.composition, refuses_when: reference_to_superseded_identity, evidence: observational}
    - {requirement: SU-6, title: "nothing refers to a superseded artifact", checked: construction.composition, refuses_when: reference_to_superseded_identity, evidence: observational}
    - {requirement: SU-7, title: "a superseded artifact leaves execution and stays in the record", checked: construction.projection, evidence: structural, gap: pending, reason: "Projections that execution consumes arrive with execution"}
    - {requirement: SU-8, title: "only a recorded human decision deletes", checked: transformation, evidence: structural, gap: pending, reason: "waits for transformation"}
    - {requirement: SU-9, title: "a supersession lists everything it invalidates", checked: construction.composition, evidence: derivational, gap: pending, reason: "Slice 1 has no composition across parties"}
    - {requirement: SU-10, title: "a superseded profile leaves past claims as they were", checked: acceptance, evidence: structural, gap: pending, reason: "Slice 1 has no superseded profile"}
    - {requirement: SU-11, title: "an amendment never changes what an artifact means", checked: construction.admission, refuses_when: identity_kept_while_canonical_form_changed, evidence: observational}
    - {requirement: SU-12, title: "only a recorded human decision deletes", checked: transformation, evidence: structural, gap: pending, reason: "waits for transformation"}
```

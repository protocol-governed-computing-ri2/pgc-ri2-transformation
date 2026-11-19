# PPCN_IDENTITY_V0 — Constitution: identity

identity: `platform::PPCN_IDENTITY_V0`

This constitution sets how the platform knows what each thing is. Identity answers *what is this?*
Addressing answers *where is it?* The platform keeps the two apart. If a thing's location named it,
moving the thing would turn it into something else.

| | |
|---|---|
| **Kind** | `platform_constitution`, code `PPCN` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Restates** | Identity and Addressing (`4c`) |
| **Obligations** | ID-1 to ID-15, every requirement of `4c` |
| **Standard revision** | `06749db` |
| **Applies to** | Artifacts in all four lanes |

## What it holds

**Each artifact defines what it is.** The platform ignores file names and folder paths, reading only
the identity written inside the artifact itself.

**Each identity names exactly one thing.** When two artifacts carry the same identity, the platform
refuses both. It never picks one.

**Each reference finds exactly one thing, or the platform refuses it.** The platform looks the
identity up. It never searches, never takes the closest match, and never falls back to a default.

## Why the platform needs this

Every other rule depends on identity. A rule about `DBWF_CREATE_WALLET_V1` means nothing if the
platform can mistake which artifact that is. Evidence that names an identity proves nothing if two
things can carry it. So construction checks identity first, before any other rule.

## How each requirement is enforced

**The machine block's `enforcement` holds one row for each requirement of part `4c`.** A row
names where the rule runs, and the condition the checker reports when it refuses. A row with no
condition names its gap instead: `pending` when a later activity or slice refuses it,
`by_construction` when construction's own code makes it hold, and `not_platform` when it binds
the standard. `tools/derive_assertions.py` turns each row into one invariant, named after its
requirement: the row for ID-1 gives `platform::PPIV_ID_1_V0`. Read each requirement
in part `4c` of the standard, at the revision this constitution names.

## Machine block

```yaml
envelope:
  identity: platform::PPCN_IDENTITY_V0
  version: 0
  kind: platform_constitution
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  restates: 4c
  obligations: [ID-1, ID-2, ID-3, ID-4, ID-5, ID-6, ID-7, ID-8, ID-9, ID-10, ID-11, ID-12, ID-13, ID-14, ID-15]
  applies_to: [platform_policy, platform_behavior, domain_policy, domain_behavior]
  invariants:
    - platform::PPIV_ID_1_V0
    - platform::PPIV_ID_2_V0
    - platform::PPIV_ID_3_V0
    - platform::PPIV_ID_4_V0
    - platform::PPIV_ID_5_V0
    - platform::PPIV_ID_6_V0
    - platform::PPIV_ID_7_V0
    - platform::PPIV_ID_8_V0
    - platform::PPIV_ID_9_V0
    - platform::PPIV_ID_10_V0
    - platform::PPIV_ID_11_V0
    - platform::PPIV_ID_12_V0
    - platform::PPIV_ID_13_V0
    - platform::PPIV_ID_14_V0
    - platform::PPIV_ID_15_V0
  standard_revision: "06749db"
  enforcement:
    - {requirement: ID-1, title: "each artifact declares its own identity", checked: construction.admission, refuses_when: candidate_declares_no_identity, evidence: observational}
    - {requirement: ID-2, title: "each artifact declares its own identity", checked: construction.admission, refuses_when: candidate_declares_no_identity, evidence: observational}
    - {requirement: ID-3, title: "identity and digests follow meaning, not form", checked: construction.normalization, evidence: structural, gap: by_construction, proof: "format tests", reason: "The canonical form decides identity, not the file's bytes"}
    - {requirement: ID-4, title: "each identity belongs to one artifact", checked: construction.composition, refuses_when: two_candidates_declare_one_identity, evidence: observational}
    - {requirement: ID-5, title: "an amendment never changes what an artifact means", checked: construction.admission, refuses_when: identity_kept_while_canonical_form_changed, evidence: observational}
    - {requirement: ID-6, title: "identities carry no order", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "none needed", reason: "Each artifact declares its version in the envelope, and a successor declares supersession. Construction never reads order from the _V0 at the end of a name, which is only a naming pattern"}
    - {requirement: ID-7, title: "moving an artifact changes nothing about it", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "test to write", reason: "Construction ignores paths. Test: move a file and get the same identity"}
    - {requirement: ID-8, title: "moving an artifact changes nothing about it", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "test to write", reason: "Same as ID-7"}
    - {requirement: ID-9, title: "moving an artifact changes nothing about it", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "test to write", reason: "Same as ID-7"}
    - {requirement: ID-10, title: "each reference matches one identity exactly", checked: construction.resolution, refuses_when: reference_has_no_exact_match_in_index, evidence: observational}
    - {requirement: ID-11, title: "construction considers only what the proposal lists", checked: construction.admission, refuses_when: candidate_differs_from_proposal, evidence: observational}
    - {requirement: ID-12, title: "a namespace names, and grants nothing", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "none needed", reason: "Construction reads authority only from the governance field, never from the platform:: prefix"}
    - {requirement: ID-13, title: "each reference matches one identity exactly", checked: construction.resolution, refuses_when: reference_has_no_exact_match_in_index, evidence: observational}
    - {requirement: ID-14, title: "each reference matches one identity exactly", checked: construction.resolution, refuses_when: reference_has_no_exact_match_in_index, evidence: observational}
    - {requirement: ID-15, title: "a snapshot's identity comes from its content", checked: sealing, evidence: structural, gap: by_construction, proof: "acceptance: the sealed genesis", reason: "The snapshot's identity covers every leaf's identity"}
```

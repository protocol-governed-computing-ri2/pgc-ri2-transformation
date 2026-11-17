# PPIV_RESOLUTION_EXACT_V0 — Resolution is exact

identity: `platform::PPIV_RESOLUTION_EXACT_V0`

**Construction resolves every reference by looking its identity up in the index of admitted
artifacts, exactly as written. A reference with no exact match is refused.** Resolution never
searches folders, never ignores case or spelling differences, never picks the closest match, and
never falls back to a default.

| | |
|---|---|
| **Kind** | `PPIV`, invariant |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_IDENTITY_V0` |
| **Requirement** | ID-14 |
| **Obligation class** | Structural: every reference checked against a finite index |
| **Checked** | At construction, when references are resolved, before any other obligation is evaluated |
| **Accepted by** | The platform architect |

## Why

Choosing among candidates is a decision, and resolution has no authority to make one. If a
misspelled reference quietly resolved to a similar name, the platform would run something nobody
referenced. An unresolved reference means an artifact depends on a thing the platform does not hold.
Admitting it would create a dependency that no rule governs.

## How it refuses

Construction refuses the composition and names each reference that did not resolve, with the
artifact that made it. Nothing is sealed.

## Evidence that it can refuse

| Case | Input | Expected |
|---|---|---|
| **Admitted** | `PBPL_LOCAL_UNSIGNED_V0` refers to `platform::PPEP_LOCAL_UNSIGNED_V0`, which is admitted | Resolves to that artifact |
| **Refused, absent** | A reference to `platform::PPEP_LOCAL_UNSIGNED_V1`, where only `V0` is admitted | Refused. It never falls back to `V0` |
| **Refused, case** | A reference to `platform::ppep_local_unsigned_V0` | Refused. Resolution never normalizes case |
| **Mutation** | Resolution changed to ignore case and take the nearest version | Both refused cases are admitted. So this invariant is what refuses them |
| **Attribution** | Each refused case's refusal record | Names `platform::PPIV_RESOLUTION_EXACT_V0`, not another invariant |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_RESOLUTION_EXACT_V0
  version: 0
  kind: PPIV
  governance:
    authority: platform_authority
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_IDENTITY_V0
  requirement: ID-14
  obligation_class: structural
  checked: construction.resolution
  refuses_when: reference_has_no_exact_match_in_index
  evidence:
    admitted: exact_reference_to_admitted_identity
    refused:
      - absent_version_no_fallback
      - case_differs_no_normalization
    mutation: ignore_case_and_take_nearest_version
    attribution: refusal_record_names_this_invariant
```

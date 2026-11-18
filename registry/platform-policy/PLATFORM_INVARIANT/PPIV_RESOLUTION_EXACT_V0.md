# PPIV_RESOLUTION_EXACT_V0 — Each reference matches one identity exactly

identity: `platform::PPIV_RESOLUTION_EXACT_V0`

**Construction looks up each reference, exactly as written, in the index of admitted artifacts. It
refuses any reference without an exact match.** It never searches folders, ignores case, takes the
closest match, or falls back to a default. It never completes, corrects or normalizes a partial
identity. Resolution finishes before anything that depends on it runs.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_IDENTITY_V0` |
| **Requirement** | ID-14, ID-10, ID-13 |
| **Form** | Refusal |
| **Proven by** | Observation and structure |
| **Checked** | At construction, when it resolves references, before it checks any other rule |
| **Accepted by** | The platform architect |

## Why

Choosing among candidates is a decision, and lookup has no authority to decide. If a misspelled
reference quietly matched a similar name, the platform would run something nobody asked for. An
unmatched reference means an artifact depends on something the platform does not hold, and no rule
governs that dependency.

## How it refuses

Construction refuses the set and names each unmatched reference, with the artifact that made it. It
seals nothing.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Admitted** | `PBPL_LOCAL_UNSIGNED_V0` refers to `platform::PPEP_LOCAL_UNSIGNED_V0`, which construction has admitted | The reference finds that artifact |
| **Refused, absent** | A reference to `platform::PPEP_LOCAL_UNSIGNED_V1`, when only `V0` exists | Construction refuses it. It never falls back to `V0` |
| **Refused, case** | A reference to `platform::ppep_local_unsigned_V0` | Construction refuses it. It never adjusts case |
| **Mutation** | We change lookup to ignore case and take the nearest version | Construction now admits both refused cases. This shows the invariant does the refusing |
| **Attribution** | Each refused case's refusal record | It names `platform::PPIV_RESOLUTION_EXACT_V0`, and no other invariant |
| **Structural** | Construction's resolution code | It has no way to list folders or compare similar names. It can only look an identity up in the index |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_RESOLUTION_EXACT_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_IDENTITY_V0
  requirement: [ID-14, ID-10, ID-13]
  form: refusal
  checked: construction.resolution
  refuses_when: reference_has_no_exact_match_in_index
  discharge:
    observational:
      admitted: exact_reference_to_admitted_identity
      refused:
        - absent_version_no_fallback
        - case_differs_no_normalization
      mutation: ignore_case_and_take_nearest_version
      attribution: refusal_record_names_this_invariant
    structural:
      absent: path_from_resolution_to_folder_listing_or_name_matching
```

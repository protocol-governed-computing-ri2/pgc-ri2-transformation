# PPIV_CANDIDATES_DECLARED_V0 — Construction considers only what the proposal lists

identity: `platform::PPIV_CANDIDATES_DECLARED_V0`

**Construction reads only the candidates the proposal lists, and checks each one against the
proposal. It refuses a candidate whose file is missing, whose bytes differ from the listed digest,
or whose block declares another identity.** Construction never lists a folder and never follows a
name to find more. A file whose block declares a different identity from the one the proposal
expects is refused, never accepted under either name.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_CONSTRUCTION_V0` |
| **Requirement** | GC-4, AI-12, ID-11 |
| **Form** | Refusal |
| **Proven by** | Observation and structure |
| **Checked** | At construction, when it admits the candidates |
| **Accepted by** | The platform architect |

## Why

Somebody chose each candidate in the proposal. Nobody chose a file that construction found by
scanning a folder. The digest ties each candidate to exact bytes, so the proposal's own digest names
exactly what construction judged.

## How it refuses

Construction refuses the candidate and names it, with what the proposal lists and what it found. A
file the proposal leaves out stays outside construction. A reference to it finds nothing, and
`platform::PPIV_RESOLUTION_EXACT_V0` refuses that reference.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Admitted** | A proposal that lists `platform::PPAD_V0` with the digest of its bytes | Construction admits it |
| **Refused, bytes changed** | The same proposal after someone edits `PPAD_V0.md` | Construction refuses it. The record shows both digests |
| **Refused, other identity** | A proposal entry whose identity differs from the one the block declares | Construction refuses it. The record shows both identities |
| **Refused, file missing** | A proposal entry whose file does not exist | Construction refuses it |
| **Mutation** | We change construction to skip the digest check | Construction now admits the changed bytes. This shows the invariant does the refusing |
| **Attribution** | Each refused case's refusal record | It names `platform::PPIV_CANDIDATES_DECLARED_V0`, and no other invariant |
| **Structural** | Construction's code | No path leads from a folder listing to the set of candidates |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_CANDIDATES_DECLARED_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_CONSTRUCTION_V0
  requirement: [GC-4, AI-12, ID-11]
  form: refusal
  checked: construction.admission
  refuses_when: candidate_differs_from_proposal
  discharge:
    observational:
      admitted: listed_candidate_with_matching_digest
      refused:
        - bytes_changed_after_proposal
        - identity_differs_from_proposal
        - listed_file_missing
      mutation: skip_digest_check
      attribution: refusal_record_names_this_invariant
    structural:
      absent: path_from_folder_listing_to_candidate_set
```

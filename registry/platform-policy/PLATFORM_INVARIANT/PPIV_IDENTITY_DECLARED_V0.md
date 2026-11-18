# PPIV_IDENTITY_DECLARED_V0 — Each artifact declares its own identity

identity: `platform::PPIV_IDENTITY_DECLARED_V0`

**Each artifact writes its identity in the envelope of its machine block. Construction reads the
identity from there and nowhere else.** File names, folders, list positions, naming patterns and
search paths play no part. A file that construction happens to find gains no identity by being
found.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_IDENTITY_V0` |
| **Requirement** | ID-1, ID-2 |
| **Form** | Refusal |
| **Proven by** | Observation and comparison |
| **Checked** | At construction, when it admits an artifact |
| **Accepted by** | The platform architect |

## Why

Moving a thing does not change what it is. If construction read identity from a path, renaming a
folder would change every artifact in it, and every rule and record that named them would point at
nothing. Because construction reads only the written identity, people can move, copy and reorganize
files freely.

## How it refuses

Construction refuses an artifact that declares no identity. It never borrows the file name instead.
The refusal record names this invariant and the artifact.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Admitted** | An artifact that declares `platform::PBPL_LOCAL_UNSIGNED_V0`, in any folder, under any file name | Construction admits it with that identity. Moving the file keeps the same identity |
| **Refused** | An artifact with no `identity` in its envelope, saved as `PBPL_LOCAL_UNSIGNED_V0.md` | Construction refuses it, even though the file name looks like an identity |
| **Mutation** | We change construction to use the file name when the identity is missing | Construction now admits the refused case. This shows the invariant does the refusing |
| **Attribution** | The refused case's refusal record | It names `platform::PPIV_IDENTITY_DECLARED_V0`, and no other invariant |
| **Comparative** | The same artifact under another file name, in another folder | Construction gives it the same identity, and the snapshot the same digest |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_IDENTITY_DECLARED_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_IDENTITY_V0
  requirement: [ID-1, ID-2]
  form: refusal
  checked: construction.admission
  refuses_when: candidate_declares_no_identity
  discharge:
    observational:
      admitted: declared_identity_in_any_location
      refused:
        - no_declared_identity_with_identity_like_filename
      mutation: fall_back_to_filename
      attribution: refusal_record_names_this_invariant
    comparative:
      vary: file_name_and_folder
      unchanged: identity_and_snapshot_digest
```

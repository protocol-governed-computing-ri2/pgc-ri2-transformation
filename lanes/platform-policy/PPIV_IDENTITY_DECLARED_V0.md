# PPIV_IDENTITY_DECLARED_V0 — Every identity is declared

identity: `platform::PPIV_IDENTITY_DECLARED_V0`

**Every artifact construction admits declares its identity in the envelope of its machine block. Construction takes
the identity from that declaration and from nothing else.** A filename, a folder, a position in a
list, a naming convention or the way the artifact was found never supplies or changes an identity.

| | |
|---|---|
| **Kind** | `PPIV`, invariant |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_IDENTITY_V0` |
| **Requirement** | ID-1 |
| **Obligation class** | Logical: a check on each candidate |
| **Checked** | At construction, when a candidate is admitted |
| **Accepted by** | The platform architect |

## Why

A thing does not become a different thing by being moved. If construction read identity from a
path, renaming a folder would change what every artifact in it is, and every rule and record that
named them would silently point at nothing. Taking identity only from the declaration means moving,
copying or reorganizing files changes nothing the platform determines.

## How it refuses

Construction refuses a candidate that declares no identity. It never fills the gap from the
filename. The refusal record names this invariant and the candidate.

## Evidence that it can refuse

| Case | Input | Expected |
|---|---|---|
| **Admitted** | An artifact declaring `platform::PBPL_LOCAL_UNSIGNED_V0`, stored in any folder under any filename | Admitted with that identity. Moving the file to another folder gives the same identity |
| **Refused** | An artifact whose envelope has no `identity` field, stored as `PBPL_LOCAL_UNSIGNED_V0.md` | Refused, although its filename looks like an identity |
| **Mutation** | Construction changed to fall back to the filename | The refused case is admitted. So this invariant is what refuses it |
| **Attribution** | The refused case's refusal record | Names `platform::PPIV_IDENTITY_DECLARED_V0`, not another invariant |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_IDENTITY_DECLARED_V0
  version: 0
  kind: PPIV
  governance:
    authority: platform_authority
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_IDENTITY_V0
  requirement: ID-1
  obligation_class: logical
  checked: construction.admission
  refuses_when: candidate_declares_no_identity
  evidence:
    admitted: declared_identity_in_any_location
    refused: no_declared_identity_with_identity_like_filename
    mutation: fall_back_to_filename
    attribution: refusal_record_names_this_invariant
```

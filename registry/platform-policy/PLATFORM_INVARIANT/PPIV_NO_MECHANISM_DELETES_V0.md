# PPIV_NO_MECHANISM_DELETES_V0 — Only a recorded human decision deletes

identity: `platform::PPIV_NO_MECHANISM_DELETES_V0`

**No mechanism deletes a superseded artifact. A person may decide to delete one only when no
retention condition holds, and the deletion is a governed transformation.** Its record names the
deleted identity, the person who decided, and the finding that no retention condition held.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_SUPERSESSION_V0` |
| **Requirement** | SU-8, SU-12 |
| **Form** | Property |
| **Proven by** | Observation and structure |
| **Checked** | At every transformation that deletes |
| **Accepted by** | The platform architect |

## Why

If supersession deleted, every retirement would also be a destruction, and no retirement could be
undone. The deletion record lets a later reader learn that the artifact existed and that someone
removed it on purpose.

## How construction keeps it

Construction, sealing, execution and inspection hold no delete path. Only a transformation that a
person proposes can delete.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Structural** | The platform's code | No delete path exists outside a transformation a person proposes |
| **Observation** | A deletion of a superseded artifact with no retention condition | Its record names the identity, the deciding person and the finding |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_NO_MECHANISM_DELETES_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_SUPERSESSION_V0
  requirement: [SU-8, SU-12]
  form: property
  checked: transformation
  discharge:
    observational:
      shows: deletion_record_names_identity_person_and_finding
    structural:
      absent: delete_path_outside_a_human_proposed_transformation
```

# PPIV_KIND_DECLARED_V0 — The kind is declared and registered

identity: `platform::PPIV_KIND_DECLARED_V0`

**Every machine block states exactly one kind, in its envelope, and that kind is registered in the
kind vocabulary `platform::PPKV_V0`.** Construction never works out a kind from the identity's
prefix, the filename, the folder, or the shape of the declaration. An unregistered kind is refused.

| | |
|---|---|
| **Kind** | `PPIV`, invariant |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_MACHINE_BLOCK_V0` |
| **Requirement** | MB-8, MB-9 |
| **Obligation class** | Structural: each block checked against the kind vocabulary |
| **Checked** | At construction, after the envelope is read and before the declaration is checked |
| **Accepted by** | The platform architect |

## Why

The kind decides everything else: which fields the declaration may hold, which rules apply, and how
the artifact is projected. A kind guessed from a name could be wrong without anyone noticing, and
every later check would then apply the wrong rules. A kind that is not registered has no contract,
so nothing defines what its fields mean.

## How it refuses

Construction refuses a candidate whose envelope states no kind, or a kind the vocabulary does not
register. The refusal record names the kind as written.

## Evidence that it can refuse

| Case | Input | Expected |
|---|---|---|
| **Admitted** | A block declaring `kind: PPEP` with identity `platform::PPEP_LOCAL_UNSIGNED_V0` | Admitted as `PPEP` |
| **Refused, unregistered** | A block declaring `kind: PPZZ` | Refused. `PPZZ` is not in the vocabulary |
| **Refused, no kind** | A block with no `kind`, with identity `platform::PPEP_LOCAL_UNSIGNED_V0` | Refused. The `PPEP` prefix in the identity does not supply the kind |
| **Mutation** | Construction changed to take the kind from the identity's first four letters | The no-kind case is admitted. So this invariant is what refuses it |
| **Attribution** | Each refused case's refusal record | Names `platform::PPIV_KIND_DECLARED_V0`, not another invariant |

The no-kind case is also refused by `platform::PPIV_ENVELOPE_CLOSED_V0`, because `kind` is a
required envelope field. This invariant still has to refuse it. A kind that is declared but blank
passes the envelope check, and only this invariant catches it.

## Machine block

```yaml
envelope:
  identity: platform::PPIV_KIND_DECLARED_V0
  version: 0
  kind: PPIV
  governance:
    authority: platform_authority
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_MACHINE_BLOCK_V0
  requirement: [MB-8, MB-9]
  obligation_class: structural
  checked: construction.classification
  kind_registry: platform::PPKV_V0
  refuses_when: kind_absent_or_unregistered
  evidence:
    admitted: registered_kind_declared
    refused:
      - unregistered_kind
      - kind_absent_identity_prefix_present
    mutation: take_kind_from_identity_prefix
    attribution: refusal_record_names_this_invariant
```

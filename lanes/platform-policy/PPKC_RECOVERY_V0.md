# PPKC_RECOVERY_V0 — Kind contract: recovery

identity: `platform::PPKC_RECOVERY_V0`

This contract sets the full rules for every `recovery` artifact: whether the platform records each
execution as a durable attempt, and what it does with an open attempt when it restarts. Construction
checks every such artifact against this contract, and refuses anything the contract does not allow.

| | |
|---|---|
| **Kind** | `kind_contract`, code `PPKC` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Contract for** | `recovery`, code `PBRC` |
| **Restates** | Semantic Model §7, partial application (SM-7a) |

## Identity

**Each artifact's identity takes the form `platform::PBRC_<NAME>_V<version>`.** `<NAME>` names the
platform it serves, such as `LOCAL_UNSIGNED`. The number after `_V` equals the `version` in the
envelope.

## Governance

**Each artifact always names what governs it:** the platform profile and the environment profile
that judge it. It may never write `governed_by: genesis`, even at genesis.

## The declaration

The declaration holds exactly these fields. Construction refuses any other field. The checklist item
that answers each field is in brackets.

| Field | Required | What it holds |
|---|---|---|
| `attempts` | Yes | `not_recorded`, or the durable attempts with what the platform does with an open one on restart (C4-1, C4-2) |
| `provenance` | Yes | The seed and checklist items it came from. A trace field |

## Rules within the declaration

**A restart rule exists only where attempts are recorded.** `attempts` is either `not_recorded`, or
a
mapping that holds `on_restart`. The field definition keeps the two answers together, so a platform
cannot declare a restart rule for attempts it never records.

## References

**The declaration has no reference fields.** The envelope's `governed_by` carries the profiles that
judge it. `provenance` is a trace field. Construction records it without resolving it.

## Versions

**A change to any declaration field makes a new version.** Rewording the prose keeps the same
version.

## Projection

This kind has no projection of its own. Each artifact appears in the snapshot's kind index and
identity index.

## Machine block

```yaml
envelope:
  identity: platform::PPKC_RECOVERY_V0
  version: 0
  kind: kind_contract
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  contract_for: recovery
  identity_rules:
    namespace: platform
    pattern: PBRC_<NAME>_V<version>
    name_characters: capitals_digits_underscores
    version_suffix_matches_envelope: true
  governance_assertion: required
  after_genesis_governed_by: platform_profile_and_environment_profile
  fields:
    attempts:
      required: true
      holds: either
      options:
        - {holds: fixed, value: not_recorded}
        - holds: mapping
          fields:
            on_restart: {required: true, holds: one_of, values: [resume, discard]}
    provenance:
      required: true
      holds: mapping
      fields:
        seed: {required: true, holds: identity}
        items: {required: true, holds: list, min_items: 1, of: word}
  closed: true
  trace_fields: [provenance]
  versions:
    new_version_when: [any_declaration_field]
    same_version_when: [prose]
  projection: none
```

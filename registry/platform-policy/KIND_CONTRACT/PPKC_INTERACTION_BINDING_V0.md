# PPKC_INTERACTION_BINDING_V0 — Kind contract: interaction binding

identity: `platform::PPKC_INTERACTION_BINDING_V0`

This contract sets the full rules for every `interaction_binding` artifact: which external
protocols connect to the platform's interaction boundary, how the platform establishes who an actor
is, and who can reach the boundary. Construction checks every such artifact against this contract,
and refuses anything the contract does not allow.

| | |
|---|---|
| **Kind** | `kind_contract`, code `PPKC` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Contract for** | `interaction_binding`, code `PBBD` |
| **Restates** | Governed Interaction Boundary §10 |

## Identity

**Each artifact's identity takes the form `platform::PBBD_<NAME>_V<version>`.** `<NAME>` names the
platform it serves, such as `LOCAL_UNSIGNED`. The number after `_V` equals the `version` in the
envelope.

## Governance

**Each artifact always names what governs it:** the platform profile that judges it. It may never
write `governed_by: genesis`, even at genesis.

## The declaration

The declaration holds exactly these fields. Construction refuses any other field. The checklist item
that answers each field is in brackets.

| Field | Required | What it holds |
|---|---|---|
| `protocols` | Yes | The external protocols that connect to the boundary: one or more of `http`, `cli` and `mcp` (C7-1) |
| `actor_identity` | Yes | How the platform establishes who an actor is: `declared_by_caller` or `verified_credential_at_adapter` (C7-2) |
| `reach` | Yes | Who can reach the boundary: `this_host_only`, `local_network` or `anyone` (C7-3) |
| `provenance` | Yes | The seed and checklist items it came from. A trace field |

## Rules within the declaration

**A binding names protocol mechanics only.** It carries no governed or domain meaning. Each
protocol's adapter translates between the protocol and the canonical interaction form, and decides
nothing about what a request means (`5a` §10).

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
  identity: platform::PPKC_INTERACTION_BINDING_V0
  version: 0
  kind: kind_contract
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  contract_for: interaction_binding
  identity_rules:
    namespace: platform
    pattern: PBBD_<NAME>_V<version>
    name_characters: capitals_digits_underscores
    version_suffix_matches_envelope: true
  governance_assertion: required
  after_genesis_governed_by: platform_profile
  fields:
    protocols:
      required: true
      holds: list
      min_items: 1
      of: one_of
      values: [http, cli, mcp]
    actor_identity:
      required: true
      holds: one_of
      values: [declared_by_caller, verified_credential_at_adapter]
    reach:
      required: true
      holds: one_of
      values: [this_host_only, local_network, anyone]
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

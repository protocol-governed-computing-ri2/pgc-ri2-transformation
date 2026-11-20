# PPKC_RUNTIME_BINDING_V0 — Kind contract: runtime binding

identity: `platform::PPKC_RUNTIME_BINDING_V0`

This contract sets the full rules for every `runtime_binding` artifact: which code realizes a capability, and where it runs or keeps its state. It names a location, never an authority. The machine
generates each one from a domain's ledger, and nobody edits it. Construction checks every such
artifact against this contract, and refuses anything the contract does not allow.

| | |
|---|---|
| **Kind** | `kind_contract`, code `PPKC` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Contract for** | `runtime_binding`, code `DBRB`, lane domain behavior |
| **Restates** | Capability Standard (`3d`) |

## Identity

**Each artifact's identity takes the form `<domain>::DBRB_<NAME>_V<version>`.** `<domain>` is
the domain's own namespace, such as `collatz_conjecture`. `<NAME>` comes from the ledger, in capitals.
The number after `_V` equals the `version` in the envelope.

## Governance

**Each artifact names what governs it:** the domain profile that judges it. It may never write `governed_by: genesis`.

## The declaration

The declaration holds exactly these fields. Construction refuses any other field. The ledger
question that answers each field is in brackets.

| Field | Required | What it holds |
|---|---|---|
| `capability` | Yes | The transform or side effect it binds (C-2, C-3) |
| `component` | Yes | The digest of the WebAssembly component that passed conformance |
| `place` | Yes | Where it runs or keeps its state (M-1) |
| `provenance` | Yes | The ledger and the confirmed answers it came from, each by question and digest. A trace field |

## References

**`provenance` is a trace field.** Construction records it without resolving it. Every other reference resolves to an admitted artifact of the kind its field names.

## Versions

**A change to any declaration field makes a new version.** Rewording the prose keeps the same
version.

## Projection

This kind has no projection of its own. Each artifact appears in the snapshot's kind index and
identity index.

## Machine block

```yaml
envelope:
  identity: platform::PPKC_RUNTIME_BINDING_V0
  version: 0
  kind: kind_contract
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  contract_for: runtime_binding
  identity_rules:
    namespace: domain
    pattern: DBRB_<NAME>_V<version>
    name_characters: capitals_digits_underscores
    version_suffix_matches_envelope: true
  governance_assertion: required
  after_genesis_governed_by: domain_profile
  fields:
    capability: {required: true, holds: reference, to_kind: [domain_capability_transform, domain_capability_side_effect]}
    component:
      required: true
      holds: mapping
      fields:
        digest: {required: true, holds: digest}
    place: {required: true, holds: text}
    provenance:
      required: true
      holds: mapping
      fields:
        ledger: {required: true, holds: identity}
        answers:
          required: true
          holds: list
          min_items: 1
          of: mapping
          fields:
            question: {required: true, holds: word}
            digest: {required: true, holds: digest}
  closed: true
  trace_fields: [provenance]
  versions:
    new_version_when: [any_declaration_field]
    same_version_when: [prose]
  projection: none
```

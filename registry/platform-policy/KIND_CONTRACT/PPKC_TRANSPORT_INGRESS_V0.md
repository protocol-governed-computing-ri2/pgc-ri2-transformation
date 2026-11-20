# PPKC_TRANSPORT_INGRESS_V0 — Kind contract: transport ingress

identity: `platform::PPKC_TRANSPORT_INGRESS_V0`

This contract sets the full rules for every `transport_ingress` artifact: how a request enters the domain through the interaction boundary: the operation identity, who it admits, and how it normalizes what the caller sent. The machine
generates each one from a domain's ledger, and nobody edits it. Construction checks every such
artifact against this contract, and refuses anything the contract does not allow.

| | |
|---|---|
| **Kind** | `kind_contract`, code `PPKC` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Contract for** | `transport_ingress`, code `DBTI`, lane domain behavior |
| **Restates** | Governed Interaction Boundary (`5a`) §6 and §8 |

## Identity

**Each artifact's identity takes the form `<domain>::DBTI_<NAME>_V<version>`.** `<domain>` is
the domain's own namespace, such as `collatz_conjecture`. `<NAME>` comes from the ledger, in capitals.
The number after `_V` equals the `version` in the envelope.

## Governance

**Each artifact names what governs it:** the domain profile that judges it. It may never write `governed_by: genesis`.

## The declaration

The declaration holds exactly these fields. Construction refuses any other field. The ledger
question that answers each field is in brackets.

| Field | Required | What it holds |
|---|---|---|
| `operation_identity` | Yes | The public name the boundary resolves (B-6) |
| `intent` | Yes | The intent it admits a request into (O-1) |
| `actors` | Yes | The actors it admits (B-4, B-5) |
| `authorization` | Yes | The CEL condition over the actor and the request, the refusal note, and when it is checked (B-5) |
| `normalization` | Yes | How each entry the caller sent becomes an input of the intent (P-3, O-1) |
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
  identity: platform::PPKC_TRANSPORT_INGRESS_V0
  version: 0
  kind: kind_contract
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  contract_for: transport_ingress
  identity_rules:
    namespace: domain
    pattern: DBTI_<NAME>_V<version>
    name_characters: capitals_digits_underscores
    version_suffix_matches_envelope: true
  governance_assertion: required
  after_genesis_governed_by: domain_profile
  fields:
    operation_identity: {required: true, holds: word}
    intent: {required: true, holds: reference, to_kind: intent}
    actors: {required: true, holds: list, min_items: 1, of: reference, to_kind: actor}
    authorization:
      required: true
      holds: mapping
      fields:
        when: {required: true, holds: text}
        refuses_with: {required: true, holds: text}
        checked: {required: true, holds: fixed, value: before_the_entries}
    normalization:
      required: true
      holds: list
      min_items: 1
      of: mapping
      fields:
        input: {required: true, holds: word}
        from: {required: true, holds: text}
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

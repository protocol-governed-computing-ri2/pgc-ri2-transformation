# PPKC_DOMAIN_AUTHORITY_V0 — Kind contract: domain authority

identity: `platform::PPKC_DOMAIN_AUTHORITY_V0`

This contract sets the full rules for every `domain_authority` artifact: a domain's own authority, for a domain that claims one and passes the authority test (DP-3). The machine
generates each one from a domain's ledger, and nobody edits it. Construction checks every such
artifact against this contract, and refuses anything the contract does not allow.

| | |
|---|---|
| **Kind** | `kind_contract`, code `PPKC` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Contract for** | `domain_authority`, code `DPAU`, lane domain policy |
| **Restates** | Domain Profiles (`6c`) §4 and Governance Closure and Authority (`2e`) |

## Identity

**Each artifact's identity takes the form `<domain>::DPAU_<NAME>_V<version>`.** `<domain>` is
the domain's own namespace, such as `collatz_conjecture`. `<NAME>` comes from the ledger, in capitals.
The number after `_V` equals the `version` in the envelope.

## Governance

**Each artifact names what governs it:** the authority that constituted it. It may never write `governed_by: genesis`.

## The declaration

The declaration holds exactly these fields. Construction refuses any other field. The ledger
question that answers each field is in brackets.

| Field | Required | What it holds |
|---|---|---|
| `who` | Yes | Who holds the authority |
| `constituted_by` | Yes | The authority that constituted it |
| `jurisdiction` | Yes | The subjects and decisions it holds |

## References

**Every reference resolves to an admitted artifact of the kind its field names.**

## Versions

**A change to any declaration field makes a new version.** Rewording the prose keeps the same
version.

## Projection

This kind has no projection of its own. Each artifact appears in the snapshot's kind index and
identity index.

## Machine block

```yaml
envelope:
  identity: platform::PPKC_DOMAIN_AUTHORITY_V0
  version: 0
  kind: kind_contract
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  contract_for: domain_authority
  identity_rules:
    namespace: domain
    pattern: DPAU_<NAME>_V<version>
    name_characters: capitals_digits_underscores
    version_suffix_matches_envelope: true
  governance_assertion: required
  after_genesis_governed_by: constituted_by
  fields:
    who: {required: true, holds: word}
    constituted_by: {required: true, holds: reference, to_kind: authority}
    jurisdiction:
      required: true
      holds: mapping
      fields:
        subjects: {required: true, holds: list, min_items: 1, of: kind}
        decisions: {required: true, holds: list, min_items: 1, of: word}
  closed: true
  trace_fields: []
  versions:
    new_version_when: [any_declaration_field]
    same_version_when: [prose]
  projection: none
```

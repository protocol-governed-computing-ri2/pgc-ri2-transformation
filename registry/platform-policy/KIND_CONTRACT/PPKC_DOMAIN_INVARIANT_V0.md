# PPKC_DOMAIN_INVARIANT_V0 — Kind contract: domain invariant

identity: `platform::PPKC_DOMAIN_INVARIANT_V0`

This contract sets the full rules for every `domain_invariant` artifact: one generated invariant per row of a domain constitution. The machine
generates each one from a domain's ledger, and nobody edits it. Construction checks every such
artifact against this contract, and refuses anything the contract does not allow.

| | |
|---|---|
| **Kind** | `kind_contract`, code `PPKC` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Contract for** | `domain_invariant`, code `DPIV`, lane domain policy |
| **Restates** | Enforcement and Refusal (`2f`) §2 |

## Identity

**Each artifact's identity takes the form `<domain>::DPIV_<NAME>_V<version>`.** `<domain>` is
the domain's own namespace, such as `collatz_conjecture`. `<NAME>` comes from the ledger, in capitals.
The number after `_V` equals the `version` in the envelope.

## Governance

**Each artifact names what governs it:** the domain constitution it derives from. It may never write `governed_by: genesis`.

## The declaration

The declaration holds exactly these fields. Construction refuses any other field. The ledger
question that answers each field is in brackets.

| Field | Required | What it holds |
|---|---|---|
| `constitution` | Yes | The domain constitution it derives from |
| `requirement` | Yes | The rule it asserts |
| `checked` | Yes | Where the rule runs |
| `refuses_when` | No | The condition that refuses a violation |
| `title` | No | A few plain words |
| `gap` | No | `pending` or `by_construction` |

## Rules within the declaration

**Every domain invariant is generated.** Nobody edits one.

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
  identity: platform::PPKC_DOMAIN_INVARIANT_V0
  version: 0
  kind: kind_contract
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  contract_for: domain_invariant
  identity_rules:
    namespace: domain
    pattern: DPIV_<NAME>_V<version>
    name_characters: capitals_digits_underscores
    version_suffix_matches_envelope: true
  governance_assertion: required
  after_genesis_governed_by: constitution
  fields:
    constitution: {required: true, holds: reference, to_kind: domain_constitution}
    requirement: {required: true, holds: list, min_items: 1, of: standard_requirement_id}
    checked: {required: true, holds: word}
    refuses_when: {required: false, holds: word}
    title: {required: false, holds: text}
    gap: {required: false, holds: one_of, values: [pending, by_construction]}
  closed: true
  trace_fields: []
  versions:
    new_version_when: [any_declaration_field]
    same_version_when: [prose]
  projection: none
```

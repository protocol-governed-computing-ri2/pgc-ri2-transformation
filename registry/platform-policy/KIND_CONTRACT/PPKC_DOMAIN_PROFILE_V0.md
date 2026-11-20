# PPKC_DOMAIN_PROFILE_V0 — Kind contract: domain profile

identity: `platform::PPKC_DOMAIN_PROFILE_V0`

This contract sets the full rules for every `domain_profile` artifact: what the domain is, what it owns, whether it claims authority, and what it depends on. The machine
generates each one from a domain's ledger, and nobody edits it. Construction checks every such
artifact against this contract, and refuses anything the contract does not allow.

| | |
|---|---|
| **Kind** | `kind_contract`, code `PPKC` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Contract for** | `domain_profile`, code `DPNP`, lane domain policy |
| **Restates** | Domain Profiles (`6c`) §5 |

## Identity

**Each artifact's identity takes the form `<domain>::DPNP_<NAME>_V<version>`.** `<domain>` is
the domain's own namespace, such as `collatz_conjecture`. `<NAME>` comes from the ledger, in capitals.
The number after `_V` equals the `version` in the envelope.

## Governance

**Each artifact names what governs it:** the platform profile that judges it. It may never write `governed_by: genesis`.

## The declaration

The declaration holds exactly these fields. Construction refuses any other field. The ledger
question that answers each field is in brackets.

| Field | Required | What it holds |
|---|---|---|
| `domain` | Yes | The domain's name (P-1) |
| `change` | Yes | `new`, or `existing` (P-1) |
| `subjects` | Yes | The functional problem it owns (P-2) |
| `authority_claim` | Yes | An authority with its basis, or a concern of a named authority (B-2) |
| `depends_on` | Yes | The domains it reads, each through a declared surface. May be empty (B-3) |
| `kinds_proposed` | Yes | Domain kinds it proposes for the vocabulary. May be empty |
| `provenance` | Yes | The ledger and the confirmed answers it came from, each by question and digest. A trace field |

## Rules within the declaration

**Every domain profile states whether the domain is an authority or a concern** (DP-4).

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
  identity: platform::PPKC_DOMAIN_PROFILE_V0
  version: 0
  kind: kind_contract
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  contract_for: domain_profile
  identity_rules:
    namespace: domain
    pattern: DPNP_<NAME>_V<version>
    name_characters: capitals_digits_underscores
    version_suffix_matches_envelope: true
  governance_assertion: required
  after_genesis_governed_by: platform_profile
  fields:
    domain: {required: true, holds: word}
    change: {required: true, holds: one_of, values: [new, existing]}
    subjects: {required: true, holds: text}
    authority_claim:
      required: true
      holds: either
      options:
        - holds: mapping
          fields:
            authority: {required: true, holds: fixed, value: claimed}
            basis: {required: true, holds: text}
        - holds: mapping
          fields:
            concern_of: {required: true, holds: reference, to_kind: authority}
    depends_on:
      required: true
      holds: list
      of: mapping
      fields:
        domain: {required: true, holds: word}
        surface: {required: true, holds: identity}
    kinds_proposed: {required: true, holds: list, of: word}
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

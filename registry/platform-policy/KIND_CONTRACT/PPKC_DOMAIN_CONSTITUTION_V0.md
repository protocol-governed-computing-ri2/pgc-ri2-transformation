# PPKC_DOMAIN_CONSTITUTION_V0 — Kind contract: domain constitution

identity: `platform::PPKC_DOMAIN_CONSTITUTION_V0`

This contract sets the full rules for every `domain_constitution` artifact: the domain's rules: one row per rule of its ledger, each with the condition that refuses a violation. The machine
generates each one from a domain's ledger, and nobody edits it. Construction checks every such
artifact against this contract, and refuses anything the contract does not allow.

| | |
|---|---|
| **Kind** | `kind_contract`, code `PPKC` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Contract for** | `domain_constitution`, code `DPCN`, lane domain policy |
| **Restates** | Domain Profiles (`6c`) §5, its governance |

## Identity

**Each artifact's identity takes the form `<domain>::DPCN_<NAME>_V<version>`.** `<domain>` is
the domain's own namespace, such as `collatz_conjecture`. `<NAME>` comes from the ledger, in capitals.
The number after `_V` equals the `version` in the envelope.

## Governance

**Each artifact names what governs it:** the domain profile that judges it. It may never write `governed_by: genesis`.

## The declaration

The declaration holds exactly these fields. Construction refuses any other field. The ledger
question that answers each field is in brackets.

| Field | Required | What it holds |
|---|---|---|
| `restates` | Yes | The ledger it restates, by identity and digest (O-2) |
| `applies_to` | Yes | `domain_policy` and `domain_behavior` |
| `enforcement` | Yes | One row per rule, as in a platform constitution (O-2) |
| `conditions` | No | Its rules in the condition language (O-2) |

## Rules within the declaration

**The machine generates the whole constitution from the ledger.** Nobody writes one by hand.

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
  identity: platform::PPKC_DOMAIN_CONSTITUTION_V0
  version: 0
  kind: kind_contract
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  contract_for: domain_constitution
  identity_rules:
    namespace: domain
    pattern: DPCN_<NAME>_V<version>
    name_characters: capitals_digits_underscores
    version_suffix_matches_envelope: true
  governance_assertion: required
  after_genesis_governed_by: domain_profile
  fields:
    restates:
      required: true
      holds: mapping
      fields:
        ledger: {required: true, holds: identity}
        digest: {required: true, holds: digest}
    applies_to: {required: true, holds: list, min_items: 1, of: one_of, values: [domain_policy, domain_behavior]}
    enforcement:
      required: true
      holds: list
      min_items: 1
      of: mapping
      fields:
        requirement: {required: true, holds: standard_requirement_id}
        checked:
          required: true
          holds: one_of
          values:
            - construction.reading
            - construction.admission
            - construction.classification
            - construction.declaration
            - construction.normalization
            - construction.resolution
            - construction.composition
            - construction.determination
            - construction.structure
            - construction.projection
            - construction.materialization
            - construction.verification
            - construction.attestation
            - construction.throughout
            - sealing
            - acceptance
            - execution
            - transformation
            - inspection
        refuses_when: {required: false, holds: word}
        evidence: {required: true, holds: one_of, values: [observational, structural, comparative, derivational]}
        gap: {required: false, holds: one_of, values: [pending, by_construction]}
        title: {required: false, holds: text}
        reason: {required: false, holds: text}
    conditions:
      required: false
      holds: list
      min_items: 1
      of: mapping
      fields:
        condition: {required: true, holds: word}
        over: {required: true, holds: one_of, values: [request]}
        operation: {required: true, holds: word}
        check: {required: true, holds: text}
        says: {required: true, holds: text}
  closed: true
  trace_fields: []
  versions:
    new_version_when: [any_declaration_field]
    same_version_when: [prose]
  projection: none
```

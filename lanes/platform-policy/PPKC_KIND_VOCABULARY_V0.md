# PPKC_KIND_VOCABULARY_V0 — Kind contract: kind vocabulary

identity: `platform::PPKC_KIND_VOCABULARY_V0`

This contract sets the full rules for a `kind_vocabulary` artifact: the list of kinds a platform
admits, and the contract for each. Construction checks the vocabulary against this contract, and
refuses anything the contract does not allow.

| | |
|---|---|
| **Kind** | `kind_contract`, code `PPKC` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Contract for** | `kind_vocabulary`, code `PPKV` |
| **Restates** | Kind Vocabulary (`2d`) |

## Identity

**A vocabulary's identity takes the form `platform::PPKV_V<version>`.** The number after `_V`
equals the `version` in the envelope. A platform has one vocabulary, so the name carries no other
part.

## Governance

**At genesis, a vocabulary may write `governed_by: genesis`.** After genesis, a new vocabulary names
the platform profile in `governed_by`.

## The declaration

The declaration holds exactly these fields. Construction refuses any other field.

| Field | Required | What it holds |
|---|---|---|
| `restates` | Yes | The part of the standard it restates: `2d` |
| `aliases` | Yes | Always `none`. Construction accepts no other name for a kind |
| `naming_convention` | Yes | Always `identity_starts_with_code` |
| `vocabulary` | Yes | One entry per kind: its full name, its code, its lane, whether it must name what governs it, its semantic category, and the provenance values it permits |
| `categories` | Yes | The contract of each of the six semantic categories: which categories it may refer to, whether it carries authority, and how it stands toward execution |
| `registry` | Yes | One entry per kind: the kind and its contract, or `pending` |
| `pending_contract_admits` | Yes | Always `nothing` |
| `provenance` | Yes | The seed and checklist items the vocabulary came from. A trace field |

## Rules that span entries

Construction checks four rules the field definitions alone cannot show. The invariant
`platform::PPIV_VOCABULARY_CONSISTENT_V0` refuses a vocabulary that breaks any of them:

1. **Each kind appears once** in `vocabulary` and once in `registry`.
2. **Each code starts with its lane's prefix:** `PP` for platform policy, `PB` for platform
   behavior, `DP` for domain policy, `DB` for domain behavior.
3. **Both ends agree.** Each contract the registry names has `contract_for` set to that kind (GS-2).
4. **No two kinds share a name or a code.**

## References

**`registry` is the only reference field.** Each named contract must resolve exactly, to an admitted
`kind_contract`. `provenance` is a trace field. It points at a seed outside the snapshot, and
construction records it without resolving it.

## Versions

**Adding, removing or changing a kind makes a new version.** A change to `vocabulary` or `registry`
makes a new version. Rewording the prose keeps the same version.

## Projection

The vocabulary projects into the snapshot's kind index.

## Machine block

```yaml
envelope:
  identity: platform::PPKC_KIND_VOCABULARY_V0
  version: 0
  kind: kind_contract
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  contract_for: kind_vocabulary
  identity_rules:
    namespace: platform
    pattern: PPKV_V<version>
    name_characters: capitals_digits_underscores
    version_suffix_matches_envelope: true
  governance_assertion: genesis_may_omit
  after_genesis_governed_by: platform_profile
  fields:
    restates:
      required: true
      holds: fixed
      value: 2d
    aliases:
      required: true
      holds: fixed
      value: none
    naming_convention:
      required: true
      holds: fixed
      value: identity_starts_with_code
    vocabulary:
      required: true
      holds: list
      min_items: 1
      of: mapping
      fields:
        kind: {required: true, holds: word}
        code: {required: true, holds: word}
        lane: {required: true, holds: one_of, values: [platform_policy, platform_behavior, domain_policy, domain_behavior]}
        governance_assertion: {required: true, holds: one_of, values: [genesis_may_omit, required]}
        category: {required: true, holds: one_of, values: [definitional, normative, contractual, operational, participatory, evidential]}
        provenance_values: {required: true, holds: list, min_items: 1, of: one_of, values: [authored, derived, produced]}
    categories:
      required: true
      holds: list
      min_items: 6
      of: mapping
      fields:
        category: {required: true, holds: one_of, values: [definitional, normative, contractual, operational, participatory, evidential]}
        may_reference: {required: true, holds: list, of: one_of, values: [definitional, normative, contractual, operational, participatory, evidential]}
        grants_authority: {required: true, holds: one_of, values: [grants_authority, no_authority]}
        runs: {required: true, holds: one_of, values: [not_executable, not_independently_executable, executable, through_an_operational_element, produced_by_execution]}
    registry:
      required: true
      holds: list
      min_items: 1
      of: mapping
      fields:
        kind: {required: true, holds: kind}
        contract:
          required: true
          holds: either
          options:
            - {holds: reference, to_kind: kind_contract}
            - {holds: fixed, value: pending}
    pending_contract_admits:
      required: true
      holds: fixed
      value: nothing
    provenance:
      required: true
      holds: mapping
      fields:
        seed: {required: true, holds: identity}
        items: {required: true, holds: list, min_items: 1, of: word}
  closed: true
  references: [registry]
  trace_fields: [provenance]
  versions:
    new_version_when: [vocabulary, categories, registry]
    same_version_when: [prose]
  projection: kind_index
```

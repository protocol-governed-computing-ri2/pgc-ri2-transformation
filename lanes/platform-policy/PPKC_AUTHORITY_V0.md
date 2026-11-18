# PPKC_AUTHORITY_V0 — Kind contract: authority

identity: `platform::PPKC_AUTHORITY_V0`

This contract sets the full rules for every `authority` artifact. An authority artifact is the
declared act that brings an authority into being. It answers the five questions of `2e` §3.2 from
its own fields: who the authority is, what act created it, which subjects it governs, what it alone
may decide, and how it relates to the authorities around it. Construction checks every authority
against this contract, and refuses anything the contract does not allow.

| | |
|---|---|
| **Kind** | `kind_contract`, code `PPKC` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Contract for** | `authority`, code `PPAU` |
| **Restates** | Governance Closure & Authority §3 (`2e`) |

## Identity

**Each authority's identity takes the form `platform::PPAU_<NAME>_V<version>`.** `<NAME>` names the
authority, such as `OWNER`. The number after `_V` equals the `version` in the envelope.

## Governance

**At genesis, an authority may write `governed_by: genesis`.** After genesis, a new authority names
the authority that constitutes it in `governed_by`.

## The declaration

The declaration holds exactly these fields. Construction refuses any other field. The question of
`2e` §3.2 that each field answers is in brackets.

| Field | Required | What it holds |
|---|---|---|
| `who` | Yes | The authority's name (question 1) |
| `constituted_by` | Yes | `genesis` for the one root authority, or the authority whose act created this one (question 2) |
| `jurisdiction` | Yes | The kinds of artifact it governs, in `subjects`, and the decisions only it may make, in `decisions` (questions 3 and 4) |
| `relations` | Yes | The authorities above it and beside it. Either list may be empty (question 5) |

**Every artifact names its authority in `governance.authority`.** That authority's `subjects` must
include the artifact's kind.

## Rules that span artifacts

Four invariants of `platform::PPCN_CLOSURE_AUTHORITY_V0` check what the field definitions alone
cannot show:

1. **Exactly one authority is constituted at genesis, and no authority constitutes itself**
   (`platform::PPIV_AUTHORITY_CONSTITUTED_V0`).
2. **No two authorities claim the same decision** (`platform::PPIV_JURISDICTION_EXCLUSIVE_V0`).
3. **An artifact's authority governs its kind** (`platform::PPIV_AUTHORITY_HAS_JURISDICTION_V0`).
4. **The profile's authority governs none of the candidates the profile judges**
   (`platform::PPIV_PROFILE_AUTHORITY_DISTINCT_V0`).

## References

**`constituted_by`, when it names an authority, and both lists in `relations`, are the reference
fields.** Each must resolve exactly, to an admitted `authority`.

## Versions

**A change to any declaration field makes a new version.** Rewording the prose keeps the same
version.

## Projection

An authority has no projection of its own. It appears in the snapshot's kind index and identity
index.

## Machine block

```yaml
envelope:
  identity: platform::PPKC_AUTHORITY_V0
  version: 0
  kind: kind_contract
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  contract_for: authority
  identity_rules:
    namespace: platform
    pattern: PPAU_<NAME>_V<version>
    name_characters: capitals_digits_underscores
    version_suffix_matches_envelope: true
  governance_assertion: genesis_may_omit
  after_genesis_governed_by: constituted_by
  fields:
    who:
      required: true
      holds: word
    constituted_by:
      required: true
      holds: either
      options:
        - {holds: fixed, value: genesis}
        - {holds: reference, to_kind: authority}
    jurisdiction:
      required: true
      holds: mapping
      fields:
        subjects: {required: true, holds: list, min_items: 1, of: kind}
        decisions: {required: true, holds: list, min_items: 1, of: word}
    relations:
      required: true
      holds: mapping
      fields:
        above: {required: true, holds: list, of: reference, to_kind: authority}
        beside: {required: true, holds: list, of: reference, to_kind: authority}
  closed: true
  references: [constituted_by, relations]
  trace_fields: []
  versions:
    new_version_when: [any_declaration_field]
    same_version_when: [prose]
  projection: none
```

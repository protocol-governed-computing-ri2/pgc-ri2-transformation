# PPKC_WORKFLOW_V0 — Kind contract: workflow

identity: `platform::PPKC_WORKFLOW_V0`

This contract sets the full rules for every `workflow` artifact: the order of capability contracts an operation runs, and where each outcome goes. A workflow never loops. The machine
generates each one from a domain's ledger, and nobody edits it. Construction checks every such
artifact against this contract, and refuses anything the contract does not allow.

| | |
|---|---|
| **Kind** | `kind_contract`, code `PPKC` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Contract for** | `workflow`, code `DBWF`, lane domain behavior |
| **Restates** | Execution Model (`3a`) |

## Identity

**Each artifact's identity takes the form `<domain>::DBWF_<NAME>_V<version>`.** `<domain>` is
the domain's own namespace, such as `collatz_conjecture`. `<NAME>` comes from the ledger, in capitals.
The number after `_V` equals the `version` in the envelope.

## Governance

**Each artifact names what governs it:** the domain profile that judges it. It may never write `governed_by: genesis`.

## The declaration

The declaration holds exactly these fields. Construction refuses any other field. The ledger
question that answers each field is in brackets.

| Field | Required | What it holds |
|---|---|---|
| `intent` | Yes | The intent it serves (O-1) |
| `outcomes` | Yes | The workflow's own outcomes (O-1) |
| `steps` | Yes | Each capability contract, and for each of its outcomes, the next contract or the workflow outcome it ends with (O-1) |
| `provenance` | Yes | The ledger and the confirmed answers it came from, each by question and digest. A trace field |

## Rules within the declaration

**A workflow never loops.** Each step's `next` names a later step or ends the workflow, so a checker finds every reachable outcome.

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
  identity: platform::PPKC_WORKFLOW_V0
  version: 0
  kind: kind_contract
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  contract_for: workflow
  identity_rules:
    namespace: domain
    pattern: DBWF_<NAME>_V<version>
    name_characters: capitals_digits_underscores
    version_suffix_matches_envelope: true
  governance_assertion: required
  after_genesis_governed_by: domain_profile
  fields:
    intent: {required: true, holds: reference, to_kind: intent}
    outcomes: {required: true, holds: list, min_items: 1, of: word}
    steps:
      required: true
      holds: list
      min_items: 1
      of: mapping
      fields:
        contract: {required: true, holds: reference, to_kind: capability_contract}
        on:
          required: true
          holds: list
          min_items: 1
          of: mapping
          fields:
            outcome: {required: true, holds: word}
            next:
              required: true
              holds: either
              options:
                - {holds: reference, to_kind: capability_contract}
                - holds: mapping
                  fields:
                    end: {required: true, holds: word}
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

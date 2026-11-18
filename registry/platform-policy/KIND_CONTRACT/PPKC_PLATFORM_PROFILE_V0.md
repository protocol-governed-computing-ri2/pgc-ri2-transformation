# PPKC_PLATFORM_PROFILE_V0 — Kind contract: platform profile

identity: `platform::PPKC_PLATFORM_PROFILE_V0`

This contract sets the full rules for every `platform_profile` artifact: what a profile must decide,
and the answers each decision allows. The allowed answers match the answers in the platform
checklists. Construction checks every profile against this contract, and refuses anything the
contract does not allow.

| | |
|---|---|
| **Kind** | `kind_contract`, code `PPKC` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Contract for** | `platform_profile`, code `PPNP` |
| **Restates** | Normative Platform Profile (`6a`) |

## Identity

**Each profile's identity takes the form `platform::PPNP_<NAME>_V<version>`.** `<NAME>` names the
platform it describes, such as `LOCAL_UNSIGNED`. The number after `_V` equals the `version` in the
envelope.

## Governance

**A profile constitutes the platform, so it may write `governed_by: genesis`.** A later profile
names the profile it derives from.

## The declaration

The declaration holds exactly these fields. Construction refuses any other field. The checklist item
that answers each field is in brackets.

| Field | Required | What it holds |
|---|---|---|
| `derives_from` | Yes | `none`, or the profile this one derives from (A-17) |
| `facilities` | Yes | The facilities the platform uses (A-1) |
| `domains` | Yes | The domains it requires and the domains it rules out (A-18) |
| `outcomes` | Yes | The outcomes a contract may declare (A-3) |
| `result_classes` | Yes | The result classes the interaction boundary returns. May be empty (A-4) |
| `interaction_forms_governed` | Yes | `yes`, `no` or `not_applicable` (A-13) |
| `protocol_bindings_governed` | Yes | `yes`, `no` or `not_applicable` (A-14) |
| `projections` | Yes | The projections a snapshot carries (A-5) |
| `namespaces` | Yes | The form of every name, and whether the profile lists every namespace (A-6) |
| `evidence_retention` | Yes | `indefinite`, or a number of days (A-8) |
| `sufficiency` | Yes | The conditions construction requires before it builds (A-12) |
| `partial_application` | Yes | What the platform does when a change fails partway (A-21) |
| `trust_root` | Yes | What a checker trusts when it verifies the evidence (A-7) |
| `read_surface` | Yes | Who may read, whether reads are recorded, and how a reader reaches the platform (A-9 to A-11) |
| `claims` | Yes | The conformance claims the profile makes (A-16) |
| `genesis_discharge` | Yes | What proves the genesis claim, and what is still pending (A-15) |
| `refers_to` | Yes | The other platform policy artifacts that complete the profile |
| `standard_coverage` | Yes | The standard's revision, and each document of the standard that no constitution restates, with the reason. See below |
| `provenance` | Yes | The seed and checklist items the profile came from. A trace field |

## Standard coverage

**Every requirement of the standard belongs to exactly one place.** Either one constitution restates
its document, or the profile names the document under `standard_coverage.not_restated` with one
reason:

| Reason | Means |
|---|---|
| `specification_subject` | The document's requirements bind the standard's own documents |
| `conformance_subject` | They bind conformance claims and their demonstrations |
| `facility_not_selected` | They govern a facility this profile does not select |
| `domain_side` | They bind domain profiles, which the domain lanes restate |

`tools/census.py` checks the rule against the standard's document map at `revision`. Two
constitutions never share a document, and a document is never both restated and left out. So the
set of constitutions follows from the standard and the profile, and nobody chooses its size.

## Rules that span fields

**A profile without an interaction boundary states how its read surface is reached.** The invariant
`platform::PPIV_READ_SURFACE_REACH_STATED_V0` refuses a profile whose `facilities` leave out
`interaction_boundary` and whose `read_surface.reach` is `not_applicable` (IN-15).

## References

**`derives_from` and `refers_to` are the reference fields.** Each must resolve exactly, to an
admitted artifact of the kind named in the definition. `provenance` is a trace field. Construction
records it without resolving it.

## Versions

**A change to any declaration field makes a new profile version**, and it needs the joint acceptance
of rule 6 of the spine. Rewording the prose keeps the same version.

## Projection

A profile has no projection of its own. It appears in the snapshot's kind index and identity index.

## Machine block

```yaml
envelope:
  identity: platform::PPKC_PLATFORM_PROFILE_V0
  version: 0
  kind: kind_contract
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  contract_for: platform_profile
  identity_rules:
    namespace: platform
    pattern: PPNP_<NAME>_V<version>
    name_characters: capitals_digits_underscores
    version_suffix_matches_envelope: true
  governance_assertion: genesis_may_omit
  after_genesis_governed_by: derives_from
  fields:
    derives_from:
      required: true
      holds: either
      options:
        - {holds: fixed, value: none}
        - {holds: reference, to_kind: platform_profile}
    facilities:
      required: true
      holds: list
      of: one_of
      values: [interaction_boundary, inspection_read_surface, transformation, federation]
    domains:
      required: true
      holds: mapping
      fields:
        required: {required: true, holds: list, of: word}
        excluded: {required: true, holds: list, of: word}
    outcomes:
      required: true
      holds: list
      min_items: 1
      of: one_of
      values: [succeeded, refused, not_applicable, failed]
    result_classes:
      required: true
      holds: list
      of: one_of
      values: [accepted, refused, invalid, unavailable]
    interaction_forms_governed:
      required: true
      holds: one_of
      values: [yes_governed, not_governed, not_applicable]
    protocol_bindings_governed:
      required: true
      holds: one_of
      values: [yes_governed, not_governed, not_applicable]
    projections:
      required: true
      holds: list
      min_items: 1
      of: one_of
      values: [canonical_form, kind_index, identity_index, store_index, execution_plan, boundary_table, read_surface, closure_table]
    namespaces:
      required: true
      holds: mapping
      fields:
        form: {required: true, holds: fixed, value: "<namespace>::<IDENTITY>"}
        closed: {required: true, holds: yes_no}
    evidence_retention:
      required: true
      holds: either
      options:
        - {holds: fixed, value: indefinite}
        - {holds: number}
    sufficiency:
      required: true
      holds: list
      of: one_of
      values: [every_outcome_routed, every_workflow_reaches_a_terminal_state, every_reference_closed, every_side_effect_names_its_state, every_effect_ordering_declared]
    partial_application:
      required: true
      holds: one_of
      values: [never_resumed, resumed_from_declared_state]
    trust_root:
      required: true
      holds: one_of
      values: [none, one_operator_key, separate_builder_and_operator_keys, quorum_of_keys, hardware_backed_key]
    read_surface:
      required: true
      holds: mapping
      fields:
        openness: {required: true, holds: one_of, values: [operator_only, named_caller_classes, all_callers]}
        reads_attributed: {required: true, holds: yes_no}
        reach: {required: true, holds: one_of, values: [not_applicable, declared_local_port, declared_inspection_binding, local_read_tool_on_same_host]}
    claims:
      required: true
      holds: list
      of: one_of
      values: [SNAPSHOT_IMMUTABILITY, DETERMINISTIC_EXECUTION, COMPILED_INVOCATION_RESOLUTION]
    genesis_discharge:
      required: true
      holds: mapping
      fields:
        discharged_by:
          required: true
          holds: list
          of: one_of
          values: [signed_manifest_verified_by_every_node, independent_rebuild_reproduces_identity, checker_rederives_closure, integrity_recomputed_from_constituent_bytes, composition_conformance_rules_pass]
        pending: {required: true, holds: list, of: word}
    refers_to:
      required: true
      holds: mapping
      fields:
        environment_profile: {required: true, holds: reference, to_kind: environment_profile}
        kind_vocabulary: {required: true, holds: reference, to_kind: kind_vocabulary}
        record_field_classification: {required: true, holds: reference, to_kind: record_field_classification}
        admissibility_table: {required: true, holds: reference, to_kind: admissibility_table}
        constitutions: {required: true, holds: fixed, value: derived_from_facilities}
    standard_coverage:
      required: true
      holds: mapping
      fields:
        revision: {required: true, holds: word}
        not_restated:
          required: true
          holds: list
          unique: part
          of: mapping
          fields:
            part: {required: true, holds: word}
            reason: {required: true, holds: one_of, values: [specification_subject, conformance_subject, facility_not_selected, domain_side]}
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

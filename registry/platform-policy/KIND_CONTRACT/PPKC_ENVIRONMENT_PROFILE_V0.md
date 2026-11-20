# PPKC_ENVIRONMENT_PROFILE_V0 — Kind contract: environment profile

identity: `platform::PPKC_ENVIRONMENT_PROFILE_V0`

This contract sets the full rules for every `environment_profile` artifact: what an environment
profile must decide, and the answers each decision allows. The allowed answers match the answers in
the platform checklists. Construction checks every environment profile against this contract, and
refuses anything the contract does not allow.

| | |
|---|---|
| **Kind** | `kind_contract`, code `PPKC` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Contract for** | `environment_profile`, code `PPEP` |
| **Restates** | Execution Environment Profiles (`6b`) |

## Identity

**Each environment profile's identity takes the form `platform::PPEP_<NAME>_V<version>`.** `<NAME>`
names the platform it serves, such as `LOCAL_UNSIGNED`. The number after `_V` equals the `version`
in the envelope.

## Governance

**An environment profile helps constitute the platform, so it may write `governed_by: genesis`.**
After genesis, it names the platform profile it serves.

## The declaration

The declaration holds exactly these fields. Construction refuses any other field. The checklist item
that answers each field is in brackets.

| Field | Required | What it holds |
|---|---|---|
| `serves` | Yes | The platform profile this environment profile serves |
| `environment` | Yes | The environment it describes (B-1) |
| `availability` | Yes | What the platform must reach before a run, and what it does when it loses a worker (B-2, B-3) |
| `placement` | Yes | The placement rules. May be empty (B-4) |
| `allows_roles` | Yes | The node roles the environment may host. A placement uses only these (B-13) |
| `resource` | Yes | The resource limits, or `none` (B-5) |
| `timing` | Yes | The deadlines, or `none` (B-6) |
| `isolation` | Yes | The kinds of isolation required. May be empty (B-7) |
| `failure_model` | Yes | The failures the platform must survive (B-8) |
| `distribution` | Yes | The distribution rules. May be empty (B-9) |
| `excludes` | Yes | The systems the environment rules out. May be empty (B-11) |
| `claims` | Yes | The conformance claims it makes (B-12) |
| `provenance` | Yes | The seed and checklist items it came from. A trace field |

## References

**`serves` is the only reference field.** It must resolve exactly, to an admitted
`platform_profile`, and that profile must name this environment profile in its `refers_to`
(GS-2). `platform::PPCN_GOVERNANCE_V0#GS-2` refuses both profiles
when they disagree. `provenance` is a trace field. Construction records it without resolving it.

## Versions

**A change to any declaration field makes a new version**, and it needs the joint acceptance of rule
6 of the spine. Rewording the prose keeps the same version.

## Projection

An environment profile has no projection of its own. It appears in the snapshot's kind index and
identity index.

## Machine block

```yaml
envelope:
  identity: platform::PPKC_ENVIRONMENT_PROFILE_V0
  version: 0
  kind: kind_contract
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  contract_for: environment_profile
  identity_rules:
    namespace: platform
    pattern: PPEP_<NAME>_V<version>
    name_characters: capitals_digits_underscores
    version_suffix_matches_envelope: true
  governance_assertion: genesis_may_omit
  after_genesis_governed_by: serves
  fields:
    serves:
      required: true
      holds: reference
      to_kind: platform_profile
    environment:
      required: true
      holds: one_of
      values: [single_node, single_node_multi_worker, multi_node_federated, edge]
    availability:
      required: true
      holds: mapping
      fields:
        reachable_before_execution: {required: true, holds: list, of: one_of, values: [snapshot, evidence_store, coordinator]}
        on_worker_lost: {required: true, holds: one_of, values: [refuse_the_run, redispatch_work_not_yet_begun]}
    placement:
      required: true
      holds: list
      of: one_of
      values: [no_executing_node_holds_signing_key, only_boundary_node_reachable_from_outside, no_executing_node_holds_evidence_store]
    allows_roles:
      required: true
      holds: list
      min_items: 1
      of: one_of
      values: [boundary, coordinator, worker, evidence_store, signer]
    resource:
      required: true
      holds: word
    timing:
      required: true
      holds: word
    isolation:
      required: true
      holds: list
      of: one_of
      values: [network_segmentation, encryption_at_rest, isolation_between_tenants]
    failure_model:
      required: true
      holds: one_of
      values: [crash_stop, crash_recovery, crash_recovery_with_partitions]
    distribution:
      required: true
      holds: list
      of: one_of
      values: [replication, reachability, bounded_staleness, agreement_on_current_snapshot]
    excludes:
      required: true
      holds: list
      of: word
    claims:
      required: true
      holds: list
      of: one_of
      values: [relocation_changes_no_determination, equivalence_across_environments]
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

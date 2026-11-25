# PLATFORM_LANE_MAP_V0

The rules that turn a platform's seeds into the platform's own lane artifacts. Every platform answers
the same template questions with the same options, so one map serves every platform.
`tools/generator/platform_lanes.py` applies it. The tool holds no content. Every value it writes
comes from a seed answer or from this map.

The map covers the 13 artifacts that belong to one platform, each named after it. The artifacts that
every platform shares sit in `pgc-ri2-platforms/registry/`. A platform's answers select them, and
nothing generates them.

## How a field is worked out

A field's rule is one of these. A field that holds a mapping of rules is worked out field by field.

| Rule | Gives |
|---|---|
| `one: <item>` | The one option the item chose, as a word |
| `chosen: <item>` | Every option the item chose, as words, in the template's order |
| `key: <item>` with `at: <key>` | The value the answer holds under that key |
| `has: [<item>, <option>]` | `true` when the item chose that option |
| `value: <value>` | The value itself. `{P}` stands for the platform's name |
| `each:` a list of `{when: [<item>, <option>], item: <value>}` | Each value whose option the platform chose |

`values` lists `[option, value]` pairs, for an option whose words are not its value. `at` reads
a part of an answer that holds several parts. A `null` value leaves the field out. `keep: true` keeps an option's text as written. A word
is the option's text in lower case, with a leading "the" dropped and every run of other characters
written as `_`.

**The tool refuses** a rule that reads an item the platform has not decided, a `one` that finds no
choice or several, and an option that `values` does not list. It names the item.

## Machine block

```yaml
platform_authority: platform::PPAU_PLATFORM_V0
owner_authority: platform::PPAU_OWNER_V0
artifacts:
  - name: PPNP_{P}_V0
    kind: platform_profile
    lane: platform-policy
    title: Platform profile
    says: what the platform is, and what it claims, as its policy answers declare
    authority: owner
    governed_by: genesis
    accepted_by: [platform_architect, domain_side_party]
    externality: pending_second_acceptor
    seed: policy
    items: [A-1, A-3, A-4, A-5, A-6, A-7, A-8, A-9, A-10, A-11, A-12, A-13, A-14, A-15, A-16, A-17, A-18, A-21]
    fields:
      derives_from: {key: A-17, at: profile}
      facilities: {chosen: A-1}
      domains:
        required: {chosen: A-18, at: required}
        excluded: {chosen: A-18, at: excluded}
      outcomes: {chosen: A-3}
      result_classes: {chosen: A-4}
      interaction_forms_governed: {one: A-13, values: [["yes", yes_governed], ["no", not_governed], ["not applicable", not_applicable]]}
      protocol_bindings_governed: {one: A-14, values: [["yes", yes_governed], ["no", not_governed], ["not applicable", not_applicable]]}
      projections: {chosen: A-5}
      namespaces:
        form: {value: "<namespace>::<IDENTITY>"}
        closed: {has: [A-6, "<namespace>::<IDENTITY>, closed set"]}
      evidence_retention: {key: A-8, at: days}
      sufficiency: {chosen: A-12}
      partial_application: {one: A-21, values: [["refuse the run, never resume", never_resumed], ["resume from a declared state", resumed_from_declared_state]]}
      trust_root: {one: A-7, values: [["none: the platform vouches for its own evidence", none], ["one operator key", one_operator_key], ["separate builder and operator keys", separate_builder_and_operator_keys], ["quorum of keys", quorum_of_keys], ["hardware-backed key", hardware_backed_key]]}
      read_surface:
        openness: {one: A-9}
        reads_attributed: {has: [A-10, "yes"]}
        reach: {one: A-11, values: [["not applicable", not_applicable], ["declared local port", declared_local_port], ["declared inspection binding", declared_inspection_binding], ["a local read tool on the same host", local_read_tool_on_same_host]]}
      claims: {chosen: A-16, keep: true}
      genesis_discharge:
        discharged_by: {chosen: A-15, values: [["every node verifies a signed manifest", signed_manifest_verified_by_every_node], ["independent rebuild reproduces the identity", independent_rebuild_reproduces_identity], ["checker re-derives the closure", checker_rederives_closure], ["acceptance recomputes integrity from every artifact's bytes", integrity_recomputed_from_constituent_bytes], ["composition conformance rules pass", composition_conformance_rules_pass]]}
        pending: {value: [externality]}
      refers_to:
        environment_profile: {value: "platform::PPEP_{P}_V0"}
        kind_vocabulary: {value: platform::PPKV_V0}
        record_field_classification: {value: platform::PPEC_V0}
        admissibility_table: {value: platform::PPAD_V0}
        constitutions: {value: derived_from_facilities}
      standard_coverage:
        value:
          revision: "06749db"
          not_restated:
            - {part: 1a, reason: specification_subject}
            - {part: 7a, reason: conformance_subject}
            - {part: 7b, reason: conformance_subject}
  - name: PPEP_{P}_V0
    kind: environment_profile
    lane: platform-policy
    title: Environment profile
    says: where the platform runs and what it may rely on there
    authority: owner
    governed_by: genesis
    accepted_by: [platform_architect, domain_side_party]
    externality: pending_second_acceptor
    seed: policy
    items: [B-1, B-2, B-3, B-4, B-5, B-6, B-7, B-8, B-9, B-11, B-12, B-13]
    fields:
      serves: {value: "platform::PPNP_{P}_V0"}
      environment: {one: B-1}
      availability:
        reachable_before_execution: {chosen: B-2}
        on_worker_lost: {one: B-3, values: [["refuse the run", refuse_the_run], ["re-dispatch work not yet begun", redispatch_work_not_yet_begun]]}
      placement: {chosen: B-4, values: [["no executing node holds the signing key", no_executing_node_holds_signing_key], ["only the boundary node is reachable from outside", only_boundary_node_reachable_from_outside], ["no executing node holds the evidence store", no_executing_node_holds_evidence_store]]}
      allows_roles: {chosen: B-13}
      resource: {key: B-5, at: bounds}
      timing: {key: B-6, at: deadlines}
      isolation: {chosen: B-7}
      failure_model: {one: B-8}
      distribution: {chosen: B-9}
      excludes: {chosen: B-11}
      claims: {chosen: B-12}
  - name: PBPL_{P}_V0
    kind: placement
    lane: platform-behavior
    title: Placement
    says: which nodes exist, which accept a snapshot, and what runs each execution
    governed_by: [platform::PPNP_{P}_V0, platform::PPEP_{P}_V0]
    seed: behavior
    items: [C1-1, C1-2, C1-3, C1-4]
    fields:
      roles: {chosen: C1-1}
      acceptance_location: {one: C1-2, values: [["every node accepts", every_node], ["the coordinator accepts", the_coordinator]]}
      assignment: {one: C1-3}
      isolation: {one: C1-4}
  - name: PBSC_{P}_V0
    kind: scheduling
    lane: platform-behavior
    title: Scheduling
    says: how the platform orders executions and their writes
    governed_by: [platform::PPNP_{P}_V0, platform::PPEP_{P}_V0]
    seed: behavior
    items: [C2-1, C2-2, C2-3]
    fields:
      schedule: {one: C2-1}
      write_order_unit: {one: C2-2}
      independent_steps: {one: C2-3}
  - name: PBST_{P}_V0
    kind: state_and_storage
    lane: platform-behavior
    title: State and storage
    says: which stores the platform keeps, and how a run commits to them
    governed_by: [platform::PPNP_{P}_V0]
    seed: behavior
    items: [C3-1, C3-2, C3-3, C13-1, C13-2]
    fields:
      store_classes: {chosen: C3-1}
      stores:
        each:
          - {when: [C6-2, "intent, receipt and reconcile"], item: {store: intents_and_receipts, class: append_only_log}}
          - {when: [C3-1, mutable record], item: {store: domain_records, class: mutable_record}}
          - {when: [C13-2, "with the run's changes, in one transaction"], item: {store: request_log, class: append_only_log, commits_with: domain_records}}
          - {when: [C13-2, on its own], item: {store: request_log, class: append_only_log}}
      writers: {one: C3-2}
      commit: {one: C3-3}
  - name: PBRC_{P}_V0
    kind: recovery
    lane: platform-behavior
    title: Recovery
    says: whether the platform records each execution as an attempt, and what a restart does with it
    governed_by: [platform::PPNP_{P}_V0, platform::PPEP_{P}_V0]
    seed: behavior
    items: [C4-1, C4-2]
    fields:
      attempts: {one: C4-1, values: [["no", not_recorded]]}
  - name: PBEF_{P}_V0
    kind: external_effects
    lane: platform-behavior
    title: External effects
    says: which effects on the outside world the platform allows, and how it governs them
    governed_by: [platform::PPNP_{P}_V0]
    seed: behavior
    items: [C6-1, C6-2]
    fields:
      effects:
        observing: {has: [C6-1, observing]}
        mutating: {one: C6-2, values: [["not allowed", null], ["intent, receipt and reconcile", intent_receipt_and_reconcile]]}
  - name: PBBD_{P}_V0
    kind: interaction_binding
    lane: platform-behavior
    title: Interaction binding
    says: which protocols reach the boundary, who can reach it, and how it knows the actor
    governed_by: [platform::PPNP_{P}_V0]
    seed: behavior
    items: [C7-1, C7-2, C7-3]
    fields:
      protocols: {chosen: C7-1}
      actor_identity: {one: C7-2, values: [["declared by caller", declared_by_caller], ["verified credential at the adapter", verified_credential_at_adapter]]}
      reach: {one: C7-3}
  - name: PBEV_{P}_V0
    kind: platform_evidence
    lane: platform-behavior
    title: Platform evidence
    says: where the platform keeps its evidence, and what protects it
    governed_by: [platform::PPNP_{P}_V0, platform::PPEP_{P}_V0]
    seed: behavior
    items: [C9-1, C9-2]
    fields:
      location: {one: C9-1, values: [["per node", per_node], ["a shared store that no executing node holds", shared_store_held_by_no_executing_node]]}
      protection: {one: C9-2}
  - name: PBBG_{P}_V0
    kind: budget
    lane: platform-behavior
    title: Budget
    says: whether each capability carries a deterministic budget
    governed_by: [platform::PPNP_{P}_V0]
    seed: behavior
    items: [C10-1]
    fields:
      budgets: {one: C10-1, values: [["no", none], ["yes, with a routable BUDGET_EXHAUSTED outcome", deterministic_with_routable_exhaustion]]}
  - name: PBUP_{P}_V0
    kind: change_and_versioning
    lane: platform-behavior
    title: Change and versioning
    says: how the platform moves to a new snapshot, and what a schema change may do
    governed_by: [platform::PPNP_{P}_V0]
    seed: behavior
    items: [C11-1, C11-2]
    fields:
      switch: {one: C11-1, values: [["stop and switch", stop_and_switch], ["each node accepts and switches on its own", each_node_accepts_and_switches]]}
      schema_change: {one: C11-2, values: [["no schema changes allowed", not_allowed], ["the transformation declares a migration", migration_declared_by_transformation]]}
  - name: PBDL_{P}_V0
    kind: debug_log
    lane: platform-behavior
    title: Debug log
    says: what the platform's debug log keeps, for how long, and who reads it
    governed_by: [platform::PPNP_{P}_V0]
    seed: behavior
    items: [C12-1, C12-2, C12-3, C12-4]
    fields:
      kept:
        lines_at: {one: C12-1, values: [["yes, a line when each run starts and one when it ends", [run_start, run_end]]]}
        line_holds: {value: [time, public_operation, outcome, result_class, error]}
        keeps_lines: {key: C12-2, at: lines}
        time: {one: C12-3, values: [["UTC, ISO 8601, to the millisecond", utc_iso8601_milliseconds]]}
        readers: {one: C12-4, values: [["the operator only", operator_only], ["the callers the platform admits as readers (A-9)", platform_readers]]}
        evidence: {value: never}
```

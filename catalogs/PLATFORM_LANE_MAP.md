# PLATFORM_LANE_MAP

The rules that turn a platform's seeds into the platform's own lane artifacts. Every platform answers
the same template questions with the same options, so one map serves every platform.
`tools/lanes/seeds_to_platform_lanes.py` applies it. The tool holds no content. Every value it writes
comes from a seed answer or from this map.

The map covers the artifacts that belong to one platform: 12 named after it, the read operations,
which each name the platform's profile, one reader for each reader class the platform chose (A-26), with its identification,
and one outside system for each kind of system an effect may reach (C6-3). The capability map decides which read operations
a platform's genesis lists. The artifacts every platform shares sit in `pgc-ri2-platforms/registry/`.
A platform's answers select them, and nothing generates them.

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
| `when: [<item>, <option>]` with `then:` and `otherwise:` | The `then` rule when the item chose that option, else the `otherwise` rule |

An artifact with `only_when: [<item>, <option>]` exists only when the item chose that option. With a list
of such pairs, it exists only when every item chose its option. The tool writes it then, and removes its
file otherwise.

`values` lists `[option, value]` pairs, for an option whose words are not its value. `at` reads
a part of an answer that holds several parts. A `null` value leaves the field out. `keep: true` keeps an option's text as written. A word
is the option's text in lower case, with a leading "the" dropped and every run of other characters
written as `_`.

**The tool refuses** a rule that reads an item the platform has not decided, a `one` that finds no
choice or several, and an option that `values` does not list. It names the item.

**`tools/lanes/check_lane_map.py` proves the map against the kind definitions** (D58). It changes
a platform's answers one at a time, as far as the template's rules allow, and runs these rules on
each answer set. It refuses the map when a rule refuses an answer the template allows, or when a
kind definition refuses an artifact the map writes.

## Machine block

```yaml
platform_authority: platform::PPAU_PLATFORM
owner_authority: platform::PPAU_OWNER
artifacts:
  - name: PPNP_{P}
    kind: platform_profile
    lane: platform-policy
    authority: owner
    governed_by: genesis
    accepted_by: [platform_architect, domain_side_party]
    externality: pending_second_acceptor
    seed: policy
    items: [A-1, A-3, A-4, A-5, A-6, A-7, A-8, A-9, A-10, A-11, A-12, A-13, A-14, A-15, A-16, A-17, A-18, A-21, A-25, A-26, A-27]
    fields:
      derives_from: {key: A-17, at: profile}
      facilities: {chosen: A-1}
      domains:
        required: {chosen: A-18, at: required}
        excluded: {chosen: A-18, at: excluded}
      outcomes: {chosen: A-3}
      call_forms: {chosen: A-27}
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
        readers: {chosen: A-26}
      proposers: {one: A-25, values: [["the platform architect for the platform, a forward-deployed business architect for domains, a federation steward for federations", {platform: [platform_architect], domain: [forward_deployed_business_architect], federation: [federation_steward]}], ["the platform architect or the owner for the platform, a forward-deployed business architect for domains, a federation steward for federations", {platform: [platform_architect, owner], domain: [forward_deployed_business_architect], federation: [federation_steward]}]]}
      claims: {chosen: A-16, keep: true}
      genesis_discharge:
        discharged_by: {chosen: A-15, values: [["every node verifies a signed manifest", signed_manifest_verified_by_every_node], ["independent rebuild reproduces the identity", independent_rebuild_reproduces_identity], ["checker re-derives the closure", checker_rederives_closure], ["acceptance recomputes integrity from every artifact's bytes", integrity_recomputed_from_constituent_bytes], ["composition conformance rules pass", composition_conformance_rules_pass]]}
        pending: {value: [externality]}
      refers_to:
        environment_profile: {value: "platform::PPEP_{P}"}
        kind_vocabulary: {value: platform::PPKV}
        evidence_content_rule: {value: platform::PPEC}
        admissibility_table: {value: platform::PPAD}
        constitutions: {value: derived_from_facilities}
      standard_coverage:
        value:
          revision: "v2"
          not_restated:
            - {part: 1a, reason: specification_subject}
            - {part: 7a, reason: conformance_subject}
            - {part: 7b, reason: conformance_subject}
  - name: PPEP_{P}
    kind: environment_profile
    lane: platform-policy
    authority: owner
    governed_by: genesis
    accepted_by: [platform_architect, domain_side_party]
    externality: pending_second_acceptor
    seed: policy
    items: [B-1, B-2, B-3, B-4, B-5, B-6, B-7, B-8, B-9, B-11, B-12, B-13, B-14]
    fields:
      environment: {one: B-1}
      availability:
        reachable_before_execution: {chosen: B-2}
        on_worker_lost: {one: B-3, values: [["refuse the run", refuse_the_run], ["re-dispatch work not yet begun", redispatch_work_not_yet_begun]]}
      placement: {chosen: B-4, values: [["the worker role never reads the signing key", worker_role_never_reads_signing_key], ["only the boundary role accepts connections from outside", only_boundary_role_accepts_connections_from_outside], ["the worker role adds evidence, and never changes or removes it", worker_role_adds_evidence_and_never_changes_or_removes_it]]}
      allows_roles: {chosen: B-13}
      resource: {key: B-5, at: bounds}
      timing: {key: B-6, at: deadlines}
      isolation: {chosen: B-7, values: [["roles on different nodes talk only over an encrypted link", roles_on_different_nodes_talk_only_over_encrypted_link], ["isolation between tenants", isolation_between_tenants]]}
      failure_model: {one: B-8}
      distribution: {chosen: B-9}
      excludes: {chosen: B-11}
      claims: {chosen: B-12}
      trusts:
        each:
          - {when: [B-14, the clock], item: {covers: "the clock of the machine, which gives each run and each deadline its time", looked_at: "how the runtime uses it: the scheduler compares it with the time a record entered its state, and every other reading is a stamp that decides nothing", look_again: "when a deadline has to be more exact than the clock"}}
          - {when: [B-14, whoever runs the machines], item: {covers: "the people who run the machines, who can read and change every file on them", looked_at: "who can sign in to each machine, and which files only the operator can read", look_again: "when anyone else can sign in to one of the machines"}}
  - name: PPOS_LOCAL_PLACE
    kind: outside_system
    lane: platform-policy
    governed_by: genesis
    seed: policy
    items: [C6-3, C6-7]
    only_when: [C6-3, "local places"]
    fields:
      system: {value: "a log on the local machine, outside the records the platform keeps for a domain"}
      domains_may: {value: change}
      answers: {one: C6-7, values: [["its own word about what it did and what it holds", {covers: "whether a line was added, as the file system reports it", looked_at: "how the platform adds a line: it writes an intent first and a receipt after", look_again: "when the log moves to another file system"}], ["nothing", {covers: "nothing", looked_at: "nothing, because no rule relies on an answer", look_again: "when a rule first relies on one"}]]}
  - name: PPOS_MAIL_SERVER
    kind: outside_system
    lane: platform-policy
    governed_by: genesis
    seed: policy
    items: [C6-3, C6-7]
    only_when: [C6-3, "mail servers"]
    fields:
      system: {value: "a mail server on which a domain has an account"}
      domains_may: {value: observe_and_change}
      answers: {one: C6-7, values: [["its own word about what it did and what it holds", {covers: "whether the server accepted a message, and what the mailbox holds. It says nothing about who read a message", looked_at: "how the platform treats a missing answer: it ends as unknown, and the platform looks for the message before it sends again", look_again: "when a domain relies on an answer to decide who someone is"}], ["nothing", {covers: "nothing", looked_at: "nothing, because no rule relies on an answer", look_again: "when a rule first relies on one"}]]}
  - name: PBPL_{P}
    kind: placement
    lane: platform-behavior
    governed_by: [platform::PPNP_{P}, platform::PPEP_{P}]
    seed: behavior
    items: [C1-1, C1-2, C1-3, C1-4]
    fields:
      roles: {chosen: C1-1}
      acceptance_location: {one: C1-2, values: [["every node accepts", every_node], ["the coordinator accepts", the_coordinator]]}
      assignment: {one: C1-3}
      isolation: {one: C1-4}
  - name: PBSH_{P}
    kind: scheduling
    lane: platform-behavior
    governed_by: [platform::PPNP_{P}, platform::PPEP_{P}]
    seed: behavior
    items: [C2-1, C2-3]
    fields:
      schedule: {one: C2-1, values: [["serial, one worker", serial_one_worker], ["serial in each domain, one worker for each domain", serial_in_each_domain], ["parallel, several workers", parallel_several_workers]]}
      independent_steps: {one: C2-3}
  - name: PBST_{P}
    kind: storage
    lane: platform-behavior
    governed_by: [platform::PPNP_{P}]
    seed: behavior
    items: [C2-2, C3-1, C3-2, C3-3, C3-4, C13-1, C13-2]
    fields:
      store_classes: {chosen: C3-1}
      stores:
        each:
          - {when: [C6-2, "intent, receipt and reconcile"], item: {store: intents_and_receipts, class: append_only_log}}
          - {when: [C3-1, mutable record], item: {store: domain_records, class: mutable_record}}
          - {when: [C13-2, "with the run's changes, in one transaction"], item: {store: request_log, class: append_only_log, commits_with: domain_records}}
          - {when: [C13-2, on its own], item: {store: request_log, class: append_only_log}}
      writers: {one: C3-2}
      write_order_unit: {one: C2-2}
      commit: {one: C3-3}
      format: {one: C3-4, values: [[JSON files, json], [SQLite databases, sqlite]]}
  - name: PBRC_{P}
    kind: recovery
    lane: platform-behavior
    governed_by: [platform::PPNP_{P}, platform::PPEP_{P}]
    seed: behavior
    items: [C4-1, C4-2]
    fields:
      attempts: {when: [C4-1, "yes"], then: {on_restart: {one: C4-2, values: [[resume, resume], [discard, discard]]}}, otherwise: {value: not_recorded}}
  - name: PBEF_{P}
    kind: external_effects
    lane: platform-behavior
    governed_by: [platform::PPNP_{P}]
    seed: behavior
    items: [C6-1, C6-2, C6-4, C6-5, C6-6]
    fields:
      effects:
        when: [C6-1, none]
        then: {value: none}
        otherwise:
          observing: {has: [C6-1, observing]}
          mutating: {one: C6-2, values: [["not allowed", null], ["intent, receipt and reconcile", intent_receipt_and_reconcile]]}
      credentials: {one: C6-4, values: [["no credentials", none], ["a local secrets file", local_secrets_file]]}
      answers_in_evidence: {one: C6-5, values: [["the whole answer", whole_answer], ["identifiers and outcomes only", identifiers_and_outcomes]]}
      run_cases_reach: {one: C6-6, values: [["the live system", live_system], ["a local stand-in", local_stand_in], ["not applicable", not_applicable]]}
  - name: PEIB_{P}
    kind: boundary
    lane: platform-binding
    governed_by: [platform::PPNP_{P}]
    seed: binding
    items: [A-24, C7-1, C7-2, C7-3]
    only_when: [A-1, "interaction boundary"]
    fields:
      protocols: {chosen: C7-1}
      identifies_by:
        each:
          - {when: [A-24, "a token only the operator can read"], item: {method: verified_credential, credential: operator_token, proves: [holds_the_key]}}
          - {when: [A-24, "the name the caller gives"], item: {method: declared_name, proves: []}}
          - {when: [C7-2, "a link mailed to the caller's address"], item: {method: verified_credential, credential: mailed_link, proves: [controls_the_address]}}
          - {when: [C7-2, "a key each member holds"], item: {method: verified_credential, credential: member_key, proves: [holds_the_key]}}
          - {when: [C7-2, "a sign-in through a member"], item: {method: sign_in_through_member, proves: [controls_the_address]}}
          - {when: [C7-2, "a name the caller gives"], item: {method: declared_name, proves: []}}
      reach: {one: C7-3}
  - name: PBED_{P}
    kind: evidence_store
    lane: platform-behavior
    governed_by: [platform::PPNP_{P}, platform::PPEP_{P}]
    seed: behavior
    items: [C9-1, C9-2]
    fields:
      location: {one: C9-1, values: [["per node", per_node], ["a shared store that no executing node holds", shared_store_held_by_no_executing_node]]}
      protection: {one: C9-2}
      event_envelope:
        value:
          event_id: {holds: digest, required: true}
          event: {holds: identity, required: true}
          occurred_at: {holds: text, required: true}
          workflow: {holds: identity, required: true}
          run: {holds: digest, required: true}
          snapshot: {holds: digest, required: true}
          trigger: {holds: one_of, values: [command, event, deadline], required: true}
          causation_id: {holds: digest, required: true}
          initiating_actor_id: {holds: text, required: true}
          correlation_id: {holds: digest, required: true}
          content_digest: {holds: digest, required: true}
  - name: PBBG_{P}
    kind: budget
    lane: platform-behavior
    governed_by: [platform::PPNP_{P}]
    seed: behavior
    items: [C10-1]
    fields:
      budgets: {one: C10-1, values: [["no", none], ["yes, with a routable BUDGET_EXHAUSTED outcome", deterministic_with_routable_exhaustion]]}
  - name: PBDY_{P}
    kind: delivery
    lane: platform-behavior
    governed_by: [platform::PPNP_{P}]
    seed: behavior
    items: [C15-1, C15-2, C15-3, C15-4]
    fields:
      partitions: {one: C15-1, values: [["one", 1]]}
      attempts: {one: C15-2, values: [["once", 1], ["three times", 3], ["five times", 5]]}
      released_by: {one: C15-3, values: [["the operator", operator]]}
      identity_lasts: {one: C15-4, values: [["one day", 86400], ["seven days", 604800], ["thirty days", 2592000]]}
  - name: PBCV_{P}
    kind: change_and_versioning
    lane: platform-behavior
    governed_by: [platform::PPNP_{P}]
    seed: behavior
    items: [C11-1, C11-2]
    fields:
      switch: {one: C11-1, values: [["stop and switch", stop_and_switch], ["each node accepts and switches on its own", each_node_accepts_and_switches]]}
      schema_change: {one: C11-2, values: [["no schema changes allowed", not_allowed], ["the platform makes the safe changes, and refuses any other", safe_changes_only], ["the transformation declares a migration", migration_declared_by_transformation]]}
  - name: PBDL_{P}
    kind: debug_log
    lane: platform-behavior
    governed_by: [platform::PPNP_{P}]
    seed: behavior
    items: [C12-1, C12-2, C12-3, C12-4]
    fields:
      kept:
        when: [C12-1, "no"]
        then: {value: not_kept}
        otherwise:
          lines_at: {one: C12-1, values: [["yes, a line when each run starts and one when it ends", [run_start, run_end]]]}
          line_holds: {value: [time, public_operation, outcome, result_class, error]}
          keeps_lines: {key: C12-2, at: lines}
          time: {one: C12-3, values: [["UTC, ISO 8601, to the millisecond", utc_iso8601_milliseconds]]}
          readers: {one: C12-4, values: [["the operator only", operator_only], ["the callers the platform admits as readers (A-9)", platform_readers]]}
          evidence: {value: never}
  - name: PBAC_OPERATOR
    kind: reader
    lane: platform-behavior
    governed_by: [platform::PPNP_{P}]
    seed: behavior
    items: [A-24, A-26]
    only_when: [A-26, "operator"]
    fields:
      actor: {value: operator}
  - name: PEID_OPERATOR
    kind: platform_identification
    lane: platform-binding
    governed_by: [platform::PPNP_{P}]
    seed: behavior
    items: [A-24, A-26]
    only_when: [A-26, "operator"]
    fields:
      identifies: {value: platform::PBAC_OPERATOR}
      method: {one: A-24, values: [["a token only the operator can read", verified_credential], ["the name the caller gives", declared_name]]}
      credential: {one: A-24, values: [["a token only the operator can read", operator_token], ["the name the caller gives", null]]}
      proves: {when: [A-24, "a token only the operator can read"], then: {value: [holds_the_key]}, otherwise: {value: []}}
      lasts: {one: A-24, values: [["a token only the operator can read", "one command, or one session of the inspector's pages until their server stops"], ["the name the caller gives", "one read"]]}
      trusts: {one: A-24, values: [["a token only the operator can read", {covers: "whoever reads the token file acts as the operator", looked_at: "the file: only its owner can read it, and that account also owns the snapshot. The inspector checks both before it takes the token", look_again: "when a second person operates the platform"}], ["the name the caller gives", {covers: "the name the caller gives, which proves nothing", looked_at: "nothing, because the platform takes the name as given", look_again: "when a reader must not see what another may"}]]}
  - name: PBAC_CLIENT
    kind: reader
    lane: platform-behavior
    governed_by: [platform::PPNP_{P}]
    seed: behavior
    items: [A-24, A-26]
    only_when: [A-26, "client"]
    fields:
      actor: {value: client}
  - name: PEID_CLIENT
    kind: platform_identification
    lane: platform-binding
    governed_by: [platform::PPNP_{P}]
    seed: behavior
    items: [A-24, A-26]
    only_when: [[A-26, "client"], [A-24, "the name the caller gives"]]
    fields:
      identifies: {value: platform::PBAC_CLIENT}
      method: {value: declared_name}
      proves: {value: []}
      lasts: {value: "one read"}
      trusts: {value: {covers: "the name the caller gives, which proves nothing", looked_at: "nothing, because the platform takes the name as given", look_again: "when a reader must not see what another may"}}
  - name: PBAC_CHECKER
    kind: reader
    lane: platform-behavior
    governed_by: [platform::PPNP_{P}]
    seed: behavior
    items: [A-24, A-26]
    only_when: [A-26, "checker"]
    fields:
      actor: {value: checker}
  - name: PEID_CHECKER
    kind: platform_identification
    lane: platform-binding
    governed_by: [platform::PPNP_{P}]
    seed: behavior
    items: [A-24, A-26]
    only_when: [[A-26, "checker"], [A-24, "the name the caller gives"]]
    fields:
      identifies: {value: platform::PBAC_CHECKER}
      method: {value: declared_name}
      proves: {value: []}
      lasts: {value: "one read"}
      trusts: {value: {covers: "the name the caller gives, which proves nothing", looked_at: "nothing, because the platform takes the name as given", look_again: "when a reader must not see what another may"}}
  - name: PBAC_EVERY_CALLER
    kind: reader
    lane: platform-behavior
    governed_by: [platform::PPNP_{P}]
    seed: behavior
    items: [A-24, A-26]
    only_when: [A-26, "every caller"]
    fields:
      actor: {value: every_caller}
  - name: PBRO_ARTIFACTS_BY_KIND
    kind: read_operation
    lane: platform-behavior
    governed_by: [platform::PPNP_{P}]
    seed: behavior
    items: [C8-2]
    fields:
      answers: {value: what_it_contains}
      class: {value: read}
      reads: {value: [platform::PPDV_KIND_INDEX]}
      evidence: {value: false}
      inputs: {value: {kind: {required: true, holds: kind}}}
      answer: {value: {identities: {required: true, holds: list, of: identity}}}
  - name: PBRO_ARTIFACT_BY_IDENTITY
    kind: read_operation
    lane: platform-behavior
    governed_by: [platform::PPNP_{P}]
    seed: behavior
    items: [C8-2]
    fields:
      answers: {value: what_it_contains}
      class: {value: read}
      reads: {value: [platform::PPDV_IDENTITY_INDEX, platform::PPDV_CANONICAL_FORM]}
      evidence: {value: false}
      inputs: {value: {identity: {required: true, holds: identity}}}
      answer: {value: {kind: {required: true, holds: kind}, declaration: {required: true, holds: kind_declaration}}}
  - name: PBRO_DETERMINATIONS_ABOUT
    kind: read_operation
    lane: platform-behavior
    governed_by: [platform::PPNP_{P}]
    seed: behavior
    items: [C8-2]
    fields:
      answers: {value: what_it_determined}
      class: {value: read}
      reads: {value: [platform::PPDV_IDENTITY_INDEX]}
      evidence: {value: true}
      inputs: {value: {identity: {required: true, holds: identity}}}
      answer: {value: {records: {required: true, holds: list, of: mapping, fields: {record_type: {required: true, holds: word}, consequence: {required: true, holds: word}, governing_ref: {required: true, holds: identity}, subject_ref: {required: true, holds: identity}}}}}
  - name: PBRO_GOVERNANCE_OF
    kind: read_operation
    lane: platform-behavior
    governed_by: [platform::PPNP_{P}]
    seed: behavior
    items: [C8-2]
    fields:
      answers: {value: what_governs_what}
      class: {value: {follows: [governed_by, constituted_by]}}
      reads: {value: [platform::PPDV_IDENTITY_INDEX, platform::PPDV_CANONICAL_FORM]}
      evidence: {value: false}
      inputs: {value: {identity: {required: true, holds: identity}}}
      answer: {value: {governed_by: {required: true, holds: list, of: identity}}}
  - name: PBRO_OPERATIONS
    kind: read_operation
    lane: platform-behavior
    governed_by: [platform::PPNP_{P}]
    seed: behavior
    items: [C8-2]
    fields:
      answers: {value: what_governs_what}
      class: {value: read}
      reads: {value: [platform::PPDV_KIND_INDEX, platform::PPDV_CANONICAL_FORM]}
      evidence: {value: false}
      inputs: {value: {system: {required: true, holds: word}}}
      answer: {value: {operations: {required: true, holds: list, of: mapping}, unreached: {required: true, holds: list, of: identity}, decided_by: {required: true, holds: mapping}}}
  - name: PBRO_PROFILE
    kind: read_operation
    lane: platform-behavior
    governed_by: [platform::PPNP_{P}]
    seed: behavior
    items: [C10-1]
    only_when: [C10-1, "yes, with a routable BUDGET_EXHAUSTED outcome"]
    fields:
      answers: {value: what_it_determined}
      class: {value: read}
      reads: {value: [platform::PPDV_KIND_INDEX, platform::PPDV_CANONICAL_FORM]}
      evidence: {value: true}
      inputs: {value: {system: {required: true, holds: word}}}
      answer: {value: {steps: {required: true, holds: list, of: mapping, fields: {workflow: {required: true, holds: identity}, step: {required: true, holds: identity}, component: {required: true, holds: identity}, base: {required: true, holds: number}, per_record: {required: true, holds: number}, per_byte: {required: true, holds: number}, runs: {required: true, holds: number}, median: {required: true, holds: number}, p95: {required: true, holds: number}, max: {required: true, holds: number}, peak_percent: {required: true, holds: number}}}}}
  - name: PBRO_SNAPSHOT_SELF
    kind: read_operation
    lane: platform-behavior
    governed_by: [platform::PPNP_{P}]
    seed: behavior
    items: [C8-2]
    fields:
      answers: {value: what_it_is}
      class: {value: read}
      reads: {value: [platform::PPDV_STORE_INDEX, platform::PPDV_IDENTITY_INDEX]}
      evidence: {value: false}
      inputs: {value: {}}
      answer: {value: {snapshot: {required: true, holds: digest}, constituents: {required: true, holds: list, of: digest}, claimed_profile: {required: true, holds: identity}}}
  - name: PBRO_TRANSITIONS_OF
    kind: read_operation
    lane: platform-behavior
    governed_by: [platform::PPNP_{P}]
    seed: behavior
    items: [C8-2]
    fields:
      answers: {value: what_governs_what}
      class: {value: read}
      reads: {value: [platform::PPDV_IDENTITY_INDEX, platform::PPDV_KIND_INDEX, platform::PPDV_CANONICAL_FORM]}
      evidence: {value: false}
      inputs: {value: {identity: {required: true, holds: identity}}}
      answer: {value: {transitions: {required: true, holds: list, of: mapping}}}
  - name: PBRO_WRITERS_OF
    kind: read_operation
    lane: platform-behavior
    governed_by: [platform::PPNP_{P}]
    seed: behavior
    items: [C8-2]
    fields:
      answers: {value: what_governs_what}
      class: {value: read}
      reads: {value: [platform::PPDV_IDENTITY_INDEX, platform::PPDV_KIND_INDEX, platform::PPDV_CANONICAL_FORM]}
      evidence: {value: false}
      inputs: {value: {identity: {required: true, holds: identity}}}
      answer: {value: {writers: {required: true, holds: list, of: mapping}}}
```

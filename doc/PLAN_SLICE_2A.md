# Plan: Slice 2a — the Event's Shape, Declared Keys and Fuel Budgets

Working plan. Delete it when slice 2a closes.

## 1. Goal

Slice 2a gives every contract the shape that event activation (2b), waiting (2c) and runtime
scaling (slice 4) need. It adds no new machinery: every run behaves as before.

- Each event declares its meaning and subject, and names the type of each record it carries.
  A carried record may carry named fields of its own, copied at commit.
- The platform declares one envelope. Each trail entry carries it, with what started the run.
- Each ingress holds its activation paths. Today's ingress becomes the `command` path. The grammar
  for an event path is fixed now, and 2b first uses it.
- Each intent input that names a record holds a typed reference.
- Each workflow that changes an existing record declares its key.
- Each binding declares its component's fuel budget, and the inspector reports a fuel profile.

**Done when:**
- `regression.sh --clean` passes;
- each new law has a planted defect that construction refuses;
- every run case passes unchanged;
- each trail entry carries the envelope, and `check_envelopes.py` holds it to the declaration;
- a planted component that overruns its budget ends `budget_exhausted`;
- the inspector's fuel profile gives the same numbers on two machines.

## 2. Where each piece starts

| Piece | Today | 2a |
|---|---|---|
| Event contract (`DBEV`) | `event` and `carries`, each carried value `{holds: text}` | Adds `meaning` and `subject`. Each carried value is `{holds: reference, of: <DPOT>, fields: [...]}` (S8) |
| Trail | The store's `log`: one entry per run, with its `announced` events, written in the same file write as the records | Each announced event in the log carries the platform envelope |
| Envelope | Spread over the run record and the log | Declared once by the platform. The runtime fills it |
| Ingress (`DBTI`) | `operation_identity`, `authorization`, `normalization` | `paths`, with one `command` path that holds those three fields. An event path names its event and maps each input from a carried value or field |
| Intent inputs | Every input holds `text`, including one that names a record | An input that names a record holds `{holds: reference, of: <DPOT>}` |
| Workflow key | None. Uniqueness already lives on fields, as `unique_within` | `intent.key`: the input that names the record the run changes |
| Fuel | One global `--fuel` for every component | `budget` on each domain binding. The runtime reads it |
| Profile | Each step's record keeps the fuel it used | The inspector reports used against budget, per workflow and step |

The log already commits with the records, so the outbox rule (paper 04, E1) holds today. 2a gives
the log's entries their envelope.

## 3. Steps

| # | Step | Repositories |
|---|---|---|
| 0 | The web_wallet tracer, on paper: web_wallet's contracts written by hand through 2b, 2c and slice 3, with slice 4's routing key, against 2a's fields. It found five fields 2a lacked, and step 1 now holds them (section 3a) | transformation |
| 1 | Platform contracts, in one genesis reseal: `PPKC_DOMAIN_EVENT` gains `meaning`, `subject` and typed `carries`, each carried record with its `fields`; `PPKC_TRANSPORT_INGRESS` holds `paths`, with the event path's grammar (the event, and inputs from a carried value or field); `PPKC_WORKFLOW` types each input that names a record as a reference, and gains `intent.key`; `PPKC_DOMAIN_EXECUTION_RUNTIME_BINDING` gains `budget`; the platform's `BUDGET` declares a fuel margin (C10-2); the platform declares the envelope (section 4); a read operation `PBRO_PROFILE`; each field definition in a kind contract holds its `position` among its siblings, so the shared writer can read the order from the sealed genesis (section 6a). Each new law lands as a condition with a planted defect (section 5) | platforms, transformation |
| 2 | **The shared writer, in step 1's batch.** One writer renders every generated artifact from its kind contract: the fields in the contract's order, its header line, and nothing the contract does not declare. `ledger_to_behavior.py`, `ledger_to_models.py`, `ledger_to_policy.py` and `seeds_to_platform_lanes.py` keep only a map from ledger answers to fields (section 6a). **Then the new questions.** O-4 asks `meaning`, the fields each carried record carries, and `subject` when an event carries more than one record. The ledger laws check them, and refuse a carried field that holds personal data. The generator types each input that names a record from O-1, with no new question. The kind contracts' new fields reach every artifact through the writer. `version` and the carried types come from the ledger with no question (section 6) | transformation |
| 3 | Readers follow the ingress move: construction, the Python checker, the runtime, the inspector and the reading views read `paths[].command`. The runtime reads a reference input as the record's identity, as it reads the text today | construction, transformation, execution, snapshot |
| 4 | The runtime fills the envelope on each announced event in the log, with `trigger: command` and the request as `causation_id`, and copies each carried field's value at commit. It reads each component's budget from its binding, and names the path it took in the run record. `check_envelopes.py` checks the log's envelopes | execution, transformation |
| 5 | The component check measures the most fuel each component uses across its run cases. The binding generator sets the budget to that measure times the margin the platform's `BUDGET` declares. A planted component overruns its budget | execution, transformation, domains |
| 6 | Domains answer the new questions and regenerate, Collatz first (section 7) | domains |
| 7 | The inspector's Profile page: per workflow and step, fuel used against budget, as median, 95th percentile and maximum, from the run records. The build measures the platform's fuel per millisecond and records it in the evidence | snapshot, execution, transformation |
| 8 | Close: DESIGN decisions, papers 03, 04 and 05 updated to state what holds now, the regression's new sections, the SOTU. The meta-model view: a tool works out, from the sealed kind contracts alone, each kind as a class with its fields, each reference as an association, and each law as a constraint (`tools/lanes/draw_meta_model.py`, through the inspector), as a reading view with one Mermaid class diagram per lane. Nobody draws it, so it cannot drift | transformation, snapshot, .github |

Step 0 comes first and changes no file outside `doc/`. The shared writer is built next, and passes
its round-trip gate (section 6a) before any contract changes. Then step 1 and step 2 land as one
batch, with one genesis reseal, so every generated file is rewritten once. Step 3 follows at once,
since the reseal breaks every reader of the old ingress.

## 3a. Step 0: the web_wallet tracer

`doc/TRACER_WEB_WALLET.md` writes web_wallet's contracts by hand for four cases, and checks each
against 2a's fields. Nothing in it is generated, sealed or run.

| Slice | Case |
|---|---|
| 2b | `accept_user`'s event starts `create_wallet`, so an accepted user gets a wallet with no second request |
| 2c | A user left `awaiting_review` for 30 days lapses at a deadline |
| 3 | The identity subdomain becomes its own domain, and the accepted user crosses as a federation event |
| 4 | Two registrations with one email address arrive at once, and route by one key |

The tracer found five fields 2a lacked. Step 1 holds each one:

| Gap | Field | Why a later slice needs it |
|---|---|---|
| G1 | `fields` on a carried record, copied at commit | `create_wallet` needs the user's public key. Across domains, a listener can read it from nothing but the event |
| G2 | An event path maps an input from a carried field | The listener fills its inputs from the event alone |
| G3 | An intent input that names a record holds a typed reference | `intent.key` names a typed input |
| G4 | `trigger` and `causation_id` in the envelope | A deadline run has no actor and no causing event |
| G6 | An event path names its event, and the snapshot it composes with fixes the event's shape. No artifact carries a version (D36) | An event that crosses domains is a published contract |

The other three findings need no field in 2a:
- across domains, a reference is carried and never dereferenced;
- a create routes by one key, and the commit check guards its other unique values;
- a numbered record is a contention hot spot for slice 4's conflict report.

## 4. The envelope

The platform declares the envelope once, in `PLATFORM_EVIDENCE`. Each announced event in the log
carries:

| Group | Field | Filled from |
|---|---|---|
| Identity | `event_id` | The digest of the run's identity and the event's identity. A replay of the run gives the same `event_id` |
| Identity | `event` | The event contract |
| Time | `occurred_at` | The run's commit time |
| Producer | `workflow`, `run`, `snapshot` | The run |
| Causality | `trigger` | What started the run: `command`, `event` or `deadline`. In 2a, always `command` |
| Causality | `causation_id` | The request's digest for a command. 2b gives the causing event's `event_id`, and 2c the time event's identity |
| Causality | `initiating_actor_id` | The caller of a command path. A run that no person started has none |
| Causality | `correlation_id` | The run's identity, for a command. 2b carries it along a chain |
| Integrity | `content_digest` | The digest of the carried values and fields |

The envelope names each carried record by identity, as the log does today. The carried fields are
the only values a trail entry holds, and a ledger law keeps personal data out of them (C-5).

## 5. New laws

| Law | Rule | Planted defect |
|---|---|---|
| V1 | An event's `subject` names one of its carried values | A subject that names no carried value |
| V2 | Each carried value references a record type the workflow affects | A carried value of an unaffected type |
| V3 | Each carried field is a field of its carried record type, and holds no personal data | A carried field that names `email_address` |
| I1 | An intent input that holds a reference names a record type construction has admitted. Slice 3 then admits another domain's type without a change to the law | A reference input to a record type no snapshot holds |
| T1 | Each path fills every required input of the intent, and names no input the intent lacks | A command path that leaves a required input unmapped |
| T2 | An event path maps an input only from a value or field its event carries. It lands with T1, and its planted defect waits for 2b's first event path | An input from a field the event does not carry |
| K10 | A workflow that changes an existing record declares `intent.key`, and the key names an input that holds a reference to an affected record type | A key that names an input of another type |
| O1 | Each field definition in a `fields` mapping holds a position from 1 to the number of fields, each number once | Two fields that share a position |
| B1 | A binding's budget is the measured fuel times the platform's margin, and every run case fits it | A planted component that loops past its budget |

## 6. What the machine works out, and what people answer

| Field | Who decides |
|---|---|
| Carried record types | The machine, from O-4's `carries` and C-1's states |
| `subject` | The machine when an event carries one record. The designer in O-4 when it carries several |
| `meaning` | The designer, in O-4: one sentence for the fact the event reports |
| Carried `fields` | The designer, in O-4: the fields each carried record carries. A ledger law refuses a personal one |
| Input types | The machine: an input that O-1 says names a record holds a reference to that record type |
| `intent.key` | The machine, from the input that identifies the affected record. A ledger law refuses an ambiguous case |
| `budget` | The machine: the most fuel the component used across its run cases, times the margin in the platform's `BUDGET` (ledger question C10-2). Nobody edits it |

## 6a. The shared writer

Today each generator holds its artifacts' shape as inline YAML text: `ledger_to_behavior.py` alone
holds 26 such templates. The kind contract already declares every field, whether it is required,
and what it holds. The writer reads that declaration, so the shape lives in one place.

| Part | Holds |
|---|---|
| Kind contract | The fields, their order and their types. It stays the only template |
| Shared writer | One function: kind contract and values in, artifact file out. It writes the header line, the envelope and the declaration in the contract's field order |
| Generator | A map from ledger answers to field values, per kind. It holds no layout |

- The writer refuses a value for a field the kind contract does not declare, and a missing
  required field, so a generator fails before construction does.
- A new field reaches every artifact of its kind once the kind contract declares it and a generator
  maps a value to it.
**Field order.** Construction seals canonical JSON, which sorts keys, so a sealed kind contract
keeps no authored order. Each field definition inside a `fields` mapping therefore holds its
`position`, a whole number from 1 up, as protobuf numbers its fields. The writer lays each level out
by position, and writes alphabetically where a level declares none. A position is a number, so no
field name becomes a value: canonical form refuses a value such as `on`, which a workflow step uses
as a field name. Law O1 refuses a position that is missing, repeated or out of range. The order
then lives with each field, and cannot drift from the field list.

**The round-trip gate.** Before any contract changes, the writer proves it changes no meaning. For
every artifact in every registry, the gate parses the file, renders it with the writer, and parses
the result. The two parses must be equal. Construction digests the parsed, canonical form, so an
equal parse means an equal identity. The writer may change a file's bytes, and never its identity.

## 7. The domains

Collatz goes first, end to end: its ledger and signed CR answer the new questions, it regenerates,
seals and passes its run cases. Code changes as Collatz needs. The other domains follow once Collatz
passes, and the way their signed CRs answer is decided then.

| Domain | How it answers |
|---|---|
| `collatz_conjecture` | First. Its signed CR_1 adds `meaning`, and builds as a chain on its first release. Its activity trail already keeps a log-only store, whose events carry the envelope |
| `address_book`, `book_library` | Their ledgers answer `meaning` directly |
| `web_mail`, `web_wallet` | No meanings in 2a. `meaning` is optional, the other three domains cover it, and a third release would rework both domains' chain tests. 2b's first event path brings web_wallet's next CR |

The budget needs no answer: the machine sets it in every domain.

## 8. Owner decisions

1. **How signed-CR domains answer new questions.** Collatz goes first with a new signed CR, and the
   code changes as it needs. web_mail and web_wallet wait for slice 2b, whose first event path
   needs a web_wallet CR anyway.
2a. **Two reseals.** Features 1 to 4 sealed and committed first. The ingress `paths`, the fuel
   profile and the close follow in a second batch, after Collatz's CR_1.
2. **Where the envelope is declared.** In `PLATFORM_EVIDENCE`, the platform's evidence lane, where
   producers and a federation both read it.
3. **Who sets a budget.** The machine: the most fuel measured across the run cases, times the margin
   the platform's `BUDGET` declares. A budget is only as good as the run cases, so the margin and the
   declared `budget_exhausted` outcome cover an input larger than any case.
4. **Collatz's trail.** A store that holds only the log. Every domain then has a trail, and 2b's
   listener reads each one the same way.

## 9. Risks

- **A template that grows a question meets older signed CRs.** The template's field list refuses an
  unknown field and requires none, so a signed CR without `meaning` stays valid. `meaning` is
  therefore optional in `PPKC_DOMAIN_EVENT`, and every domain answers it, for test coverage. The full
  ledgers of CR-based domains are projections, so `package_to_ledger.py` projects them again under
  the new template. A `since` revision on template questions waits for the first question an older
  CR must not be held to.
- **Every identity reseals.** Step 1 changes platform policy, so the genesis and every domain
  release get new identities. Each signed CR_1 is rebased, and its full ledger projected again
  (`package_to_ledger.py`), as after law K9.
- **The writer's first run rewrites every generated file.** The regression's "regenerates
  unchanged" check reports each one. Commit the new bytes only once every sealed identity matches
  the one before.
- **Parity.** Each new law is a condition in a kind contract, so construction and the Python checker
  read the same rule. Any law that needs code in either reader is a sign to recut it.

# Plan: Slice 2a — the Event's Shape, Declared Keys and Fuel Budgets

Working plan. Delete it when slice 2a closes.

## 1. Goal

Slice 2a gives every contract the shape that event activation (2b), waiting (2c) and runtime
scaling (slice 4) need. It adds no new machinery: every run behaves as before.

- Each event declares its meaning, version and subject, and names the type of each record it carries.
- The platform declares one envelope. Each trail entry carries it.
- Each ingress holds its activation paths. Today's ingress becomes the `command` path.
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
| Event contract (`DBEV`) | `event` and `carries`, each carried value `{holds: text}` | Adds `meaning`, `version` and `subject`. Each carried value is `{holds: reference, of: <DPOT>}` (S8) |
| Trail | The store's `log`: one entry per run, with its `announced` events, written in the same file write as the records | Each announced event in the log carries the platform envelope |
| Envelope | Spread over the run record and the log | Declared once by the platform. The runtime fills it |
| Ingress (`DBTI`) | `operation_identity`, `authorization`, `normalization` | `paths`, with one `command` path that holds those three fields |
| Workflow key | None. Uniqueness already lives on fields, as `unique_within` | `intent.key`: the input that names the record the run changes |
| Fuel | One global `--fuel` for every component | `budget` on each domain binding. The runtime reads it |
| Profile | Each step's record keeps the fuel it used | The inspector reports used against budget, per workflow and step |

The log already commits with the records, so the outbox rule (paper 04, E1) holds today. 2a gives
the log's entries their envelope.

## 3. Steps

| # | Step | Repositories |
|---|---|---|
| 0 | The web_wallet tracer, on paper: web_wallet's contracts written by hand through 2b, 2c and slice 3, with slice 4's routing key, against 2a's fields. Any field a later slice needs joins step 1 before the reseal (section 3a) | transformation |
| 1 | Platform contracts, in one genesis reseal: `PPKC_DOMAIN_EVENT` gains `meaning`, `version`, `subject` and typed `carries`; `PPKC_TRANSPORT_INGRESS` holds `paths`; `PPKC_WORKFLOW` gains `intent.key`; `PPKC_DOMAIN_EXECUTION_RUNTIME_BINDING` gains `budget`; the platform's `BUDGET` declares a fuel margin (C10-1); the platform declares the envelope (section 4); a read operation `PBRO_PROFILE`. Each new law lands as a condition with a planted defect (section 5) | platforms, transformation |
| 2 | **The shared writer first.** One writer renders every generated artifact from its kind contract: the fields in the contract's order, its header line, and nothing the contract does not declare. `ledger_to_behavior.py`, `ledger_to_models.py`, `ledger_to_policy.py` and `seeds_to_platform_lanes.py` keep only a map from ledger answers to fields (section 6a). **Then the new questions.** O-4 asks `meaning`, and `subject` when an event carries more than one record. The ledger laws check them. The kind contracts' new fields reach every artifact through the writer. `version` and the carried types come from the ledger with no question (section 6) | transformation |
| 3 | Readers follow the ingress move: construction, the Python checker, the runtime, the inspector and the reading views read `paths[].command` | construction, transformation, execution, snapshot |
| 4 | The runtime fills the envelope on each announced event in the log, reads each component's budget from its binding, and names the path it took (`command`) in the run record. `check_envelopes.py` checks the log's envelopes | execution, transformation |
| 5 | The component check measures the most fuel each component uses across its run cases. The binding generator sets the budget to that measure times the margin the platform's `BUDGET` declares. A planted component overruns its budget | execution, transformation, domains |
| 6 | Domains answer the new questions and regenerate, Collatz first (section 7) | domains |
| 7 | The inspector's Profile page: per workflow and step, fuel used against budget, as median, 95th percentile and maximum, from the run records. The build measures the platform's fuel per millisecond and records it in the evidence | snapshot, execution, transformation |
| 8 | Close: DESIGN decisions, papers 03, 04 and 05 updated to state what holds now, the regression's new sections, the SOTU | transformation, .github |

Step 0 comes first and changes no file outside `doc/`. Step 2's writer lands next, on its own,
against today's kind contracts. Then step 1 and the rest
of step 2 land as one batch, with one genesis reseal. Step 3 follows at once, since the reseal
breaks every reader of the old ingress.

## 3a. Step 0: the web_wallet tracer

2a fixes the contract shape that every later slice builds on. The tracer checks that shape against
later slices before anything reseals. It is written by hand, in `doc/TRACER_WEB_WALLET.md`, and
nothing generates, seals or runs it.

web_wallet carries every later slice, as Collatz cannot: it has two subdomains, records, several
atoms and a subdomain ready to become a domain.

| Slice | Case | Contracts it writes |
|---|---|---|
| 2b | `accept_user`'s event starts `create_wallet`, so an accepted user gets a wallet with no second request | `DBEV_USER_ACCEPTED` with `subject`; `DBTI_CREATE_WALLET` with a `command` and an `event` path; the standing policy |
| 2c | A user left `awaiting review` for 30 days lapses | A deadline path on a new `lapse_user` atom; the lifecycle transition it takes |
| 3 | The identity subdomain becomes its own domain (paper 03, section 8). The accepted user crosses to the wallet domain as a federation event | Both domains' events and ingress paths; the projection of the user in the wallet domain |
| 4 | Two registrations with one email address arrive at once | The key each run routes by: the `unique_within` email field |

**Done when:**
- each case is written in full with 2a's fields;
- each field the cases need, and 2a lacks, is named and added to step 1;
- each case's trail entries fit the envelope of section 4.

## 4. The envelope

The platform declares the envelope once, in `PLATFORM_EVIDENCE`. Each announced event in the log
carries:

| Group | Field | Filled from |
|---|---|---|
| Identity | `event_id` | The digest of the run's identity and the event's identity. A replay of the run gives the same `event_id` |
| Identity | `event`, `version` | The event contract |
| Time | `occurred_at` | The run's commit time |
| Producer | `workflow`, `run`, `snapshot` | The run |
| Causality | `initiating_actor_id` | The caller of a command path. 2b adds `causation_event_id` for an event path |
| Causality | `correlation_id` | The run's identity, for a command. 2b carries it along a chain |
| Integrity | `content_digest` | The digest of the carried values |

The envelope never holds content: it names the carried records by identity, as the log does today
(C-5).

## 5. New laws

| Law | Rule | Planted defect |
|---|---|---|
| V1 | An event's `subject` names one of its carried values | A subject that names no carried value |
| V2 | Each carried value references a record type the workflow affects | A carried value of an unaffected type |
| T1 | Each path fills every required input of the intent, and names no input the intent lacks | A command path that leaves a required input unmapped |
| K10 | A workflow that changes an existing record declares `intent.key`, and the key names an input that references an affected record type | A key that names an input of another type |
| B1 | A binding's budget is the measured fuel times the platform's margin, and every run case fits it | A planted component that loops past its budget |

## 6. What the machine works out, and what people answer

| Field | Who decides |
|---|---|
| Carried record types | The machine, from O-4's `carries` and C-1's states |
| `subject` | The machine when an event carries one record. The designer in O-4 when it carries several |
| `version` | The machine: `1` for a new event. A CR that changes an event's `carries` raises it by one |
| `meaning` | The designer, in O-4: one sentence for the fact the event reports |
| `intent.key` | The machine, from the input that identifies the affected record. A ledger law refuses an ambiguous case |
| `budget` | The machine: the most fuel the component used across its run cases, times the margin in the platform's `BUDGET` (ledger question C10-1). Nobody edits it |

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
- The writer lands before any contract changes. It changes the bytes of generated files, but the
  sealed identities stay the same, because construction digests the canonical form, not the YAML
  text. The regression proves it: every genesis and domain identity matches the one before.

## 7. The domains

Collatz goes first, end to end: its ledger and signed CR answer the new questions, it regenerates,
seals and passes its run cases. Code changes as Collatz needs. The other domains follow once Collatz
passes, and the way their signed CRs answer is decided then.

| Domain | How it answers |
|---|---|
| `collatz_conjecture` | First. A new signed CR adds `meaning`. It keeps no record store, so it opens a store that holds only its log |
| `address_book`, `book_library` | Their ledgers answer `meaning` directly |
| `web_mail`, `web_wallet` | Decided after Collatz (section 8, decision 1) |

The budget needs no answer: the machine sets it in every domain.

## 8. Owner decisions

1. **How signed-CR domains answer new questions.** Collatz goes first with a new signed CR, and the
   code changes as it needs. The other signed-CR domains follow the way Collatz proves.
2. **Where the envelope is declared.** In `PLATFORM_EVIDENCE`, the platform's evidence lane, where
   producers and a federation both read it.
3. **Who sets a budget.** The machine: the most fuel measured across the run cases, times the margin
   the platform's `BUDGET` declares. A budget is only as good as the run cases, so the margin and the
   declared `budget_exhausted` outcome cover an input larger than any case.
4. **Collatz's trail.** A store that holds only the log. Every domain then has a trail, and 2b's
   listener reads each one the same way.

## 9. Risks

- **A template that grows a question meets older signed CRs.** `check_cr.py` projects each CR
  through the current template. A CR signed before `meaning` existed would fail the check. The
  template must say since which revision a question applies, and the projection must apply it only
  to later CRs. Settle this in step 2, before any domain regenerates.
- **Every identity reseals.** Step 1 changes platform policy, so the genesis and every domain
  release get new identities. Each signed CR_1 is rebased, and its full ledger projected again
  (`package_to_ledger.py`), as after law K9.
- **The writer's first run rewrites every generated file.** The regression's "regenerates
  unchanged" check reports each one. Commit the new bytes only once every sealed identity matches
  the one before.
- **Parity.** Each new law is a condition in a kind contract, so construction and the Python checker
  read the same rule. Any law that needs code in either reader is a sign to recut it.

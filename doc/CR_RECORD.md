# Take-2 Record

This record is closed. It keeps PGSpec-RI1's decisions as they were made, and RI-2 now holds the
work it describes. New decisions go to `DESIGN.md`. Its paths stay as they were written, and its
ids keep their dash, `D-79`, apart from RI-2's `D79`. Its trail is `CR_TRAIL.jsonl` beside it.
The repositories and tags it names, such as `pgspec-ri1-engine` and `take-1`, are deleted, so this
record and its trail are the whole account.

This record holds take-2's owner decisions, its method log and its open questions. The creation
trail, one JSON line per move, is `TRAIL.jsonl` beside it.

Take-2 has its own id series: decisions `D-n`, method moves `M-n`, open questions `Q-n`. Ids never
change, and nothing is deleted. Every decision carries a label: `decision` when the owner decides,
`accepted default` when the owner accepts the analyst's recommendation, and `popular choice` when the
owner takes what most comparable systems do. Take-2 links to take-1 only through
`HARVEST_FROM_TAKE_1.md`.

---

## 1. Owner decisions

### D-1 · Ground rules

**Decision.** The owner sets three ground rules for take-2:

1. **PGC RI-2 is the test bed.** RI-2 accepts and runs what take-2 produces, for end-to-end
   validation.
2. **The specification drives RI-2, and RI-2 follows.** Take-2 sessions change RI-2 wherever the
   experiment needs it.
   - RI-2's existing domains and platforms keep passing, until a declared change retires one.
   - Every edit in RI-2 follows RI-2's own rules: its `CLAUDE.md`, its dossier process and its
     writing style.
   - RI-2's SOTU records each change.
   - The owner makes every commit there too.
3. **The Open PGC Standard is the only home for a standard.**
   - It lives in `~/protocol-governed-computing-standards/standards`, on branch `v2-draft`.
   - Take-2's standard for domains enters as further changes in that draft, under the standard's
     own `CLAUDE.md`.
   - The owner declares each revision.
   - PGSpec-RI1 holds the method, the tools and the takes, never a standard. It hosts every take in
     its own folders. No take is yet mature enough to be called a reference implementation.

**Label:** `decision`. The analyst's notes in rule 2 are an `accepted default`.
**Date:** 2026-12-02.

### D-2 · Where a document goes

**Decision.**
- `pgspec-ri1-engine` holds what runs, and how it is built: tools, their READMEs and their design
  notes.
- `pgspec-ri1-domains` holds what people write, decide or record, including every document that
  concerns both repositories.
- Test reports are records, so they go to `-domains`.
- `SOTU.md` and the workspace files live at the root of `-domains`.

**Label:** `decision`. **Date:** 2026-12-02.

### D-3 · The workflow is the unit of change

**Decision.**
- **The business defines each workflow.** The business also declares the domain's list of
  workflows.
- **A check may find a gap**, such as a state nobody leaves or an event nobody hears. The gap goes
  back to the business as a question. Neither the analyst nor a machine adds a workflow on its own.
- **Authoring is modular, on both pipelines,** specification and transformation:
  - a platform starts from its Platform Normative Profile;
  - a domain starts from its Domain Normative Profile, and then grows one workflow at a time.

**Label:** `decision`. **Date:** 2026-12-02.

### D-4 · Workflow building blocks, types and lifecycles

**Decision.**

| Code | Name | Means |
|---|---|---|
| IN | Intent | A request an actor makes of the domain |
| EV | Event | A fact the domain announces after a change |
| AC | Actor | Who may make an intent |

**A workflow starts from one trigger:** an intent, an event inside the domain, an event from outside
the domain, or a timer. The trigger list is an `accepted default`.

| Type | Shape | Rule |
|---|---|---|
| **Type-1: simple** | One trigger, one all-or-nothing change, at most one EV, any number of ACs | The only form that is built and run |
| **Type-2: one-to-many** | One workflow owns several INs. An IN may fan out to several EVs. Each has a single parent workflow | The business may author it. The machine expands it into type-1 units before construction. Each unit traces to its parent. The business never sees a unit as a workflow |
| **Type-3: many-to-many** | Many INs and EVs coupled both ways | Refused. It is rewritten as type-2 workflows connected by events |

| Type | Lifecycle |
|---|---|
| Type-1 | drafted, checked, accepted, constructed, active. A later change makes it superseded. It may end retired |
| Type-2 | drafted, checked, accepted, expanded. At expansion, each type-1 unit enters the type-1 lifecycle at constructed. The type-2 grouping remains only as each unit's trace |
| Type-3 | drafted, then refused, then rewritten as type-2 |

**Label:** `decision`. **Date:** 2026-12-02.

**Status:** amended by D-77. A type-1 workflow announces exactly one event.

### D-5 · How workflows connect

**Decision.**
- **Workflows connect to each other through events.** One workflow never calls another.
- **A record's lifecycle is shared across the domain.** Any workflow may move a record along a
  declared transition. A check over the whole domain keeps the transitions consistent on every
  change. The analyst recommended this over a rule that only a record's creator may change it,
  because that rule would force register and decide into one type-2 workflow.
- **After genesis, one transformation adds or changes one workflow.** It may also update the sister
  workflows connected to that workflow by events. The transformation declares those sisters, and
  touches nothing else.

**Label:** `decision`. The shared lifecycle is an `accepted default`. **Date:** 2026-12-02.

### D-6 · The Domain Normative Profile

**Decision.** The name mirrors the Platform Normative Profile: **Domain Normative Profile (DNP)**.

> **A Domain Normative Profile is the record of every decision about a domain that holds across all
> its workflows.** The domain's owner makes these decisions once, before the domain has any
> workflow. The DNP narrows the Platform Normative Profile for its domain, and never widens it.

**Principles:**
1. **Every new domain starts with a DNP.** Nothing about a domain is authored before its DNP.
2. **A new DNP always creates a new domain.** Changing an existing domain's DNP is a revision of
   that DNP, made by a transformation.
3. **The domain grows on its genesis snapshot.** The DNP and the genesis workflow, processed
   together, make that snapshot (D-7).
4. **The unit of transformation is a workflow,** with updates to the sister workflows connected to
   it by events (D-5).

**What a DNP holds:**
- identity and purpose, in business words;
- terms, the vocabulary every workflow uses;
- authority claim;
- actors and how each is identified;
- reach and hosting;
- dependencies, on other domains and on outside events;
- records and privacy;
- whether any workflow needs time;
- seeds, the records and policy values that exist before the first workflow runs;
- change governance;
- the intended list of workflows, with genesis first. Each workflow transformation updates the list.

**Actors are a kind like any other.** The DNP declares the actors genesis needs. A later workflow
may add a new class of user it needs. It declares that actor, and how the platform identifies it,
in the same transformation.

**A DNP does not hold** workflow steps, inputs, guards or refusals; records and lifecycles that a
workflow brings; or rules of a single workflow.

**Processing a DNP produces:**
1. **A completeness check.** Every question has an explicit answer, and a blank is refused. Every
   term is defined once.
2. **A hosting-fit report.** It compares what the domain needs with what each platform profile
   offers.
3. **RI-2's domain-policy artifacts:**
   - the domain profile;
   - a constitution of the rules that apply domain-wide;
   - the actors and the seeds;
   - default bindings for how the domain is reached.
4. **A genesis workflow card,** with the actors, terms and seeds already filled in.
5. **Nothing runnable on its own.** The first snapshot needs the genesis workflow as well.

**Label:** `decision`. Seeds in the DNP and the list of workflows in the DNP are an
`accepted default`. **Date:** 2026-12-02.

### D-7 · Genesis

**Decision.**
- **A domain's genesis is its DNP and its genesis workflow, processed together.** Construction
  builds the domain's genesis snapshot, `<domain>.0`.
- **The genesis workflow is always type-1:**
  - its trigger is an intent, or an event from outside the domain;
  - it creates the domain's root record (amended by D-78: it brings what its dependents need);
  - it announces exactly one EV, which anchors the domain. Every later workflow connects to that
    event, directly or through other events.
- **Changing the genesis workflow revises the domain's genesis.** It is not an ordinary workflow
  change.
- **The word "genesis" stays.** Today the Open PGC Standard says a domain never claims genesis. The
  v2 draft must therefore name domain genesis, as distinct from platform genesis.

**Label:** `decision`. **Date:** 2026-12-02.

### D-8 · The test case: `web_wallet`

**Decision.**
- **Take-2 redesigns the crypto wallet from the ground up as a new domain, `web_wallet`.** It is a
  pure web application.
- **The same name is used in RI-2 and in `pgspec-ri1-domains/take_2/web_wallet/`.**
- **RI-2's `crypto_wallet` stays as the baseline.** Its 30 run cases are replayed against
  `web_wallet`. A declared change retires it once `web_wallet` passes them.
- **Genesis is modeled first,** from specification through to RI-2, before any other workflow.

**Label:** `decision`. **Date:** 2026-12-02.

### D-9 · The business input

**Decision.**
- **A domain's business input is a problem statement in business language.** It is written for two
  audiences, the end user and the business analyst.
- **Both audiences agree its terms as peers.** A forward-deployed business architect, who plays both
  roles, writes it.
- **The DNP's purpose and terms agree with it.**

**Label:** `decision`. **Date:** 2026-12-02.

### D-10 · The problem statement has its own template

**Decision.**
- **Every domain's problem statement is a document of its own.** It is written from
  `take_2/PROBLEM_STATEMENT_TEMPLATE.md`.
- **The template is domain-neutral.** Its sections feed the DNP, the list of workflows and the
  genesis workflow's card.
- **A blank answer is refused.** "Not decided yet", with who will decide, is a valid answer, and
  becomes an open question.
- **The owner writes each instance.** The analyst asks the questions, and catches the answer that
  sounds right and fails later.

This answers Q-1.

**Label:** `accepted default`. The owner asked for a template and an instance, which matches Q-1's
proposed default. **Date:** 2026-12-02.

**Status:** superseded in part by D-12. The problem statement stays a document of its own, written
by the business and reviewed by the analyst. Its template is now `CR_PROBLEM_STATEMENT_TEMPLATE.md`.

### D-11 · Changes are numbered, and each workflow has its own brief

**Decision.**
- **Every change to a domain is numbered `CR_<n>`,** as RI-2 numbers them.
  - **`CR_0` is the genesis change.** Its input is the problem statement and the genesis
    workflow's brief. It produces the DNP and the genesis workflow, which together make the genesis
    snapshot.
  - **Each later change, `CR_1` onwards, brings one workflow.** Its input is that workflow's brief,
    and any revision of the problem statement. It may update the sister workflows connected by
    events (D-5).
- **The problem statement describes the whole domain, and lives as long as the domain.** Changes
  revise it, and never replace it. So it carries no change number.
- **Each workflow is described in a brief of its own,** written from
  `take_2/WORKFLOW_BRIEF_TEMPLATE.md`. The problem statement template no longer describes a
  workflow in full. Its list of workflows names the change that brings each one.
- **Instances are named:**
  - `take_2/<domain>/<DOMAIN>_PROBLEM_STATEMENT.md`;
  - `take_2/<domain>/CR_<n>_<WORKFLOW_NAME>_BRIEF.md`.

**Label:** `decision`. The owner proposed calling the first change `CR_0`. The analyst proposed
the split, and the owner agreed. **Date:** 2026-12-02.

**Status:** superseded in part by D-12. The `CR_<n>` numbering stands. The split into a problem
statement and a workflow brief, and the instance names, are replaced.

### D-12 · One problem statement per change, as questions and answers

**Decision.**
- **Each change has one problem statement,** written as plain questions and answers from
  `take_2/CR_PROBLEM_STATEMENT_TEMPLATE.md`. The owner's `web_wallet` sample set its form.
  - `CR_0` answers every question. It describes the domain and its genesis workflow.
  - `CR_1` onwards skips the questions marked `[CR_0 only]`. It describes one workflow, and may
    revise earlier answers.
- **Each statement is Markdown,** and holds only the current answers. Anything not decided yet goes
  in its Q9 table, with the current answer, who decides and by when.
- **The business answers ten questions in plain words.** The analyst proposes everything the form
  does not ask, such as hosting, time limits, day-one lists and change approval, for the business to
  confirm.
- **The analyst reviews the answers with the business,** and edits the statement once they agree.
  The statement keeps no review notes and no marks. Git keeps its history.
- **A domain's documents follow RI-2's layout.** Each problem statement is
  `take_2/<domain>/dossiers/cr_<n>_problem_statement.md`.
- **`PROBLEM_STATEMENT_TEMPLATE.md` and `WORKFLOW_BRIEF_TEMPLATE.md` are retired.** They stay in
  place, each with a status line.

**Label:** `decision`. The owner found both templates unfriendly, wrote the sample, and asked for a
template built from it. **Date:** 2026-12-02.


**Status:** D-22 deleted the two retired templates. Git keeps them, in the history before the commit
that follows D-22.
### D-13 · The blind review of `CR_0` is accepted

**Decision.** The owner accepts the analyst's blind review of the `CR_0` problem statement and
domain model, in full. The statement now:
- separates the account's identity from its content: an account address identifies the account, a
  handle tells apart users with the same names, and the registered email address keeps accounts
  apart;
- says that login needs nothing stored on the account;
- releases a registered email address that its user does not confirm within the confirmation
  period;
- says how an account ends: it closes and is never removed, and forgetting a person erases the
  personal details;
- makes every account personal, and requires every later item to have a value for existing
  accounts;
- makes the last name optional, removes the four-digit limit, and moves limits and wording into a
  table of values;
- keeps the channel out of the rules;
- answers the DNP's reach, actors, dependencies, time, seeds and list of workflows;
- fixes the meaning of "active", the order of the statuses, and the examples.

The model's B-1, B-2 and B-5 are settled as proposed. Seven items wait in the statement's Q9, each
with a current answer.

**Label:** `accepted default`. **Date:** 2026-12-02.

**Status:** superseded in part by D-15. The last name is required again, and the seven Q9 items are
answered.

### D-14 · The account address follows Ethereum

**Decision.** The account's identity follows a model that already works: Ethereum's address. The
system hashes a random value made at registration and keeps the last 40 hex digits, with `0x` in
front and a mixed-case check. The address carries no personal details. The registered email address
is kept apart by a hash made with a secret that only the service holds.

This replaces the registration key as the account's identity (M-8). The key's purpose, telling apart
users with the same names, passes to the handle.

**Label:** `decision`. The owner chose Ethereum's model, and the analyst worked out its details as an
`accepted default`. **Date:** 2026-12-02.


**Status:** superseded in part by D-20 (PF-10). The address is the keyed hash of the identifier the
store assigns, not of a random value, so a replay gives the same address.
### D-15 · `CR_0` closes: names, the Q9 answers and the model's buy-off

**Decision.**
- **The last name is required.** A person with only one name enters it as the last name, and leaves
  the first name empty, as passports do under ICAO 9303. The first name is required otherwise.
- **The account keeps an optional middle name or initial,** for audit and regulation. It stays out
  of the handle.
- **The seven items in the statement's Q9 take the analyst's answers:** no other fields in `CR_0`;
  a confirmation period of 7 days; one system UID per person; KYC inside the domain, which may call
  an outside checking service; the business holds the wallet's keys; login by a one-time link to
  the current email address; personal details kept 5 years after an account closes. The statement
  leaves no question open.
- **The model's B-1 to B-7 are settled as proposed.** B-3 now reads: the system UID identifies the
  person, in a record of its own.
- **The `CR_0` problem statement and domain model are final.**

**Label:** `decision` for the required last name and the middle name. `accepted default` for the
one-name rule, the Q9 answers and B-1 to B-7. The owner asked for the analyst's reasons before
making the last name required, and chose the one-name rule. **Date:** 2026-12-02.

### D-16 · What PGSpec-RI1 delivers for each change

**Decision.** For each change, PGSpec-RI1 turns one input into three outputs.

| # | Deliverable | Made by | Normative? | Form | Read by |
| --- | --- | --- | --- | --- | --- |
| (a) | **Problem statement** | The business, reviewed with the analyst | No | Markdown, questions and answers (D-12) | The analyst and the machine |
| (b) | **Readable specification** | Drawn from (c) | Yes, as a view of (c) | Markdown and Mermaid | People |
| (c) | **Specification ledger** | Drafted by the machine, accepted by the owner | Yes. The only normative source | YAML, in RI-2's ledger subset | The tools that draw (b), check, and project (d) |
| (d) | **CR ledger** | Projected from (c) | Yes, as a projection of (c) | RI-2's domain ledger format | RI-2, for checks and artifact generation |

**The specification ledger is the only normative source.**
- Tools draw the readable specification, its diagrams and its run cases from it. Nobody edits a drawn
  document by hand.
- It holds one DNP ledger and one ledger for each workflow.
- Each change only adds entries. An entry is never deleted; a status retires it. The extension test
  shows that each change only adds.
- Each entry carries its id, its kind, its value, the change that added it, its status, its trace
  to an answer in the problem statement, its label, and a digest. The digest is the SHA-256 of the
  value's canonical JSON, as RI-2 makes it.
- A check compares the specification ledger with the problem statement in both directions. Every
  entry traces to an answer, and every answer reaches an entry.

**The readable specification holds:** the DNP, or its revision; the ER diagram; the stage diagram;
the rules by kind, about a record, about a transition, and about time; the workflow card; the run
cases drawn from the examples; and the trace to the problem statement.

**The CR ledger feeds RI-2, as RI-2's domains are fed today.**
- A PGSpec-RI1 tool projects it from the accepted specification ledger, and reads nothing else.
- `CR_0` projects to `CR_0_FULL_DOMAIN_LEDGER_<DOMAIN>.md` and `DOMAIN_DECISIONS_<DOMAIN>.md`.
- Each later change projects to `CR_<n>_DIFF_<DOMAIN>.md`, which RI-2's `ledger.py apply` merges into
  the next full ledger.
- RI-2's `ledger.py check` passes on every projection. RI-2 then generates its artifacts from the CR
  ledger.
- RI-2 has one ledger for each domain today. The projection targets that form until a declared RI-2
  change splits it into a DNP ledger and one ledger for each workflow.

**Label:** `decision` for the input, the three outputs and the CR ledger's role. `accepted default` for the
specification ledger as the only source, the projection as a PGSpec-RI1 tool, and the entry's
contents. **Date:** 2026-12-03.

**Status:** superseded in part by D-17. The readable specification (b) and the specification ledger
(c) merge into one artifact, the specification package. The name "specification ledger" retires.
The CR ledger stands, as the RI-2 ledger.

### D-17 · The specification package is the baseline, and each change gives a full package

**Decision.** The goal: from a problem statement that is not normative, PGSpec-RI1 makes a normative
specification package that people can read. The owner agrees it as the baseline design. The
package drives RI-2's ledger deterministically.

**The work splits in two.** Judgment turns the problem statement into the agreed package.
Determinism turns the package into RI-2's ledger, with no judgment in that step.

**The deliverables, for each change:**

| # | Deliverable | Made by | Normative? | Shape across changes |
| --- | --- | --- | --- | --- |
| 1 | **Problem statement** | The business, reviewed with the analyst | No | Additive. Each change adds to the statements before it |
| 2 | **Specification package**, the baseline design | Drafted by the analyst and the machine, accepted by the owner | Yes. The only source | Full. Each change gives a complete package |
| 3 | **Check report** | The machine | No. It is the evidence for acceptance | One for each change |
| 4 | **RI-2 ledger** | The machine, deterministically, from the package | Yes, as a projection of the package | `CR_0_FULL_DOMAIN_LEDGER_<DOMAIN>.md`, then `CR_<n>_DIFF_<DOMAIN>.md` for each change |

- **"Ledger" means RI-2's ledger only.** Take-2's normative artifact is the specification package.
- **The check report shows** that every element traces to an answer in the problem statement and
  every answer reaches an element; that the state-by-event check over the whole domain finds no gap;
  that every default carries a label; and that the extension test passes. The owner accepts the
  package together with its check report.

**The parts of the specification package:**

| # | Part | Holds | Human view |
| --- | --- | --- | --- |
| P1 | Domain Normative Profile | Purpose, scope, authority, reach, actors and how each is identified, dependencies, privacy and retention, change governance | Prose |
| P2 | Glossary | Each term once, with the record, stage or rule it means | Table |
| P3 | Information model | Records and links. Each field's type, and whether it is required, changes, identifies, is unique, or may be erased | Mermaid ER diagram for each subject area |
| P4 | Lifecycles | For each record: stages, the initial stage, and transitions with their trigger and guard | Mermaid state diagram for each record |
| P5 | Event catalog | Each event, what it carries, who announces it and who hears it | The domain map: workflows connected by events |
| P6 | Workflow cards | One for each workflow: type, trigger, actors, inputs and checks, guards, refusals and their outcomes, effects, what is saved together, the event announced, sister workflows | Prose, with a sequence diagram where it helps |
| P7 | Rules | Each rule's id, kind (record, transition, time or domain-wide), plain sentence, CEL expression, and the refusal it causes | Table by kind |
| P8 | Values and decision tables | Settings, and policy tables kept apart from behavior | Tables |
| P9 | Run cases | Given, when, then, drawn from the examples. Each names the change it arrived in | Tables |
| P10 | Decision register and trace | Each element's source answer, label and owner decision. Produced from the other parts | Trace table |

**The package's format:**
- Markdown text, with each normative element in a fenced YAML block, in RI-2's ledger subset. The
  package is readable and parseable at once, and one standard-library reader serves both projects.
- Each element has a stable, typed id in its heading. Ids never change. Elements refer to each other
  by id, never by copy.
- Files follow subjects: the DNP, one file for each group of records, one file for each workflow.
- Diagrams are views drawn from the blocks, and nobody edits them by hand. They stay small: one for
  each subject area or record. The domain map is the entry point.
- Rules carry a plain sentence for people and a CEL expression for the machine.

**Each change gives a full package, and the machine computes RI-2's diff.** RI-2's build takes a diff,
and `ledger.py apply` writes the full ledger from it. Four conditions keep RI-2's process unchanged:
1. **Projection is canonical.** The same package always gives the same bytes. An unchanged element
   never appears in a diff.
2. **The diff is computed** by comparing digests, question by question, with RI-2's `CR_<n-1>_FULL`.
   It holds each changed question whole, in RI-2's format, with its log entries. Their origins come
   from the package's labels.
3. **The round trip must match.** `ledger.py apply` on `CR_<n-1>_FULL` and the computed diff gives
   exactly the projected full ledger. A mismatch stops the projection, and nothing reaches RI-2.
4. **Additivity is checked on the packages.** The machine compares the new package with the one
   before it, element by element. Adding is free. Changing or retiring an element needs a revised
   answer in the change's problem statement. Any other change goes back to the business as a
   question.

RI-2's restatement of a full ledger as a new `CR_0` breaks the release chain. Take-2 keeps it for
emergencies only.

**Label:** `decision` for the goal, the full package for each change, and the four deliverables.
`accepted default` for the ten parts, the format, and the four conditions. **Date:** 2026-12-03.

### D-18 · The registered email address is the email address the account was registered with

**Decision.** For better security:
- **A user registers with their current email address only.** That address also becomes the
  account's registered email address. The form no longer asks for a separate registered email
  address.
- **The registered email address never changes.** The system remembers it for ever, to keep accounts
  apart. The user need not remember it, or keep it working. Its provider may go out of business.
- **A user may change their current email address once the account is verified,** in a later change.
  The login link always goes to the current email address.
- **No two accounts use the same email address.** The system refuses a new email address that
  matches any account's registered email address or current email address, at registration and on a
  later change. Every login link reaches exactly one account.

The `CR_0` problem statement and domain model follow, with two new examples in Q10. The model leaves
the RI-2 form of the rule across both fields to package design (P3, P7).

**Label:** `decision` for the registration address and the registered email address that never
changes. `accepted default` for changes once verified and the rule across both fields: the owner
chose the analyst's recommended options. **Date:** 2026-12-03.


**Status:** D-20 (PF-11) gives the rule its form: an email claim record, identified by the address's
fingerprint, holds every email address in use.
### D-19 · Every domain keeps an activity trail from genesis, through a capability side effect

**Decision.** The owner proposed that genesis declare the need to persist the domain's activity and
its events, through a `DBCS` (capability side effect), the kind that a `DBCC` (capability contract)
calls. The analyst found the pattern in RI-2: P-5 of RI-2's domain ledger seeds a `DBCS`, and
`book_library` keeps a catalog trail with it.

- **D-4 gains no new building block.** IN, EV and AC stay. A `DBCS` is an RI-2 kind that each
  domain already owns.
- **Every domain keeps one append-only activity trail from genesis.** A `DBCS` that each workflow's
  capability contract calls writes one entry for each request, admitted or refused, in the same
  all-or-nothing save as the request's record changes. Nobody changes or removes an entry.
- **An entry holds:** its position, which orders the trail; the time, recorded by the platform as an
  observation, so replay stays deterministic; the intent; the outcome or status; the identifiers it
  touched; and the events announced. It holds no personal details.
- **The event ledger is the trail's entries that announce an event.** It is not a second store. A
  later workflow reads them in order of position.
- **No duplication with the platform.** The platform's execution record keeps the evidence of each
  run: the rules, the path and the input digests. The trail keeps the business facts, and does not
  repeat the evidence. A `dmesg`-like activity log is a view of the trail.
- **The DNP gains an evidence section:** the identifiers allowed in the trail and in evidence, how
  long each is kept, and who reads the trail.
- **Two RI-2 changes, under D-1:** chain the execution records of each domain, so none can be
  removed unseen; and key the input digests, so no one can test a guessed personal value against
  them.

For `web_wallet`, the `CR_0` statement (Q6, terms, Q10) and the model (a third record,
`ACTIVITY_TRAIL`) follow.

**Label:** `decision` for the trail declared in genesis through a `DBCS`. `accepted default` for one
trail serving as the event ledger, the entry's contents, the DNP's evidence section and the two RI-2
changes. **Date:** 2026-12-03.


**Status:** superseded in part by D-20 (PF-9). The activity trail's RI-2 form is the C-5 request
record, not a record type of its own.
### D-20 · The specification package format is accepted

**Decision.** The owner accepts `SPEC_PACKAGE_FORMAT.md` and its batch, PF-1 to PF-13. This answers
Q-5.
- **The format:** one block for each normative element (PF-1); its heading and fact line (PF-2);
  the two-letter kind prefixes (PF-3); one full package folder for each change, with files by
  subject (PF-4); the projection by question, with package-only blocks marked `feeds none` (PF-5);
  the decision log and the new label `platform constraint` (PF-6); drawn views, committed and checked
  byte for byte (PF-7); no open item in an accepted package (PF-8).
- **Applied to `web_wallet` `CR_0`:**
  - the activity trail's RI-2 form is the C-5 request record (PF-9);
  - the account address is the keyed hash of the identifier the store assigns (PF-10);
  - an email claim record, identified by the fingerprint, holds every email address in use (PF-11).
  The statement (Q6, Q10) and the model follow.
- **One RI-2 platform capability, keyed hashing with the service's secret,** serves PF-10, PF-11 and
  D-19's keyed input digests (PF-12). It is made under D-1.
- **Time rules and event triggers stay package-only** until RI-2 asks for them (PF-13).
- **PF-7 changes a workspace rule.** Produced files stay out of git, except a package's views, which
  are committed and checked. The workspace `CLAUDE.md` follows.

**Label:** `accepted default`. **Date:** 2026-12-03.


**Status:** D-23 changes PF-4's layout: each change has its own folder, `dossiers/cr_<n>/`, and its
package sits in `dossiers/cr_<n>/package/`.
### D-21 · Existing domains keep their form; genesis services are additive

**Decision.** This answers Q-6.
- **Genesis services are a package concept.** They project into RI-2's existing questions, so RI-2
  receives an ordinary ledger.
- **Existing RI-2 domains need no change, and keep passing** (D-1). Nothing slims them.
- **A domain adopts genesis by a declared change,** when its owner chooses.
- **New platform capabilities are additive:** keyed hashing, event dispatch and timers. A domain that
  never calls them runs as before.

**Label:** `accepted default`. **Date:** 2026-12-03.

### D-22 · The retired templates are deleted

**Decision.** The owner deleted `PROBLEM_STATEMENT_TEMPLATE.md` and `WORKFLOW_BRIEF_TEMPLATE.md`,
which D-12 retired. They held only history. Git keeps them. The take's rule that nothing is deleted
gives way here, by the owner's explicit instruction, because a retired template has no reader. The
records that cite the two files, D-10 to D-12 and M-4 to M-6, stay as written.
`CR_PROBLEM_STATEMENT_TEMPLATE.md` is current, and stays.

**Label:** `decision`. **Date:** 2026-12-03.

### D-23 · Each change has its own folder

**Decision.** The owner asked for a dedicated folder for each change, so that many changes stay
organized. Each change of a domain keeps everything it brings in `take_2/<domain>/dossiers/cr_<n>/`:

- `problem_statement.md`, the business's input;
- `package/`, the full specification package (D-17, D-20);
- any working model the analyst draws before the package exists.

The `cr_<n>_` prefix leaves the file names, because the folder carries it. `web_wallet`'s `CR_0` files
moved there. This changes D-12's instance path and PF-4's layout.

**Label:** `decision`. The analyst proposed dropping the prefix, as an `accepted default`.
**Date:** 2026-12-03.

### D-24 · The project tool's refinements to the format

**Decision.** This answers Q-7.
- **One item, one origin.** A merged item, such as a record's RC and LC blocks, takes the label with
  the most owner involvement: `decision`, then `accepted default` or `popular choice`, then
  `platform constraint`. Its log entry names each block with its own label.
- **`designer_said` names, and does not quote.** It names the package blocks and the problem
  statement answers they trace to.
- **A record's only stage in `CR_0` is final.** A later transition out of it makes it non-final, and
  counts as an addition in the extension test.

`SPEC_PACKAGE_FORMAT.md` §4 and §7 follow.

**Label:** `accepted default`. **Date:** 2026-12-03.

### D-25 · The limit on bulk registrations is a platform service

**Decision.** This answers Q-8. Limiting registrations made by machine or in bulk is a platform
service, not a domain rule. DN-10 requests it, and projects it to RI-2's P-4 as a request to the
platform lanes. `CR_0` defines no mechanism. The platform's profile decides it.

**Label:** `accepted default`. **Date:** 2026-12-03.

### D-26 · Governed values and operational settings

**Decision.** This answers Q-9.
- **Governed values,** in the package's P8, are business policy, such as the name length, the
  confirmation period and the retention period. A change of value is a change request through the
  pipeline. The projection gives a diff that touches only the rules that hold the value, and RI-2's
  build rebuilds only the artifacts that changed.
- **Operational settings** belong to the platform, such as the service's secret, rate limits and
  bindings. An administrator changes them without a domain change request. A package holds none.
- **Later, rules read governed values from an O-3 table,** so a change of value is a one-row diff.

**Label:** `accepted default`. **Date:** 2026-12-03.

### D-27 · Two tools narrow the judgment in drafting

**Decision.** This answers Q-10. Drafting a package from a problem statement is the one step that
needs judgment. Two tools narrow it:
- **A scaffold tool** writes, deterministically, the blocks the statement's own tables fix: a TM
  block for each Q6 term, an RN block for each Q10 example, the card's inputs from the Q4 field
  table, its statuses from the Q4 status table, and the names from Q8. The analyst adds only what
  needs judgment, each block with its label.
- **A blind re-draft and a compare tool.** A fresh worker drafts from the same statement. The compare
  tool scores the two packages block by block, and on the run cases' outcomes. It measures how
  worker-neutral drafting is. A blind re-draft of `CR_0` runs before `CR_1`.

**Label:** `accepted default`. **Date:** 2026-12-03.

### D-28 · The `web_wallet` `CR_0` specification package is accepted

**Decision.** The owner accepts `web_wallet`'s `CR_0` specification package as the baseline design of
its genesis, with its check report.
- **What is accepted:** `web_wallet/dossiers/cr_0/package/`, 71 blocks, as committed at `b9152a4`.
  Its package digest is `a67fcf04bfb8b488f0233998c2774d6ac23d531f21387a6a94c58aa545d26b9f`.
- **The evidence:** `check.py` reports 0 problems and 2 notices: no workflow hears EV-1 yet, and
  RN-12 runs from `CR_1`. The projection passes RI-2's ledger check with every kind contract and the
  ledger laws, with 0 findings. The committed views match what `draw.py` draws.
- **From now on the package changes only by a change.** `CR_1` starts from a copy of it, and the
  extension test compares the two.
- **RI-2 must offer what `PACKAGE.md` lists** before it builds the package: keyed hashing and a
  service-assigned identifier in the account address's form, and three behaviours to verify.

**Label:** `decision`. **Date:** 2026-12-03.


**Status:** superseded by D-31, which accepts the package as revised under D-29.
### D-29 · While in development, `CR_0` stays open

**Decision.** Until RI-2 first builds `web_wallet`'s genesis snapshot, a fix to `CR_0` goes into
`CR_0` itself, not into `CR_1`. Each revision is checked again, and the owner accepts it again. Block
ids never change, and a retired id is never reused. After the first RI-2 build, D-28's rule holds:
the package changes only by a change. Nothing from `CR_0` has reached RI-2: RI-2 holds no
`web_wallet` domain and no snapshot, and the projection lives only in `carry/`, which git ignores.
The record keeps every step; git keeps every earlier version.

This answers Q-12, and settles what was deferred:
- **The terms take the statement's words.** TM-1 to TM-10 and TM-12 to TM-16 now hold Q6's
  meanings word for word. TM-11 and TM-17 to TM-20 are the analyst's, and carry `accepted default`.
- **RN-12 is retired.** Its example, a released address registering again, needs KYC's stages, so
  the owner moved it out of the statement's Q10. Q9 now lists it as out of scope, brought by KYC in
  `CR_1`. Its rules stay, as RU-7 and RU-8. The id RN-12 is not reused.
- **The superseded working model is deleted:** `domain_model.md` and `model/`. Git keeps them.
- **`SPEC_PACKAGE_FORMAT.md` §8 and §9 point to the reference package,** in place of the first sketch.
- **`CR_PROBLEM_STATEMENT_TEMPLATE.md` follows the final statement:** the values table, how a record
  ends, the activity trail, the intended workflows, the Q8 table the scaffold reads, and examples
  that work with their own change.

**Label:** `decision`. The owner chose to move RN-12's example out of `CR_0`, option (a).
**Date:** 2026-12-03.

### D-30 · The specification package is the domain's source

**Decision.** From the development side, the specification package is the source of every normative
artifact of a domain, as source code is for a program.
- **The package is the first artifact that holds the domain's whole policy and behavior,** and its
  evidence policy: what the activity trail and the platform's evidence may name, and for how long.
  It is configuration-managed as source code is: in git, by change, reviewed and accepted.
- **Everything below it is built from it.** The RI-2 ledger, the domain artifacts and the snapshot
  are normative only because they are derived from the package exactly, by checked, deterministic
  steps. Nobody edits them. A fix goes into the package and flows down.
- **Everything above it is the business's input,** in the business's words. The problem statement
  is not the source of any artifact. It stays the input the package must answer: the check refuses a
  package that leaves an answer unreached or adds a block that traces to none.
- **Three things are each held in one place:** the business's intent in the problem statement; the
  design in the package; and, at run time, what executes in the admitted snapshot and what happened
  in the evidence.
- **The word "authority" stays reserved** for PGC's authority claim, a domain's claim over its
  records (B-2). Take-2's documents call the package the domain's **source**, and say that it
  **governs** the design.

**Label:** `decision`. The word choice is an `accepted default`. **Date:** 2026-12-03.

**Status:** superseded by D-58, which makes the problem statement's tables the domain's source.

### D-31 · The revised `web_wallet` `CR_0` package is accepted

**Decision.** The owner accepts the `CR_0` package as revised under D-29, with its check report.
- **What is accepted:** `web_wallet/dossiers/cr_0/package/`, 70 blocks, as committed at `30dd0ec`.
  Its package digest is `ef4e6c365335f0a786cd9d884a0de6a8aeffca5b75b05c6ef25db4dae9696365`.
- **The evidence:** `check.py` reports 0 problems and 1 notice: no workflow hears EV-1 yet, which
  genesis expects. The projection passes RI-2's ledger check, with every kind contract and the ledger
  laws, with 0 findings and 55 decision log entries. The committed views match what `draw.py` draws.
- **D-29 still holds:** `CR_0` stays open to fixes until RI-2 first builds the genesis snapshot.
  Each fix is accepted again.

This acceptance replaces D-28's, whose package it revises.

**Label:** `decision`. **Date:** 2026-12-03.

**Status:** superseded by D-34, which accepts the package as revised for D-33.

### D-32 · The blind re-draft of `CR_0` runs as Q-13 proposes

**Decision.** This answers Q-13. A fresh subagent, which the owner authorized, drafts `web_wallet`'s
`CR_0` package blind, in a scratch folder that holds only:
- the `CR_0` problem statement and the template;
- `SPEC_PACKAGE_FORMAT.md` §1 to §7. Its status note is replaced, and §7's one example that came from
  the accepted package is replaced with a general one;
- the scaffold's draft: 34 blocks, with 43 fields left as `~`;
- the tools `scaffold.py`, `project.py`, `check.py` and `draw.py`.

It may read RI-2, read-only, as any analyst would. It is told not to read this workspace's
repositories, record, trail or SOTU, and not to run git there. Its package must pass `check.py` with
0 problems. `compare.py` then scores it against the accepted package (D-31). The isolation rests on
the instruction, and the worker reports what it read.

**Label:** `accepted default`. **Date:** 2026-12-03.

### D-33 · The fixes from the blind re-draft

**Decision.** This answers Q-15. The owner accepts all nine fixes, and they are applied:
- **(a) A workflow's success outcome takes its event's name.** `CR_0`'s `registered` becomes `new
  user registered`. `check.py` enforces it, and the scaffold writes it.
- **(b) A DN block records a decision; an RU block states a condition,** with `holds`. `check.py`
  refuses a rule with no condition.
- **(c) A field that is erased is optional on its record.** `check.py` refuses a required field that
  is erased. It catches four such fields in the blind draft.
- **(d) `CR_0` keeps issued handles, not handle series.** Each handle given is kept as its keyed
  hash, with no name, so forgetting a person leaves no names behind. RC-3 and LC-3 change; TM-21 is
  new.
- **(e) `CR_0` takes the blind draft's five extra run cases,** as RN-13 to RN-17. RN-12 stays retired.
- **(f) The template asks how entries are kept and compared, and how a handle treats spaces inside a
  name and other scripts.** The `web_wallet` statement answers in Q4: entries are kept as typed, and
  compared ignoring spaces at either end and letter case; an entry of spaces only counts as left
  out; each run of spaces inside a name becomes one hyphen in the handle. RN-18 shows it.
- **(g) `compare.py` scores behavior apart from free wording.**
- **(h) The analyst's own words take `accepted default`,** even for a word the business uses.
- **(i) `SPEC_PACKAGE_SCHEMA.md` carries each block kind's allowed fields and values, the rule
  language and the laws,** drawn from RI-2 by the new tool `schema.py`. An analyst reads it, never
  RI-2. It is committed, an exception the workspace rules now name.

`SPEC_PACKAGE_FORMAT.md` §2 states (a), (b), (c), (h) and (i) as its rules of form. `CR_0` is revised
under D-29, and waits to be accepted again.

**Label:** `accepted default`. The statement's answers in (f) are the analyst's proposals, which the
owner accepted with the batch. **Date:** 2026-12-03.

### D-34 · The `CR_0` package revised for D-33 is accepted

**Decision.** The owner accepts `web_wallet`'s `CR_0` package as revised under D-29 for D-33, with
its check report.
- **What is accepted:** `web_wallet/dossiers/cr_0/package/`, 77 blocks, as committed at `76a4560`.
  Its package digest is `2dbf346561ef915a96a289b0577ec3442adc4d9e378236dd2e9491e688d06539`.
- **The evidence:** `check.py` reports 0 problems and 1 notice: no workflow hears EV-1 yet, which
  genesis expects. The projection passes RI-2's ledger check, with every kind contract and the ledger
  laws, with 0 findings and 62 decision log entries. The committed views match what `draw.py` draws.
- **D-29 still holds:** `CR_0` stays open to fixes until RI-2 first builds the genesis snapshot.

This acceptance replaces D-31's.

**Label:** `decision`. **Date:** 2026-12-03.

**Status:** superseded by D-37, which accepts the package as revised for D-36.

### D-35 · The second blind re-draft of `CR_0` runs with RI-2 off-limits

**Decision.** The owner asks for a second blind re-draft, to measure whether D-33 raised agreement. It
runs as D-32 did, with two changes:
- **The worker never reads RI-2.** It reads `SPEC_PACKAGE_SCHEMA.md` in its place, and passes RI-2's
  path only to the tools. This tests fix (i).
- **The worker starts from the revised statement, template and format.** The format keeps §1 to §7,
  with its status note and §7's one example from the accepted package replaced, as in D-32. Its
  rules of form (D-33) stay, since every analyst now writes by them.

The scaffold's draft holds 34 blocks, with 43 fields left as `~`. `compare.py` then scores the new
draft against the accepted package (D-34) and against the first blind draft.

**Label:** `accepted default`. **Date:** 2026-12-03.

### D-36 · The fixes from the second blind re-draft

**Decision.** This answers Q-16. The owner accepts all eight fixes, and they are applied:
- **(a) `SPEC_PACKAGE_SCHEMA.md` states what the worker learned by trial.** `schema.py` draws every
  closed value list from the kind contracts, with how a package spells each, and states how RI-2
  reads the answers: names that must be terms, identity, what a rule reads, the order of the checks,
  what a refusal is called, computations, changes an operation makes, time, and matching forms. Each
  fact names its RI-2 source by digest.
- **(b) A refusal is named `refused`, or `refused, …`.** The analyst found this is RI-2's own rule:
  its case generator expects `refused` for a request a rule stops, and counts an outcome as a
  failure only when its name starts with `refused`. `check.py` enforces it, and the scaffold writes
  `refused`.
- **(c) `CR_0` renames RC-2 `email claim` to `email fingerprint`,** with its identity field
  `fingerprint`. LC-2, LK-1, WF-1, CP-2, RU-6 and the run cases follow. TM-11 is retired, and its id
  is not reused.
- **(d) The statement's Q6 says the registered email address stays taken for ever,** through its
  email fingerprint, even after the person is forgotten.
- **(e) An example that needs a later change stays in Q10, and names that change under Runs in.**
  Its run case is package-only, with `runs_from`. The template, the scaffold and `check.py` follow.
  `CR_0`'s RN-5 and RN-6 become package-only.
- **(f) The template asks which characters an entry may hold, and whether it may hold a space.** The
  statement answers: a name may hold any character, and an email address has no space inside it.
- **(g) `check.py` reports why RI-2's ledger check stopped,** with its error output.
- **(h) `compare.py` pairs names apart from behavior,** and reports the names it paired.

`SPEC_PACKAGE_FORMAT.md` §2 states (b) and (e) as rules of form. `CR_0` is revised under D-29, and
waits to be accepted again.

**Label:** `accepted default`. **Date:** 2026-12-03.

### D-37 · The `CR_0` package revised for D-36 is accepted

**Decision.** The owner accepts `web_wallet`'s `CR_0` package as revised under D-29 for D-36, with
its check report.
- **What is accepted:** `web_wallet/dossiers/cr_0/package/`, 76 blocks, as committed at `78fdd44`.
  Its package digest is `a0bf55bdef63a820b14215aab59fd1290c80f6219b1f2c789f34d8121fa72770`.
- **The evidence:** `check.py` reports 0 problems and 3 notices: no workflow hears EV-1 yet, and
  RN-5 and RN-6 run in a later change. RI-2's ledger check gives 0 findings, with every kind
  contract and the ledger laws, and 59 decision log entries. The committed views match what
  `draw.py` draws.
- **D-29 still holds:** `CR_0` stays open to fixes until RI-2 first builds the genesis snapshot.

This acceptance replaces D-34's.

**Label:** `decision`. **Date:** 2026-12-03.

**Status:** superseded by D-41, which accepts the package as revised for D-39.

### D-38 · The third blind re-draft of `CR_0` runs as D-35 did

**Decision.** The owner asks for a third blind re-draft, to measure what D-33 and D-36 changed. It
runs as D-35 did: a fresh worker, RI-2 off-limits, `SPEC_PACKAGE_SCHEMA.md` in its place, and the
format's §1 to §7 with the same two replacements. The worker starts from the statement, template,
format and schema as revised for D-36. The scaffold's draft holds 34 blocks, with 42 fields left as
`~`. `compare.py` scores the new draft against the accepted package (D-37) and both earlier blind
drafts.

**Label:** `accepted default`. **Date:** 2026-12-03.

### D-39 · The fixes from the third blind re-draft

**Decision.** This answers Q-17. The owner accepts all four fixes, and they are applied:
- **(a) `check.py` runs every run case** through its operation's authorization and rules, in RI-2's
  order, with RI-2's own condition language. A case a rule stops ends in `refused` and shows that
  rule's message under `shows.message`; every other case passes every rule.
- **(b) Every tool refuses a block of the wrong shape by name,** with exit 1. `project.py` checks the
  shapes the tools read, and every tool reads blocks through it.
- **(c) `SPEC_PACKAGE_SCHEMA.md` shows a worked example of each answer's shape,** drawn by
  `schema.py` from the first domain ledger RI-2 builds that answers it.
- **(d) `SPEC_PACKAGE_FORMAT.md` states that a kind word is one word joined by `_`, and that a key
  holds no apostrophe or other mark the YAML subset refuses.**

Fix (a) found three defects in `CR_0`: RN-11, RN-14 and RN-15 described a name of 101 letters in
words, which the rules read as a short name. `CR_0` is revised under D-29 to give the names as typed,
and waits to be accepted again.

**Label:** `accepted default`. **Date:** 2026-12-03.

### D-40 · The blind re-drafts end, and `CR_0` closes as a milestone

**Decision.** This answers Q-18. The blind re-drafts stop: behavior has converged, and D-39's checks
now catch by machine what remained. A fourth round runs only if the format changes.

The milestone is **`CR_0` genesis, end to end**. It closes when:
1. the owner accepts `CR_0` as revised for D-39;
2. genesis is checked on paper against an outside event (Q-3);
3. the RI-2 changes `CR_0` needs are made under D-1, and recorded in RI-2's SOTU: keyed hashing with
   the service's secret, the account address in Ethereum form, the next handle number from the
   store, the trail entry's time, and chained execution records;
4. RI-2 builds `web_wallet`'s artifacts and genesis snapshot from the projected ledger, and runs its
   cases, with RI-2's other domains still passing;
5. `CR_0` is frozen, which ends D-29;
6. the SOTU records the milestone.

Q-2, the diff tool, Q-4, Q-11 and Q-14 fall after it.

**Label:** `accepted default`. **Date:** 2026-12-03.

### D-41 · The `CR_0` package revised for D-39 is accepted

**Decision.** The owner accepts `web_wallet`'s `CR_0` package as revised under D-29 for D-39, with
its check report.
- **What is accepted:** `web_wallet/dossiers/cr_0/package/`, 76 blocks, as committed at `1883142`.
  Its package digest is `90340a1b7f45f95f844d953727e77b747c23a16ce407e35071e687566fd6629e`.
- **The evidence:** `check.py` reports 0 problems and 3 notices, and every run case, run through its
  rules, agrees. RI-2's ledger check gives 0 findings, with every kind contract and the ledger laws,
  and 59 decision log entries.
- **D-29 still holds:** `CR_0` stays open to fixes until RI-2 first builds the genesis snapshot.

This acceptance replaces D-37's. It completes step 1 of the milestone (D-40).

**Label:** `decision`. **Date:** 2026-12-03.

### D-42 · The blind re-drafts' evidence leaves the working tree

**Decision.** The owner asks to clear the blind runs away, to reduce clutter. The three evidence
folders, `blind_redraft/`, `blind_redraft_2/` and `blind_redraft_3/` under
`web_wallet/dossiers/cr_0/`, are removed. Git keeps them at commit `1883142`, and the record's earlier
rows still name them by those paths. `web_wallet/dossiers/cr_0/BLIND_REDRAFTS.md` keeps what the
three rounds measured, found and changed. The tools and the package lose nothing: no tool reads the
folders, and the package names the rounds only in prose.

**Label:** `decision`. **Date:** 2026-12-03.

### D-43 · Genesis holds for a domain whose first event comes from outside

**Decision.** This answers Q-3. The owner accepts the paper check, `GENESIS_OUTSIDE_EVENT.md`: an
outside event that starts a domain is a request from an outside system that the platform identifies,
so the package models it as an actor that calls the genesis intent. No block kind, RI-2 question or
`CR_0` block changes. The template's Q4 widens two phrases: its heading becomes "How does the
interaction start and end?", and its status column "The sender is told". The `web_wallet` statement
keeps its own words. The cases after genesis fall to Q-4 and to the domain that needs them. This
completes step 2 of the milestone (D-40).

**Label:** `accepted default`. **Date:** 2026-12-03.

### D-44 · The RI-2 changes for `CR_0` go ahead as planned

**Decision.** This answers Q-19. The owner approves `RI2_CHANGES_FOR_CR_0.md`: R-1 a keyed hash the
platform offers; R-2 an identifier in a declared form, Ethereum's among them; R-3 diagnosed in the
build, and changed only if needed; R-4 the trail keeps what each request announced; R-5 chained
execution records; R-6 keyed request entries for a domain that names personal data, with EV-18
reworded in the `v2-draft`. They run in the order R-4, R-1, R-2, R-3, R-5, R-6, on RI-2's `dev/4`.
Each change follows RI-2's `CLAUDE.md`, keeps RI-2's other domains and platforms passing, and is
recorded in RI-2's SOTU. Each touch on the standard is noted for the `v2-draft` (Q-2), not fixed now.

**Label:** `accepted default`. **Date:** 2026-12-03.

### D-45 · R-1 goes ahead as a third door

**Decision.** This answers Q-20. The owner approves R-1's plan: a third door, `PBCS_KEYED_HASH`,
which only a domain side effect that names it imports, so transforms stay pure (RI-2 D22); one
secret for each domain, in `state/<domain>/service.secret`; HMAC-SHA-256 in lowercase hex, built on
the `sha2` RI-2 already uses; offered on both platforms. Genesis is resealed and every domain
regenerated. The owner asks that each change serve the design, never only the tests.

**Amended in the build (M-38).** The secret lives in `state/platform/secrets/<domain>.secret`, not
`state/<domain>/service.secret`. RI-2's regression showed that the domain's own folder holds its
places, and a place could share the secret's name. The platform keeps the secret, so it sits in the
platform's folder.

**Label:** `accepted default`. **Date:** 2026-12-03.

### D-46 · `web_wallet` enters RI-2 on terms that keep it removable

**Decision.** PGSpec-RI1 is far from stable, so `web_wallet` enters RI-2 in a way that one removal
undoes. Four rules hold until the owner declares it stable:
1. **It stays out of `regression.sh`.** It builds with its own command, so RI-2's green bar does not
   depend on it.
2. **It stays at `CR_0`, unreleased.** `CR_0` changes in place while in development; no change
   request builds a release chain on it.
3. **Its commits stand apart from RI-2's platform work,** so one revert removes it. A branch is the
   owner's call.
4. **A scratch probe comes first.** RI-2's build runs on a scratch copy before anything enters a
   repository.

Removal then means deleting `pgc-ri2-domains/web_wallet/`; its snapshots, evidence, state, secret and
cached modules are machine-written and uncommitted. The RI-2 platform changes (R-1 to R-6) stay: each
is a general platform capability with its own RI-2 decision.

**Label:** `accepted default`. **Date:** 2026-12-03.

### D-47 · The fixes from the scratch probe

**Decision.** This answers Q-21. The owner accepts all six, and they are applied:
- **(a)** `CR_0` writes `unique_within: the service`. `schema.py` takes the spelling from RI-2's
  generator. RI-2's ledger check accepts the same words as its generator, a small RI-2 fix.
- **(b)** `CR_0`'s authorization gives `refuses_with`. The schema says every authorization needs one.
  RI-2's generator refuses a missing one by name instead of crashing, a small RI-2 fix.
- **(c)** Registration's authorization is `actor.name != ''`: the caller gives a name, as in every
  RI-2 domain. A run case shows a caller with no name refused.
- **(d)** `CR_0` adds a run case for a last name of 101 characters. `check.py` applies RI-2's
  coverage law: every rule and every authorization refuses some case, and removing it changes one.
- **(e)** A run case names the earlier cases that reach its starting state, in `after`. The actor
  block names the person who calls in cases, in `sample_name`. `project.py` writes
  `CASE_REQUESTS_<DOMAIN>.md` from the run cases and the card's `affects`, so the package stays the
  one source.
- **(f)** The keyed-hash door's domain side comes with the build, after R-2 and R-3.

`CR_0` is revised under D-29, and waits to be accepted again. Take-2's D-47 is not RI-2's D47.

**Label:** `accepted default`. **Date:** 2026-12-03.

### D-48 · A status for a sender the service cannot tell apart

**Decision.** This answers Q-22. The statement's Q4 gains status S0, "The system cannot tell who is
asking", told "Registration is not available.", and S0 comes first: the service checks who is asking
before anything else. It is named S0, not the S5 Q-22 gave as an example, so the statement's order
matches the order RI-2 checks in. WF-1's `statuses` maps S0 to the authorization. WF-1 stays
`decision`, and RN-20 traces to Q4 with `decision`. The template's Q4 asks every statement for this
status. `CR_0` waits to be accepted again.

**Label:** `accepted default`. **Date:** 2026-12-03.

### D-49 · The `CR_0` package revised for D-47 and D-48 is accepted

**Decision.** The owner accepts `web_wallet`'s `CR_0` package as revised under D-29 for D-47 and
D-48, with its check report.
- **What is accepted:** `web_wallet/dossiers/cr_0/package/`, 78 blocks, as committed at `55c2c2d`.
  Its package digest is `4d282e91220940d5064dd1f1945dd171328feba6be178908cede574f7eb11ddb`.
- **The evidence:** `check.py` reports 0 problems and 3 notices; every run case agrees, and every
  rule and the authorization refuse a case RI-2 runs. RI-2's ledger check gives 0 findings and 61
  decision log entries. The scratch probe seals it through RI-2's stage 4 (M-41).
- **D-29 still holds:** `CR_0` stays open to fixes until RI-2 first builds the genesis snapshot.

This acceptance replaces D-41's.

**Label:** `decision`. **Date:** 2026-12-03.

### D-50 · R-1's domain half, as planned

**Decision.** This answers Q-23. The owner approves the plan for R-1's domain half in
`RI2_CHANGES_FOR_CR_0.md`, and its implementation starts:
- a C-2 `reads_only` takes closed words, `its inputs` or `its inputs and the domain's secret`;
- the side-effect kind contract gains the effect `{reads: domain_secret}` and its law, and genesis is
  resealed;
- the generator writes a keyed computation as a side effect that imports `keyed_hash`, and refuses
  one on a platform without the door at stage 2;
- the proof is planted defects in RI-2's regression and a scratch fixture built end to end;
- R-3's diagnosis tries the earlier-step route first.

**Label:** `accepted default`. **Date:** 2026-12-03.

### D-51 · The `CR_0` package revised for D-50 is accepted

**Decision.** The owner accepts `web_wallet`'s `CR_0` package as revised for D-50: CP-2 says
`reads_only: its inputs and the domain's secret`. Its package digest is
`faae9bbf7de5986b…`. `check.py` reports 0 problems and 3 notices. D-29 still holds. This acceptance
replaces D-49's.

**Label:** `decision`. **Date:** 2026-12-03.

### D-52 · What `CR_0`'s registration needs before the build

**Decision.** This answers Q-24, with the analyst's defaults:
- **The account address is the account's identifier, not a field.** RC-1 drops the field, and R-2
  makes the store assign the identifier in the address form.
- **A created record may take fixed values,** an RI-2 change, R-7: O-1 `affects` gives `sets`, such
  as `{account kind: personal}`, and the store module writes them.
- **A package block kind for M-1,** `BD-n · binding`, feeding M-1, written with the build and
  labelled `platform constraint`.

All three are package changes under D-29, made with the build.

**Label:** `accepted default`. **Date:** 2026-12-03.

### D-53 · The milestone finishes on the analyst's defaults

**Decision.** The owner asks the analyst to finish the milestone (D-40), and to stop only for a
showstopper. Each remaining choice takes the analyst's proposed default, recorded as an `accepted
default` that cites D-53, with its plan in `RI2_CHANGES_FOR_CR_0.md`, so the owner reviews it after
the fact. The owner still makes every commit. A showstopper is a choice that would break an
accepted decision, a rule of either `CLAUDE.md`, or a passing RI-2 domain, or that has no default
the record can defend.

**Label:** `decision`. **Date:** 2026-12-03.

### D-54 · `CR_0` is frozen

**Decision.** `web_wallet`'s `CR_0` is frozen, which ends D-29 and completes step 5 of the milestone
(D-40). RI-2 built it end to end (M-47).
- **What is frozen:** `web_wallet/dossiers/cr_0/package/`, 80 blocks, package digest
  `22266dc417acce8fb8593e66df79e77625d33cc37ee2ba2cf21321f8a097d972`, as revised under D-29 for D-50
  and D-52. `check.py` reports 0 problems and 3 notices.
- **What it built:** RI-2 executable snapshot `5571b62d…` on genesis `ab80f098…`, 17 of 17 run cases.
- **From now on** a change to `web_wallet` is `CR_1`, with its own problem statement and package;
  `CR_0` changes no more. Q-25 falls to the first change that changes the email address.

**Label:** `accepted default`, under D-53. **Date:** 2026-12-04.

**Status:** superseded by D-69: the signed statement holds `CR_0`, and the block package retired.

### D-55 · `crypto_wallet` stays in RI-2's regression until `web_wallet`'s `CR_1` replaces it

**Decision.** This answers Q-26. The two wallets are never measured against each other, but
`crypto_wallet` is the only domain in RI-2's regression that goes past a first release: a change
request built on a release, a rebase, a removal verified down its chain, a signed release tag, and a
domain promoted unchanged to the signed platform. It carries 44 of the regression's 222 checks.
- `crypto_wallet` stays until `web_wallet`'s `CR_1` takes over those checks.
- Then `web_wallet` enters the regression, which revisits D-46's first rule, and RI-2 declares
  `crypto_wallet` retired, as D-1 asks.

**Label:** `accepted default`. **Date:** 2026-12-04.

### D-56 · The specification pipeline: draft, clarify, tabulate, generate, run thin

**Decision.** This answers Q-27. A change's specification passes five steps. Steps 1 and 2 are
separate, and each ends with the owner's sign-off.
0. **Draft.** The owner writes the problem in prose.
1. **Clarify.** The worker numbers every line, fits the lines to the template's structure, and
   proposes edits for clarity, completeness and precision. Each edit is a change the owner accepts or
   rejects. The worker changes wording, never meaning, and adds no content: a gap becomes a question.
   A tool assigns the line numbers, `Q<n>.<m>`, which never change. The step ends when the owner signs
   the clarified statement with no open item.
2. **Tabulate.** The worker writes a table under each numbered line. A cell the statement does not
   settle holds `?`, and goes back to the owner as a question. The step ends when the owner approves
   every table.
3. **Generate.** A tool writes the package from the tables, with no choices.
4. **Run thin.** The smallest slice runs end to end in RI-2. A gap goes back to step 1 or 2.

**Label:** `accepted default`. **Date:** 2026-12-04.

### D-57 · A question's tier decides whether it carries a default

**Decision.** This answers Q-28. A default speeds a decision, and invites acceptance without
engagement. The worker asks each question by its tier.
- **Tier A, business consequence:** what users see, privacy, identity, erasure, and anything that
  cannot change after release. The worker gives the options and their consequences in neutral order,
  and no default. The owner answers each one; an "accept all" never covers it. A block that rests on
  a tier A answer carries `decision`, never `accepted default`.
- **Tier B, method and form:** tooling, sequencing, layout, naming conventions. The worker gives a
  recommendation and its basis; the label is `accepted default`.
- **Tier C, platform:** what RI-2 forces. The worker states the fact and its source; the label is
  `platform constraint`.

**Label:** `accepted default`. **Date:** 2026-12-04.

### D-58 · One problem statement, one YAML package, and the domain ledger as it is

**Decision.** This answers Q-29, in the owner's words: "single problem statement and single yaml
pkg. keep domain ledger as is."
- **One problem statement** for each change. Each line holds the owner's prose, which is not
  normative, and the table under it, which is. The statement's tables are the domain's source, in
  place of the package (D-30).
- **One YAML package**, which a tool generates from the tables. Git ignores it, as it ignores
  `carry/`. Its identity is the digest of the statement's tables, so the package needs no sealed
  membership of its own (Q-14). The views stay committed, drawn from the generated package (D-20).
- **The domain ledger stays as it is.** `project.py` writes it from the package, as now, and RI-2's
  build reads it.
- **The block format** of `SPEC_PACKAGE_FORMAT.md` stays in force for `CR_0` until the proof (D-59)
  passes.

**Label:** `decision`. **Date:** 2026-12-04.

### D-59 · The proof runs on `CR_0` in a folder of its own

**Decision.** This answers Q-30. Steps 1 to 4 of D-56 run on `CR_0`'s problem statement in
`take_2/web_wallet/proof/`; frozen `CR_0` stays untouched (D-54). The proof passes when the generated
package agrees with `CR_0` in behavior under `compare.py`, `check.py` reports no problem, and RI-2
builds it with every run case passing. `CR_1` then starts in the new form.

**Label:** `accepted default`. **Date:** 2026-12-04.

**Status:** amended by D-63: the proof runs on the original problem statement, not in a folder of its own.

### D-60 · The problem statement lives only in the specification repository

**Decision.** The owner, on finding the statement copied into RI-2: "it belongs and owned by spec
repo". A domain that take-2 specifies keeps its problem statement in `pgspec-ri1-domains` only.
RI-2 holds what its build reads: the domain ledger and the domain decisions that `project.py` writes,
and the case requests. The analyst removed `pgc-ri2-domains/web_wallet/dossier/WEB_WALLET_PROBLEM_STATEMENT.md`.
RI-2's own domains keep their statements, which RI-2 owns.

**Label:** `decision`. **Date:** 2026-12-04.

### D-61 · The owner's answers to the clarify step for `CR_0`

**Decision.** The owner answered the sixteen items of the clarify step, in `web_wallet/proof/CLARIFY.md`
(M-50). The answers, as written:
- **W-1, P-1 to P-7:** "Accept", each. One name, "the service"; the email address's form; S0 to S4;
  the registered email address stays taken until KYC releases it; a fingerprint stops keeping its
  address taken when released; forgetting erases the handle; the address read with `0x`; no other
  actor in `CR_0`.
- **C-1:** "Option (b)": the service keeps each issued handle's names part and number, in plain form.
- **C-2:** "I dont understand the options so pick one that is KISS to implement, this is not a
  production system." See D-62.
- **C-3:** "If we have a system actor defined, let us name that as authorized user. The main criteria
  is end users should have access to admin/business analyst tools and data, i.e, support staff are
  the only authorized readers." The analyst reads "should have" as "should not have", and asks the
  owner to confirm in the statement.
- **C-4:** "Option (a) - my goal is KISS design": the platform's debug log.
- **C-5:** "Accept" for each of the five terms.
- **C-6:** "Option (a)": under the platform's domain authority, reading no other domain.
- **C-7:** "Accept" for each of the eight examples, which become Q10.14 to Q10.21.
- **X-1:** "Not sure pick KISS design option". See D-62.

The analyst applied them to `web_wallet/dossiers/cr_0/problem_statement.md` (D-63): 17 new lines,
`Q2.4`, `Q6.40` to `Q6.47` and `Q10.14` to `Q10.21`, and no number changed. Three `Clarify` tables
ask the owner to confirm what the answers imply: C-1's effect on Q6.22 and on the term "Issued
handle", C-3's reading, and D-62's picks.

**Label:** `decision`. **Date:** 2026-12-04.

### D-62 · The simpler design for C-2 and X-1, at the owner's request

**Decision.** The owner asked the analyst to pick the simpler design for two tier A items whose
options the owner could not judge. This is the owner's own exception to D-57.
- **X-1, option (c):** the service keeps no plain registered email address, only its email
  fingerprint. It needs no RI-2 change and leaves no field empty. This answers Q-25.
- **C-2, option (b):** a fingerprint does not say which address it stands for. Until a change lets
  the current address change, every fingerprint is the registered one, and that change marks them.

**Label:** `accepted default`. **Date:** 2026-12-04.

### D-63 · The worker clarifies in the problem statement itself

**Decision.** The owner, on the clarify step: "I prefer editing the original if workable. This makes
orientaion easy, the main driver for eliminating separate artifact as problem seed, now nullified by
creating a new file anyway. Instructions etc. not needed, the table row can be used for that purpose
if instructions are really needed." And: "after fixing original problem statement you can blow away
proof/ folder to reduc clutter".
- **The worker edits the problem statement itself.** A proposal or question that waits on the owner
  sits in a table under its line, whose first heading is `Clarify`, and the owner answers in its
  **Answer** column. No other file and no instructions go with it. `number.py` numbers no `Clarify`
  table, and the tools read none.
- **The proof runs on `web_wallet/dossiers/cr_0/problem_statement.md`,** in place of D-59's folder,
  and `proof/` is removed. Its generated package goes beside the statement, ignored by git.
- **D-54 still freezes the block package.** The statement now changes under the proof, so `check.py`
  on the frozen package reports that eight of Q10's examples trace to no run case: the frozen run
  cases RN-13 to RN-20 trace to Q4 and Q5, where their rules stand.

**Label:** `decision`. **Date:** 2026-12-04.

### D-64 · Clutter leaves the working tree; take-1 lives in its tag

**Decision.** The owner: "You can cleanup clutter not required. keeping history is not that
important as spec-1 and r1-2 have ways to go before final release." The analyst removed:
- `take_1/` from both repositories. The tag `take-1`, local and on GitHub, keeps it whole at its
  earlier paths. `HARVEST_FROM_TAKE_1.md` stays as take-2's link to it. The workspace `CLAUDE.md`, the
  `spec-sotu` skill and both READMEs drop take-1's commands and checks.
- `take_2/GENESIS_OUTSIDE_EVENT.md`, whose conclusion D-43 records, and `BLIND_REDRAFTS.md`, whose
  lessons M-28 to M-33 record.
- Untracked output: `carry/` and every `.DS_Store`.

Ids still never change. A file that no longer serves the work may go; git keeps it.

**Label:** `decision`. **Date:** 2026-12-04.

### D-65 · `baseline-1` closes `dev/1`, after the YAML package runs

**Decision.** The owner's plan: finish the problem statement, generate the single YAML package and
run it in RI-2; then squash `dev/1` into `main`, tag the result, and open `dev/2` for further
simplification after discussion. The tag is `baseline-1`: a tag named `dev/1` would share its name
with the branch, and git would call the name ambiguous. RI-2 keeps its own branches. The owner makes
every commit, merge, tag and branch.

**Label:** `decision`. **Date:** 2026-12-04.

### D-66 · The `CR_0` statement is clarified and signed

**Decision.** The owner: "do your KISS recommendation as my acceptance and in one sweep do a
closure". The owner accepts the four `Clarify` rows as the analyst wrote them, and signs the
clarified statement, which closes step 1 of D-56 for `CR_0`.
- **C-3:** support staff are the only readers of the activity trail, and end users never see it.
  `CR_0` defines no staff actor.
- **C-1's effect:** Q6.22 keeps the issued handles, names part included, when a person is forgotten,
  and the term "Issued handle" says so.
- **D-62's picks stand:** no plain registered email address, and fingerprints that do not say which
  address they stand for.

The analyst removed the answered `Clarify` tables. `problem_statement.md` holds 140 numbered lines.

**Label:** `accepted default`. **Date:** 2026-12-04.

### D-67 · Tables only where a line states what the service does, keeps or shows

**Decision.** This answers Q-31, under the same instruction as D-66. In step 2 a table goes only
under a line that states what the service does, keeps or shows: a rule, a kept item, a value, a
status, a term or an example. The statement's own tables already count, and descriptive lines get
none. The template defines a small fixed set of table shapes, and the generator reads only those.

**Label:** `accepted default`. **Date:** 2026-12-04.

**Status:** amended by D-68: a YAML block, not a table, sits under the line.

### D-68 · The package sits in the statement as YAML blocks, and `generate.py` collects it

**Decision.** The owner: "I dont need to reapprove table. go ahead with YAML consolidation and
finish the job in one sweep". Writing D-67's table shapes showed that a record's fields, a rule's
condition and a run case's request nest, and a table holds them only as YAML inside its cells. So the
machine-readable part under a line is a YAML block, not a table:
- **Each element is one entry of a YAML block, under the line it rests on.** It gives `kind`,
  `title`, `from`, `feeds`, `label`, `since` and `value`, in that order. `from` names the statement's
  lines. D-67's reach stands: only lines that state what the service does, keeps or shows carry one.
- **`generate.py` collects every element, in id order, into `package.yaml`,** the single YAML package
  of D-58, and reads it back. Git ignores it. `check.py`, `project.py` and `draw.py` read the same
  elements, and the views move to `dossiers/cr_<n>/views/`.
- **`SPEC_PACKAGE_FORMAT.md` is rewritten** for this form.

This amends D-67's form.

**Label:** `accepted default`. **Date:** 2026-12-04.

### D-69 · The proof passes; the block package and its drafting tools retire

**Decision.** Under the same instruction, the analyst closed the proof (D-59) and readied `dev/1` for
`baseline-1` (D-65).
- **The proof passes.** The analyst moved `CR_0`'s 80 elements into its signed statement, with the
  owner's answers of D-61 and D-62 applied. `check.py`: 0 problems, 3 notices, RI-2's ledger check
  clean. The projected ledger differs from frozen `CR_0`'s only where the owner's answers say, and in
  wording the signed statement gives. RI-2 builds it, in scratch and then live: "web_wallet is
  complete", 17 of 17 run cases, executable snapshot `75ed835c…`. The ledger comparison and RI-2's
  run cases replace D-59's `compare.py`.
- **Retired:** `CR_0`'s block package, `dossiers/cr_0/package/`, which D-54 froze; `scaffold.py`,
  which drafted blocks from tables; and `compare.py`, which compared two drafts. Git keeps them.
- **RI-2's `web_wallet`** follows the signed statement. CP-2's crate hashes the email address only
  and gives the names part as it is; both input sets match.

**Label:** `accepted default`. **Date:** 2026-12-04.

### D-70 · `main` holds one commit for each baseline, stating its scope

**Decision.** The owner: "I did not want to see commit history noise on main branch while preserving
in dev/n", and "I dont want to make public yet - keep private but no commit history clutter let just
add a line of its contents that reflects its scope".
- **`main` holds one commit for each baseline.** Its tree is the tree of `dev/<n>`, and its message is
  one line that states the baseline's scope. The first has no parent; each later one has the baseline
  before it as its only parent. The tag `baseline-<n>` names it.
- **`baseline-1`'s line:** "Initial instance of the PGC spec authoring engine and one vertical slice
  of the web_wallet domain". It replaces `main`'s start commit and its squash commit.
- **`dev/<n>` keeps the full history,** and the private remote keeps every `dev/<n>` as a backup.
  `dev/2` starts from `baseline-1`.
- **The repositories stay private.** When the owner publishes, a new public repository receives
  `main` and its tags only.

**Label:** `decision`. **Date:** 2026-12-04.

### D-71 · The `take_2` folder level goes

**Decision.** The owner, on `dev/2`: "let us simple blow away extra folder take_2". Take-2 is the
only approach left, so its folder level adds nothing.
- **`pgspec-ri1-domains`:** `take_2/`'s files move to the root, and each domain folder, such as
  `web_wallet/`, sits at the root. `take_2/README.md` merges into the root `README.md`.
- **`pgspec-ri1-engine`:** the tools move to the root, and `take_2/README.md` becomes the root
  `README.md`.
- **The workspace `CLAUDE.md` and the `spec-sotu` skill** drop takes: one record, one trail, one id
  series. Take-1 stays in its tag, linked by `HARVEST_FROM_TAKE_1.md`.
- **What does not change:** every file's content but the paths it names; every id; the record's
  earlier rows, which name the paths of their time; and `project.py`'s `worker` name in RI-2's
  decision log, so RI-2's committed bytes stay as they are.

**Label:** `decision`. **Date:** 2026-12-04.

### D-72 · RI-2 keeps its ledger tools; the duplicate plans go

**Decision.** The owner asked the analyst to verify RI-2 for code and artifacts that PGSpec-RI1's
ledger projection made redundant, and to clean up duplication.
- **RI-2 has no dead code from the move.** It never had a tool that writes a domain ledger: a person
  or a model writes one by interview (its `DOSSIER_PROCESS.md` §5). `ledger.py next` and `digest`
  help that interview, which RI-2 still runs for its two platform ledgers and its five own domains.
  Every other `ledger.py` command, and `answer.py`, has a live user in the build or the regression.
- **Stale references are fixed:** RI-2's runbook §7b names `pgspec-ri1-domains/web_wallet/`.
- **`RI2_CHANGES_FOR_CR_0.md` shrinks** to what RI-2 does not hold: each change's state and RI-2
  decision, R-6 still waiting, and the notes for the standard's `v2-draft` (Q-2). RI-2's `DESIGN.md`
  holds the built changes, and git holds the plans.
- **Kept on purpose:** `SPEC_PACKAGE_SCHEMA.md`, drawn from RI-2 and committed (D-33); and the
  `worker` name in RI-2's decision log, whose change would alter RI-2's committed bytes.

**Label:** `decision`. **Date:** 2026-12-04.

### D-73 · Collatz is the next vertical slice, redesigned where the process asks

**Decision.** The owner: "let us do collatz first which has only one workflow which becomes genesis
… write only collatz problem statement following the template which validates that the artifacts
are stable, if not ok to make changes. the idea is more vertical slices to test the new process",
and "I am good with redesigning collatz jit".
- **`collatz_conjecture` follows web_wallet's path:** a problem statement, clarified and signed;
  its package under the lines; the ledger projected; RI-2 built from it.
- **The analyst drafted the statement** from collatz's ledger and the owner's own words in its
  decision log, at the owner's request, in `collatz_conjecture/dossiers/cr_0/problem_statement.md`.
- **Today's artifacts and the regression are the oracle.** Where the new process leads elsewhere,
  collatz changes, and the change is recorded.
- **The other legacy domains wait** until they are needed.

**Label:** `decision`. **Date:** 2026-12-04.

### D-74 · Collatz's statement is signed, with an activity trail and an event

**Decision.** The owner edited the drafted statement (D-73) and answered its `Clarify` row: "D19
overules user requirements for consistency". The owner also added the event
`DBEV_SEQUENCE_COMPUTED`, "to exercise all codes AC, EV etc.", and asked the analyst to clean up and
finish the rehost in one sweep.
- **Collatz keeps an activity trail** (D-19), in place of its earlier "no record of requests". Each
  request, admitted or refused, adds an entry with its time, intent, status and event, and no start,
  sequence or name.
- **Collatz announces `sequence computed`** when a sequence reaches 1. It carries no record, and
  nobody hears it yet. Under D-33 the success outcome takes the event's name: `shows the sequence`
  becomes `sequence computed`.
- **A refusal by name shows its message,** as every other refusal does.
- **The analyst cleaned up the owner's wording:** the sequence of 12, the step budget as iterations
  rather than recursion, and the result log. Q5.1 and Q7.1 follow the trail and the event.

**Label:** `decision`. **Date:** 2026-12-04.

---

### D-75 · The take-1 harvest and the RI-2 change list go

**Decision.** The owner asked whether `HARVEST_FROM_TAKE_1.md` and `RI2_CHANGES_FOR_CR_0.md` still
serve, "may be delete". The analyst recommended deleting both and keeping what is still live in this
record:
- **`RI2_CHANGES_FOR_CR_0.md` goes.** RI-2's `DESIGN.md` records R-1 to R-5 and R-7 as its D47 to
  D52. R-6 stays in §4. The notes for the standard's `v2-draft` move to §4, item 7.
- **`HARVEST_FROM_TAKE_1.md` goes.** The method carries its lessons, and `web_wallet` answered its
  wallet questions. Its hard cases for later slices, and the two gaps it found in RI-2, move to §4.
  The git tag `take-1` keeps take-1 whole, the harvest with it.

**Label:** `decision`. **Date:** 2026-12-04.

---

### D-76 · The domain map view is the workflow map

**Decision.** The owner asked to rename the view `domain_map.md` to `workflow_map.md`. It shows who
starts each workflow, what each announces and who hears it: a map of workflows. The name "domain
map" stays free for the system level, which shows how domains connect. `draw.py` writes
`workflow_map.md`, and both changes' views are redrawn.

**Label:** `decision`. **Date:** 2026-12-04.

---

### D-77 · Every workflow announces one event; the order of workflows binds

**Decision.** The owner answered the draft modeling rules' questions (`DOMAIN_MODELING_RULES.md`):
- **Every intent has an event,** "even if it is not required, as a future stub". A type-1 workflow
  announces exactly one event, on success, where D-4 said at most one. A list or a read announces
  too, such as webmail's `inbox listed`. The event carries no personal details. The activity trail
  (D-19) answers "what is this user doing"; the event is the hook a later listener wires to.
  `check.py` refuses a workflow that announces none or several.
- **D-7's event clause stands:** genesis announces exactly one event, which anchors the domain.
- **Open message and mark message are two type-1 workflows,** each with its event.
- **The order binds what can be built.** A change may not need a workflow that comes later
  (MR-23). Within the workflows ready at a step, the owner may choose another, and the record says
  why (MR-17).

**Label:** `decision`. The order's binding is an `accepted default`. **Date:** 2026-12-04.

---

### D-78 · Genesis brings what its dependents need

**Decision.** The owner accepted MR-20 for D-7's root-record clause. Genesis brings what the
workflows after it need. For a domain that keeps records, that is its root record, as D-7 said. For
a domain that remembers nothing, it is the value its dependents are shown, such as the message ids
webmail's list inbox shows. Collatz and webmail both remember nothing.

**Label:** `accepted default`. **Date:** 2026-12-04.

---

### D-79 · The domain modeling rules are accepted

**Decision.** The owner accepted `DOMAIN_MODELING_RULES.md` whole, MR-1 to MR-25, and asked to start
webmail's rehost with them: genesis is `DBWF_LIST_INBOX`, and open, mark and send follow, in that
order.

**Label:** `decision`. **Date:** 2026-12-04.

---

### D-80 · Webmail is rehosted as `web_mail`, beside the old `webmail`

**Decision.** The owner chose option A and accepted both `Clarify` proposals of webmail's `CR_0`
statement (M-61), and renamed the domain:
- **The domain is `web_mail`.** RI-2's `webmail` stays as it is, in the regression, until `web_mail`'s
  `CR_3` replaces it. `web_mail` enters RI-2 beside it, outside the regression, with its own build, as
  `web_wallet` does (D-46). The two names never clash.
- **The service checks the page's form itself,** before it reaches the mail server: plain digits
  that do not begin with 0, after spaces at either end are removed. A badly formed page and a page
  past the end both give S1, "No such page."
- **Only the exact name `mailbox owner` may list the inbox.** The name given at first start stays the
  sender's name on mail the person sends.

**Label:** `accepted default`. The rename and option A are a `decision`. **Date:** 2026-12-04.

---

### D-81 · One repository, `pgc-ri2-specifications`, in RI-2's organization

**Decision.** The owner merged the two repositories into one, and the two organizations into
RI-2's: "This will eliminate two sets of organizations that are closely linked and should be a
single org, also no need to have separate versions". The analyst agreed: every change spanned both
repositories, and a baseline means something only when the tools and the specifications are tagged
together.
- **The repository is `pgc-ri2-specifications`,** private, in the GitHub organization
  `protocol-governed-computing-ri2`, at `~/protocol-governed-computing-ri2/pgc-ri2-specifications/`.
  It keeps the name PGSpec-RI1 for the work, which RI-2's documents cite.
- **It holds four parts:** `engine/`, the tools; `domains/`, one folder per domain with its signed
  statements; `doc/`, the SOTU, the record, the trail, the format, the schema, the template and the
  modeling rules; and `CLAUDE.md` with `.claude/skills/spec-sotu/` at its root, which replace the
  workspace links.
- **It sits in RI-2's workspace.** RI-2's `CLAUDE.md` lists it, and its own `CLAUDE.md` governs the
  work in it.
- **`pgspec-ri1-engine` and `pgspec-ri1-domains` are archived** in the same organization, with their
  history and the tags `take-1` and `baseline-1`. The organization `protocol-governed-specification-ri1`
  is deleted.
- **`main` starts at `baseline-2`,** one commit of the merged tree (D-70), and work continues on
  `dev/3`.
- **The record and the trail are history.** Their paths stay as they were written.

**Label:** `decision`. The layout is an `accepted default`. **Date:** 2026-12-04.

---

## 2. Method log

| Id | Move | By | Changed | Lesson |
|---|---|---|---|---|
| M-1 | Opened take-2 in its own folders in both repositories. Wrote `HARVEST_FROM_TAKE_1.md` as take-2's only link to take-1: each lesson with its evidence restated, so take-1 can be deleted | Owner, then analyst | `take_2/` folders; the harvest | Give each new effort one self-contained bridge to the last. Restate evidence, never cite it |
| M-2 | Moved the SOTU, the workspace files and the harvest into `-domains`, once the owner set where a document goes (D-2) | Owner, then analyst | `SOTU.md`; `workspace/`; READMEs | Records outlive tools. Keep them where the tools can be rebuilt without touching them |
| M-3 | The owner and analyst defined the DNP, the workflow types and genesis. The analyst read the standard's domain profiles part, RI-2's domain and platform profiles and the platform's genesis first. Two findings: RI-2's domain profile holds little more than the problem statement, while the platform profile holds about 25 decisions; and the standard reserves genesis for the platform. The owner corrected the analyst's rule that only the DNP may name actors. Recorded batch 1 (D-1 to D-9) | Owner, then analyst | D-1 to D-9 | Ground a definition in the kinds that already exist before writing it. A rule that forbids growth, such as a closed actor list, costs more than it protects |
| M-4 | Wrote `PROBLEM_STATEMENT_TEMPLATE.md`, modeled on the standard's platform scope sheet: answer in order, a blank is refused, and someone asks the questions. Each section names what it feeds. The template turns take-1's lessons into questions: who may act, whether a choice is a fixed list, when two things are the same, the awkward cases, and examples that become the first tests | Owner, then analyst | D-10; the template | Ask the questions that take-1 had to answer with defaults, before anyone has to guess |
| M-5 | Split the problem statement template in two, so every workflow change looks the same: the problem statement for the whole domain, and a workflow brief for each change. The brief adds what a single workflow needs: its trigger, its sister workflows, what happens all together, and any new kind of person (D-11) | Owner, then analyst | D-11; both templates | Separate what lives as long as the domain from what one change brings. Name the change, not the document that lives on |
| M-6 | The owner found both templates unfriendly and wrote `web_wallet`'s `CR_0` statement as ten plain questions and answers. The analyst kept its form, fixed typos and numbering, and moved answers under new questions without changing their words. The analyst marked each proposal in the answers and wrote eight review notes: the end of the interaction, the intent's name, a uid built from personal details and random digits, validation rules, a status no `CR_0` path can reach, an account-revealing message, exact message words, and the genesis fit. The analyst then built `CR_PROBLEM_STATEMENT_TEMPLATE.txt` from the sample, and retired the two Markdown templates (D-12) | Owner, then analyst | D-12; the template; `web_wallet/dossiers/cr_0_problem_statement.txt`; D-10 and D-11 status | Let the business's own first answer set the form. A short form the business fills in beats a complete one it will not. Ask for the story, then catch its gaps in review |
| M-7 | The owner answered review notes N2 to N7, renamed the statement to Markdown, and asked for a clean document with no review history. The analyst applied the answers: the user id is generated and carries no personal detail; a registered email address that never changes keeps accounts apart, so one person may hold several accounts; KYC owns holds and suspensions, and the terms registered user, active user and user in limbo; the status messages became S1 to S4. The analyst removed the notes and marks, and put the four items still open in Q9's table, each with its current answer. The template followed, as Markdown (D-12) | Owner, then analyst | D-12; the template; `web_wallet/dossiers/cr_0_problem_statement.md` | A statement reads best as the current answers alone. Keep what is still open in one table, with a proposed answer, and let git keep the history |
| M-8 | The owner settled three of the four open items: the interaction ends when the status is shown; the registered email address defaults to the initiating email address; the owner decides the user record's other fields before `CR_1`. On the fourth, the owner restored a registration key built from the names, four random digits and the registered email address, and placed a system UID in KYC, which records the registration key. The analyst applied all four, added the terms registration key and system UID, moved the privacy rule to keep the registration key inside the service, and asked in Q9 whether the four digits can be a running number for each name, so a test can state the expected key | Owner, then analyst | `web_wallet/dossiers/cr_0_problem_statement.md` | Ask what an answer was for before replacing it. The owner's key served a purpose, telling apart users with the same names, that the analyst's proposal had not seen |
| M-9 | The owner left the registration key's digits to the analyst, as long as the design stays simple and tells apart users with the same names. The analyst chose a running number for each first and last name, in four digits, so the same registration always gives the same key and a test can state it. Label: `accepted default` | Owner, then analyst | `web_wallet/dossiers/cr_0_problem_statement.md` | Prefer a counter to chance when both serve the purpose. A result a test can predict is a result a replay can reproduce |
| M-10 | The analyst drew the `CR_0` domain model from the statement: one record, the account, with one stage, and Mermaid diagrams of the records and the lifecycle. The model tests whether each later change only adds to `CR_0`, and lists B-1 to B-7 for buy-off. This move was committed without a log row, and is logged here | Analyst | `web_wallet/dossiers/cr_0_domain_model.md`; `model/` | Test a model against the changes that come next. A change that only adds keeps the earlier work stable |
| M-11 | The owner asked for a blind review of the statement and the model, aimed at a stable DNP that is not overly restrictive. The analyst found 17 points: what `CR_0` must settle (identity, login, unconfirmed email addresses, how an account ends, the account kind), what to loosen, what the DNP needs, and what to fix. The owner accepted all of them, and chose Ethereum's address as the model for identity. The analyst rewrote the statement from the ground up, in the owner's plain writing style (D-13, D-14) | Owner, then analyst | D-13; D-14; `web_wallet/dossiers/cr_0_problem_statement.md` | Test identity, uniqueness and the end of a record against the changes the model did not test: login, closing and erasure. Copy an identity model that already works at scale |
| M-12 | The owner asked for a middle name or initial and a required last name, and accepted the Q9 answers. The analyst raised one reason against a required last name: people with one name could not register. The owner chose the passport rule. The analyst applied D-15 to the statement, redrew the model and its diagrams, and closed B-1 to B-7. The redraw found two gaps. Forgetting a person empties fields that were required, so the record declares them optional and the intent requires them. A released address empties the email fingerprint. A handle series keeps numbers from being given twice | Owner, then analyst | D-15; `cr_0_problem_statement.md`; `cr_0_domain_model.md`; `model/` | Test each field against every way a record ends, not only against how it starts. Required at creation is not required for ever |
| M-13 | The owner set out the deliverables: the problem statement, a readable normative specification, a YAML ledger for downstream processing, and a CR ledger that feeds RI-2. The analyst proposed one normative source, with the readable specification drawn from it. The analyst read RI-2's `ledger.py` and found its standard-library YAML reader, its digests, and its `apply` of `CR_<n>_DIFF_` files. The owner accepted both proposals (D-16) | Owner, then analyst | D-16; both take-2 READMEs | Give a normative artifact one source, and draw every view from it. Two hand-kept copies drift. Reuse the format the receiving system already checks |
| M-14 | The owner restated the goal: a readable normative package, agreed as the baseline, drives RI-2's ledger deterministically. The owner asked for the strategic deliverables, the parts of the package and formats that scale to a domain like NHC, and whether `CR_1` may be a full package. The analyst read RI-2's dossier process: its build takes a diff, and `ledger.py apply` writes the full ledger. The analyst proposed one package that is readable and parseable at once, ten parts, and a computed diff under four conditions. The owner accepted (D-17) | Owner, then analyst | D-17; D-16 status; both take-2 READMEs | Let the business write changes, and let the owner agree wholes. Derive the diff the machine needs, and prove it with a round trip |
| M-15 | The owner corrected the statement before the final commit: a user registers with their current email address only, and the registered email address never changes. The analyst asked two questions: from which stage may the user change their current email address, and how to keep login addresses apart once current addresses can change. The owner chose "once verified" and "unique across both". The analyst applied D-18 to the statement and the model, and redrew the records diagram | Owner, then analyst | D-18; `cr_0_problem_statement.md`; `cr_0_domain_model.md`; `model/cr_0_records.*` | When an address can change, ask where the login link goes and whether it still reaches one account. A rule that keeps registered addresses apart does not keep current addresses apart |
| M-16 | The owner asked whether D-4 needs a CS to keep a time-stamped, append-only log of domain activity, and whether a domain event ledger is overkill. The analyst read RI-2's runtime: each run leaves an execution record with its time, outcome and announced events, by digest only, unchained, and nothing keeps or delivers events. The owner clarified that CS means `DBCS`, declared in genesis. The analyst found RI-2's P-5 catalog trail, and proposed one activity trail that also serves as the event ledger. The owner accepted (D-19). The owner then asked how events start follow-on actions. The analyst recorded it as Q-4, due when `CR_1` opens | Owner, then analyst | D-19; Q-4; `cr_0_problem_statement.md`; `cr_0_domain_model.md`; `model/cr_0_records.*` | Read what the platform already records before adding a log. Keep what is announced from genesis, so a listener that arrives later loses nothing |
| M-17 | The analyst designed the specification package's format, starting from what RI-2 reads: the domain ledger template's 24 questions, its laws, its YAML subset, and `book_library`'s ledger and decision log. One block for each element, each naming the RI-2 questions it feeds, so the projection regroups blocks by question. Laying `web_wallet` `CR_0` into blocks found four misfits: the activity trail belongs in RI-2's C-5; a random account address breaks replay; the email rule needs an email claim record; and a keyed hash is needed three times. The owner noted that genesis services might slim existing domains. The analyst found that they project into RI-2's existing questions, so existing domains keep working. Proposal in `SPEC_PACKAGE_FORMAT.md`; batch PF-1 to PF-13 as Q-5; the genesis question as Q-6 | Analyst, at the owner's request | `SPEC_PACKAGE_FORMAT.md`; Q-5; Q-6 | Design a format by laying a real case into it. The misfits show up in the case, not in the format |
| M-18 | The owner accepted Q-5 and Q-6 (D-20, D-21). The analyst applied PF-9 to PF-11 to `web_wallet` `CR_0`: the model drops the trail as a record and gains the email claim and its link; the account address becomes the keyed hash of the store identifier; the statement's Q6 and Q10 follow. The analyst marked D-14, D-18 and D-19, and changed the workspace rule on produced files for PF-7 | Owner, then analyst | D-20; D-21; D-14, D-18, D-19 status; `cr_0_problem_statement.md`; `cr_0_domain_model.md`; `model/cr_0_records.*`; `SPEC_PACKAGE_FORMAT.md`; workspace `CLAUDE.md` | Apply a format decision to its first case at once. The case is where the format is proven |
| M-19 | The analyst wrote `web_wallet`'s `CR_0` package: 67 blocks in seven files and `PACKAGE.md`. The analyst first read the RI-2 answer shapes not yet seen (P-2, P-4, B-1 to B-3, C-2, C-4, T-1), and found `crypto_wallet`'s C-2 that derives an Ethereum address. Every block parses with RI-2's own reader, no id repeats, and every RI-2 question has a source or is rightly empty. Writing the package settled three details: the account's identity is an identifier the service assigns, in CP-1's form; one computation works out the handle and the fingerprint; RN-12 waits for `CR_1`, because its given state needs KYC's stages. The owner deleted the retired templates (D-22), and asked for a folder for each change (D-23) | Analyst, with the owner | `web_wallet/dossiers/cr_0/package/`; D-22; D-23; D-12, D-20 status; README; `SPEC_PACKAGE_FORMAT.md` §4; the template's path | Test each block with the receiving system's own reader as you write it. A run case whose given state a later change brings belongs to that change |
| M-20 | The analyst built `pgspec-ri1-engine/take_2/project.py`. It loads RI-2's own ledger reader and template, regroups the package's blocks by question, writes each answer in one canonical form and reads it back, and writes the decision log. Its runs found, in order: a defect of its own (a heading pattern that ran across lines); a format gap (a C-1 item merges RC and LC blocks with different labels, and RI-2 gives an item one origin); 32 findings from RI-2's ledger check (inputs not defined as terms, a computation reading state, patterns with groups); and, with RI-2's kind contracts, four more (three stages neither final nor left, a computed value named unlike its field). Fixing them corrected a premise from the hand-drawn model: RI-2 keeps a record whose lifecycle sits in a field, so a final stage never removes an account. The package now projects to a ledger that passes RI-2's full check, with every kind contract and the ledger laws: 0 findings, 24 of 24 questions, 54 log entries. Two runs give the same bytes. Refinements for the owner in Q-7 | Analyst | `project.py`; the take-2 engine README; package blocks RC-1, RC-2, LC-1 to LC-3, CP-2, RU-2 to RU-4, WF-1, RU-10, TM-17 to TM-20; `PACKAGE.md`; `SPEC_PACKAGE_FORMAT.md` §7, §8; `domain_model.md` | Run the receiving system's own checker, with all its laws, on the first projection. It finds what reading the format never will, including premises the analyst carried in from a sketch |
| M-21 | The owner accepted Q-7 to Q-9 (D-24 to D-26). The analyst applied them: DN-10 gains the request for a limit on bulk registrations, `values.md` separates governed values from operational settings, and the format records one origin for each item and the additivity of a stage made non-final. The analyst built `pgspec-ri1-engine/take_2/check.py`, which writes the check report: the trace both ways down to each example, term, status, field and name; the state-by-event check and matrix; run cases; labels and defaults; package-only blocks; the extension test; and the projection through RI-2's full check. Its first run found one gap: Q11 reached no block, so DN-2 now traces to it. The `CR_0` package then gave 0 problems and 3 expected notices, and the same report on a second run. A copy with five planted defects gave all five problems. The owner asked which tools turn the problem statement into the package, and whether those steps are deterministic and worker-neutral: Q-10 | Owner, then analyst | D-24 to D-26; `check.py`; the take-2 engine README; DN-2, DN-6, DN-10; `values.md`; `SPEC_PACKAGE_FORMAT.md` §4, §7; `PACKAGE.md`; Q-10 | Prove a checker with planted defects before trusting a clean report. A check that finds nothing has shown only that it ran |
| M-22 | The owner accepted Q-10 (D-27). The analyst built `pgspec-ri1-engine/take_2/draw.py`, which draws five views from the blocks alone: the records as an ER diagram, each record's lifecycle, the domain map, the rules and the run cases. Each view is Markdown with Mermaid blocks, because a rendered image is not byte-stable and the check must compare exactly; GitHub draws the Mermaid. Every Mermaid block of `CR_0` renders with Mermaid's own tool. `check.py` now draws the views again and compares them: a view edited by hand, a missing view and an extra file each gave a problem. The `CR_0` package gives 0 problems and 2 notices. The owner asked whether the flow from statement to snapshot can be simplified, and parked it: Q-11 | Owner, then analyst | D-27; `draw.py`; `check.py`; the take-2 engine README; `web_wallet/dossiers/cr_0/package/views/`; `PACKAGE.md`; `SPEC_PACKAGE_FORMAT.md` §4; Q-11 | Choose the form of a produced view by what its check must compare. A check needs text it can compare exactly |
| M-23 | The owner accepted the `CR_0` package (D-28). The analyst built `pgspec-ri1-engine/take_2/scaffold.py`, which writes from the problem statement alone the blocks its tables and lists fix, keeps the statement's words, and marks each field it cannot fix as `~`. `check.py` now refuses a `~`: the raw scaffold of `CR_0` gives 61 problems, 45 of them unfilled fields. The scaffold is deterministic. Compared with the accepted package: of 71 blocks, 3 are identical to the scaffold, 31 were scaffolded and then filled, and 37 needed judgment from the start. The comparison found that the analyst had reworded all 15 of the statement's term meanings: Q-12 | Owner, then analyst | D-28; `scaffold.py`; `check.py`; the take-2 engine README; `PACKAGE.md`; Q-12 | Generate what the business's own tables fix before drafting. The comparison shows where the drafter's hand changed the business's words |
| M-24 | The owner wanted no `CR_0` work deferred to `CR_1` while in development. The analyst confirmed that nothing from `CR_0` had reached RI-2, and proposed keeping `CR_0` open until the first RI-2 build. The owner agreed, and chose to move RN-12's example out of `CR_0` (D-29). The analyst set the 15 statement terms to the statement's words with the scaffold's own reader, retired RN-12, deleted the superseded model, replaced the format document's sketch, and brought the template in line. The package then gave 0 problems and 1 notice, 70 blocks, digest `ef4e6c365335f0a7…`; its projection passes RI-2's full check with 55 log entries; and the scaffold's terms and run cases match it exactly | Owner, then analyst | D-29; Q-12; `problem_statement.md` Q9, Q10; the package's terms, run cases, DN-2, `PACKAGE.md` and views; `SPEC_PACKAGE_FORMAT.md` §8, §9; the template; `domain_model.md` and `model/`, deleted | Fix a defect where it was made while nothing downstream depends on it. Defer only what truly belongs to a later change |
| M-25 | The owner asked whether normative implies authoritative. The analyst set out the chain: everything from the package down is normative, and each derived artifact is normative only by exact derivation; intent, design and operation are each held in one place. The owner put it from the development side: the package is the source of every normative artifact, configuration-managed as source code is (D-30). The owner accepted the revised `CR_0` package again (D-31) | Owner, then analyst | D-30; D-31; D-28 status; `PACKAGE.md`; `SPEC_PACKAGE_FORMAT.md`; the take-2 README | Name the one artifact a team maintains, and let every other artifact be built or read. A fix then has one place to go |
| M-26 | The analyst built `pgspec-ri1-engine/take_2/compare.py`, which matches two packages' blocks by what they are, never by id, and scores each pair as identical, the same in RI-2, or different, with the fields named. It adds the structure both packages hold and, for each shared example, whether they give the same outcome and message. On `CR_0`: the package against itself agreed 70 of 70; a copy with renumbered ids and five planted differences gave exactly the five, once a second pass paired a rule whose message, its matching key, had changed. The blind re-draft that D-27 calls for needs a fresh worker who cannot see the accepted package: Q-13 | Analyst | `compare.py`; the take-2 engine README; Q-13 | Match by meaning when comparing two workers' output. Ids measure only who numbered first |
| M-27 | The owner asked about a package's membership and signature, as a Merkle tree like the snapshot's, and parked it. The analyst read RI-2's snapshot design: a Merkle tree whose root digest is the identity, canonical JSON and SHA-256, prose that changes no digest, and an Ed25519 signature beside the snapshot that changes no identity. The analyst proposed the same scheme for packages, with a signed git tag in place of a signature library, and a refactor first: Q-14 | Owner, then analyst | Q-14 | Reuse the scheme the receiving system already trusts. Two seals that differ are two things to verify |
| M-28 | The blind re-draft ran (D-32). A fresh worker drafted 86 blocks from the statement, the scaffold's draft and the format, and its package passes `check.py` with 0 problems; the analyst reran the check and confirmed the worker left the tools untouched. `compare.py` against the accepted package: by behavior the drafts agree almost entirely, with the same operation, inputs, event and actor, the five S1 and S2 rules with character-for-character the same conditions and messages, and the same design for keeping email addresses apart, found apart. They differ in names, in where domain-wide policy sits, in one slip (required fields that forgetting erases), in a more private handle record, in five extra run cases, and in two choices the statement leaves open. The raw measure, 24 of 106 blocks, weighs wording like behavior. The worker read RI-2's implementation to learn the block shapes, which the owner questioned. Evidence in `web_wallet/dossiers/cr_0/blind_redraft/`; fixes in Q-15 | Fresh worker, then analyst | `web_wallet/dossiers/cr_0/blind_redraft/`; Q-15 | A blind re-draft shows what the statement leaves open and what the format allows two ways. Score behavior apart from wording, or agreement hides |
| M-29 | The owner accepted Q-15 (D-33). The analyst added three rules of form to `check.py`, the behavior measure to `compare.py`, and the new tool `schema.py`, which writes `SPEC_PACKAGE_SCHEMA.md` from RI-2. `check.py` at first skipped the blind draft, which had no statement beside it; with the statement copied in, it found the blind draft's four required fields that forgetting erases. The analyst revised `CR_0` under D-29: the success outcome renamed, issued handles in place of handle series, six run cases added, and the statement's answers on keeping and comparing entries and on the handle's form. `CR_0`: 77 blocks, 0 problems, 1 notice, 62 log entries. Against the blind draft, all 11 paired run cases now agree, and 46 of 106 blocks agree in behavior, up from 38 | Owner, then analyst | D-33; `check.py`, `compare.py`, `scaffold.py`, `schema.py`; the engine README; `SPEC_PACKAGE_FORMAT.md`; `SPEC_PACKAGE_SCHEMA.md`; the template; the `CR_0` statement and package; `blind_redraft/`; the workspace `CLAUDE.md` | Turn each difference between two workers into a rule, a check or a question, and measure again. A check proven on one package may skip another; run it on both |
| M-30 | The owner accepted the revised `CR_0` (D-34), and a second blind re-draft ran with RI-2 off-limits (D-35). The fresh worker read only the statement, the template, the format, the schema, the scaffold's draft and the tools, and the analyst confirmed the tools unchanged. Its 74 blocks pass `check.py` with 0 problems and 3 notices, and RI-2's ledger check with 0 findings. Rules of form (a), (b), (c) and (h) all held. Against the accepted package: 31 of 96 blocks agree in behavior, 6 of 12 run cases give the same outcome, and 12 of 12 show the same message. The count did not rise, because it weighs names: the six differing outcomes differ only in name, and the email record is `email fingerprint` in both blind drafts but `email claim` in the accepted one. The worker learned eleven block shapes and values by trial, because the schema leaves them out, and found two places where the statement says two things. Evidence in `web_wallet/dossiers/cr_0/blind_redraft_2/`; fixes in Q-16 | Fresh worker, then analyst | D-34, D-35; `blind_redraft_2/`; Q-16 | A rule of form holds once it is written down. Whatever the format still leaves to choice, such as an outcome's name, two workers choose differently. A schema is complete only when a worker needs nothing beyond it |
| M-31 | The owner accepted Q-16 (D-36). The analyst read RI-2's kind contracts and generators for the facts the schema lacked, and found that fix (b) is RI-2's own rule, not a choice: its case generator expects `refused`. `schema.py` now draws every closed list and states nine facts with their sources. `check.py` gained two rules of form, a trace for later examples, and the ledger check's error output; four planted defects each gave their problem, and the new checks refuse the second blind draft's two refusal names. `compare.py` pairs names: on a copy with two records, a stage and a link renamed, it paired all four. The analyst revised `CR_0` under D-29: 76 blocks, 0 problems, 3 notices, RI-2's ledger check 0 findings, 59 log entries. Against the second blind draft: 33 of 89 blocks agree in behavior, 36 once names are paired, and all 12 run cases once names are paired | Owner, then analyst | D-36; `schema.py`, `check.py`, `scaffold.py`, `compare.py`; the engine README; `SPEC_PACKAGE_SCHEMA.md`; `SPEC_PACKAGE_FORMAT.md`; the template; the `CR_0` statement and package; `blind_redraft_2/` | Read the platform before naming a rule a choice: what looked like taste was RI-2's requirement. A schema is drawn from the platform's own lists, so it stays true when the platform changes |
| M-32 | The owner accepted the revised `CR_0` (D-37), and a third blind re-draft ran (D-38). The analyst confirmed the tools unchanged and no stray files, and reran `check.py`: 80 blocks, 0 problems, 3 notices, RI-2's ledger check 0 findings, 65 log entries. Against the accepted package, all 12 paired run cases give the same outcome as written, up from 4 of 8 and 6 of 12; the worker chose the same three outcomes, inputs, event, actor, account and email fingerprint records, and the five rules in the same order. No message agrees: the worker wrote each under `shows.status`, which RI-2's case generator does not read, and `check.py` passed it because it never runs a case through its rules. The worker still learned seven things by trial: two crashes in `check.py` and `draw.py`, which the analyst reproduced, answer shapes the schema does not show, and two format rules. Evidence in `web_wallet/dossiers/cr_0/blind_redraft_3/`; fixes in Q-17, the milestone in Q-18 | Fresh worker, then analyst | D-37, D-38; `blind_redraft_3/`; Q-17, Q-18 | When behavior converges, what is left is not judgment but shape, and a machine catches shape better than another worker. A check that never runs the cases lets a well-formed wrong case through |
| M-33 | The owner accepted Q-17 and Q-18 (D-39, D-40). The analyst built the run-case runner into `check.py` with RI-2's condition language, shape refusals into `project.py`, worked shape examples into `schema.py` from RI-2's six domain ledgers, and the two format rules. Planted defects: a wrong outcome and a wrong message each gave their problem; a text `shows` and a `from: ~` each gave a refusal naming the block, with exit 1 from `check.py`, `draw.py` and `project.py`. On the blind drafts the runner refuses the third's eight `shows.status` cases and the second's six misnamed refusals; the first passes. On `CR_0` itself it found three cases that described a 101-letter name in words, which RI-2 would have refused; `CR_0` is revised under D-29: 76 blocks, 0 problems, 3 notices, RI-2's ledger check 0 findings. Against the third blind draft, all 14 paired run cases agree | Owner, then analyst | D-39, D-40; `check.py`, `project.py`, `schema.py`; the engine README; `SPEC_PACKAGE_SCHEMA.md`; `SPEC_PACKAGE_FORMAT.md`; the `CR_0` package; `blind_redraft_3/` | Run the examples, do not just read them. Three cases the owner had accepted twice were wrong, and only running them showed it |
| M-34 | The owner accepted the revised `CR_0` (D-41) and asked for Q-3 and a clean-up. The analyst walked the newborn identity case through the statement, the package and RI-2 on paper (`GENESIS_OUTSIDE_EVENT.md`): a facility's notice is a request from an outside system that the platform identifies, so it is an actor calling the genesis intent. Every step holds; only two template phrases say "user" where a system sends. The hard cases after genesis fall to Q-4 and to the domain that needs them, with one RI-2 gap named: a reply that arrives later. The analyst confirmed that git holds every file of the three blind folders, removed them (D-42), and wrote `BLIND_REDRAFTS.md` in their place | Owner, then analyst | D-41, D-42; Q-3; `GENESIS_OUTSIDE_EVENT.md`; `BLIND_REDRAFTS.md` | Walk a hard case through every layer before adding a concept. The outside event needed none: RI-2's actor already covers a system that calls |
| M-35 | The owner accepted Q-3 (D-43) and asked to start the RI-2 changes, noting each touch on the standard's `v2-draft` without fixing it. The analyst read RI-2's `CLAUDE.md`, its newest SOTU and its runtime and store, and wrote the plan, `RI2_CHANGES_FOR_CR_0.md`, before any RI-2 edit, as RI-2's rules ask. Two needs are already met or nearly: the trail's time is in every request-log entry, and only the events announced are missing. Six changes are proposed, R-1 to R-6, five with a note for the `v2-draft`. No RI-2 file has changed | Analyst | D-43; `RI2_CHANGES_FOR_CR_0.md`; Q-19 | Read the platform before planning a change to it: one need was already met, and another is a promise of the standard (EV-18), which is the owner's to change |
| M-36 | The owner accepted Q-19 (D-44), and R-4 ran first. Diagnosis: the runtime is the only writer of the request log; `run-cases` is its only checker, and already checks each entry's operation, outcome, changes and absence of content. The change: an entry keeps `announced` when its run announced events, and `run-cases` requires the entry to name exactly those events. `cargo test` passes; RI-2's regression, scratch mode, gives 219 passed, 0 failed, genesis unchanged. A runtime that drops the events fails 6 of 40 `book_library` cases and 6 of 30 `crypto_wallet` cases with the new message; restored, all pass. Recorded in RI-2's SOTU. Only `pgc-ri2-execution` and RI-2's SOTU changed | Analyst | D-44; R-4; `pgc-ri2-execution/crates/runtime/src/lib.rs`, `crates/checks/src/run_cases.rs`; RI-2's `doc/SOTU.md` | Prove a new check by breaking what it guards: a check that never fails proves nothing |
| M-37 | The owner asked for R-1's plan. The analyst read RI-2's host, its design decisions D22, D23, D32 and D40, its platform capability modules and ledger, and its dependencies. A transform imports nothing, and the platform reaches the world only through doors, so the keyed hash fits best as a third door. The plan, with three options, the changes in each repository, the genesis reseal it causes and its proof, is a section of `RI2_CHANGES_FOR_CR_0.md`. No RI-2 file has changed | Analyst | Q-20; `RI2_CHANGES_FOR_CR_0.md` | Fit a new capability to the platform's own pattern before inventing one: RI-2 already had the door, the secret's place and the hash |
| M-38 | The owner accepted Q-20 (D-45), and R-1 was built in RI-2 as D47. Platform ledger C14 asks for keyed hashing; both platforms answer yes; the capability map implies `PBCS_KEYED_HASH`, which serves `keyed_hash`. Its crate builds module `d881caf4…` on both platforms. The host computes HMAC-SHA-256 with the domain's secret, through one primitive linked into the door's module alone, so no module holds the secret. The runtime reads the secret, the build writes it once, and checks and run cases use a stand-in secret. Proof: the HMAC meets RFC 4231 cases 2 and 6; through the door, the hashes match Python's `hmac`, escapes included; a transform that imports the door and a module that imports the primitive directly cannot start; a planted platform without C14 builds a genesis without the door. The first regression failed 41 checks: the secret's planned path, `state/<domain>/service.secret`, sat among the domain's places, and `run-cases` counted it, so the secret moved to the platform's folder, `state/platform/secrets/<domain>.secret` (D-45 amended); and `crypto_wallet`'s CR 1 named the old genesis, so it was rebased. A direct build of `crypto_wallet`'s first release overwrote its CR 1 files, and was undone before the right route. The final regression, scratch mode: 217 passed, 2 failed, the two being uncommitted seeds that regenerate equal to the working copy; 396 of 396 planted defects refused. Genesis is now `a6740b96…`. Recorded in RI-2's SOTU, `DESIGN.md`, runbook and architecture | Analyst | D-45; R-1; RI-2 D47; five RI-2 repositories | A failing test that names an unexpected neighbour shows a design flaw, not a test to adjust: the secret did not belong in the domain's folder. Fix the design, then recount only what truly grew |
| M-39 | The owner committed R-1 in five RI-2 repositories and ran `regression.sh --clean`: 580 passed, 0 failed, on genesis `a6740b96…`, with 396 of 396 planted defects refused and no regenerated file differing from its committed bytes. Every RI-2 repository is clean after the run. RI-2's SOTU records it | Owner, then analyst | R-1; RI-2's SOTU | Let the platform's own clean rebuild be the last word: it regenerated everything from nothing and changed no committed byte |
| M-40 | The owner asked for the four rules (D-46) and the scratch probe. RI-2's build ran on a scratch copy of `web_wallet` through stage 4, the behavior seal, with no repository touched. Four findings stopped it, each fixed in the scratch copy only: (1) RI-2's generator takes `unique_within: the service`, while its ledger check also passes `service`, which our schema taught; (2) RI-2's ingress needs an authorization message, and the generator crashed without one; (3) a domain that keeps state needs `CASE_REQUESTS_<DOMAIN>.md`, each case's starting state restated as earlier requests, which take-2 has no way to write; (4) RI-2's coverage law wants every check to refuse some case: RU-4, the last name's length, had no case, and an authorization of `true` can never refuse. Then RI-2 sealed `web_wallet`'s policy `77739791…` and behavior `b562d82c…` on genesis `a6740b96…`. Its workflow runs the check, a computation for the handle and fingerprints, and a store side effect that ends `new user registered` or `refused, email address in use`. Stage 5 waits on the keyed-hash door's domain side (the computation came out a pure transform), the next handle number (R-3) and the address form (R-2), and on the components' Rust source | Analyst | D-46; Q-21; the scratch probe | Build early, in scratch: four of the package's assumptions were wrong, and every one was cheap to find before anything entered a repository |
| M-41 | The owner accepted Q-21 (D-47), and the analyst applied its six fixes. **Package:** `unique_within: the service`; the authorization `actor.name != ''` with `refuses_with: Registration is not available.`; AC-1 `sample_name: visitor`; `after` on RN-2, RN-3, RN-4, RN-7 and RN-13; RN-19, a last name of 101 characters; RN-20, a request with no caller's name. 78 blocks. **Engine:** `project.py` writes `CASE_REQUESTS_<DOMAIN>.md`, equal to the hand-written probe file; `check.py` applies RI-2's coverage law and checks `after` and `sample_name`, and reports a projection refusal as a problem rather than crashing; `scaffold.py` asks for `sample_name` and `refuses_with`; `schema.py` draws the `unique_within` spelling from RI-2's code and states three new facts. **RI-2:** one `unique_within` rule in `model_view.py` for the ledger check and the generator; the behavior generator refuses a missing `refuses_with` by name. **Proof:** the check gives 0 problems, and every check refuses a case; planted defects (no `sample_name`, a missing, misordered or refused `after`, RN-19 package-only) are each refused by name; the real package, unpatched, seals through RI-2's stage 4; planted RI-2 defects are refused at stages 1 and 2; RI-2's scratch regression gives 219 passed, 0 failed, and only the generator digests in the derivation records change. The first RI-2 fix was half done: the ledger check still passed `service`, and only a planted defect showed it. Rereading the format then found that WF-1 now mixes the statement's words and the analyst's message under one label: Q-22 | Analyst | D-47; WF-1, AC-1, RC-1, RN-2 to RN-4, RN-7, RN-13, RN-19, RN-20; RI-2 tools; Q-22 | Prove each fix with a planted defect, not only the passing case: the passing probe hid a half-done fix. One rule in one place beats two copies kept in line |
| M-42 | The owner committed D-47's work, ran RI-2's `regression.sh --clean` (580 passed, 0 failed, genesis `a6740b96…`), and accepted Q-22 (D-48). The analyst added S0 to the statement's Q4 table and its order, mapped it in WF-1's `statuses`, moved RN-20 to `from cr_0 Q4` with `decision`, and asked for the status in the template's Q4. `check.py`: 0 problems, 3 notices; the views are unchanged. The owner asked why `web_wallet` has not run. Checking found that R-1, marked done, built only its platform half: RI-2's domain template and generators have no way for a C-2 computation to use the secret, so the probe's fingerprint computation came out a pure transform. The plan and §4 now say so | Analyst | D-48; the statement's Q4; WF-1, RN-20; the template | A refusal the business never worded is a gap in the statement, not the analyst's to fill: ask the template for it. Mark a change done only when every part its plan lists is built |
| M-43 | The owner accepted `CR_0` (D-49) and asked for R-1's domain half with its plan. Diagnosis: the runtime, the host, the checker and stage 5 already handle a keyed side effect; the gap is the ledger, the side-effect kind contract, whose `effect` has no keyed form, and the generator, which writes every computation as a transform. A side effect links one door, so the fingerprint step cannot also read the issued handles, which shapes R-3. The plan is in `RI2_CHANGES_FOR_CR_0.md`, and Q-23 asks for approval. Nothing in RI-2 is changed yet | Analyst | D-49; Q-23; `RI2_CHANGES_FOR_CR_0.md` | Diagnose from the runtime outward: most of the path existed, and the one contract that lacks a word decides the size |
| M-44 | The owner accepted Q-23 (D-50), and the analyst built R-1's domain half in RI-2 (its D48). **RI-2:** `reads_only` takes two closed phrases, and the ledger check refuses others; the side-effect kind contract gains `effect: {reads: domain_secret}` and a law in each direction; the generator writes a computation that reads the secret as a side effect that imports `keyed_hash`, and refuses one at stage 2 when the platform offers no door; `generate_behavior.main` now passes an injected baseline on, a small defect the planted test found; three planted defects join the regression; genesis is resealed, `3ed69b61…`, and `crypto_wallet`'s CR 1 is rebased. **Take-2:** CP-2 says `reads_only: its inputs and the domain's secret`; `project.py` writes a lifecycle stage as the store holds it, `awaiting_review`, a defect only the run cases could show; `schema.py` lists the two phrases. **Proof:** RI-2's scratch regression; a scratch fixture of `CR_0`, with the handle number fixed at 0001 in place of R-3, three cases needing a second number left out, and three required fields made optional, built through stage 7: "web_wallet is complete", 14 of 14 run cases pass, and each created record holds the exact fingerprint Python's `hmac` gives with the stand-in secret; neither secret appears in any snapshot, record or evidence; the generator refuses the computation on a baseline without the door. The real package's probe makes the computation a keyed side effect and seals through stage 4. `CR_0`'s package digest moves to `faae9bbf…` for CP-2. The fixture found Q-24 | Analyst | D-50; RI-2 D48; CP-2; `project.py`; Q-24 | Build the fixture to the last stage: stages 5 to 7 found three defects that stage 4 never could, and none of them was R-1's |
| M-45 | The owner's `regression.sh --clean` after the D48 commits gave 535 passed, 42 failed, all for `collatz_conjecture`. Diagnosis: the run began at 21:15:14 and deleted every generated file; at 21:16:03 the `pgc-ri2-domains` commit ran a second time, as `e7ca64f`, and its `git add -u` recorded 292 generated files of four domains as deleted, since the run had not rebuilt them yet; a second `--clean` began at the same second, deleted the files again, collatz's among them, and stopped. The first commit, `07b18c5`, is right, nothing was pushed, and every file on disk equals `07b18c5`'s. The analyst gave the commands to drop `e7ca64f`, restore collatz's files and run `--clean` alone. With the owner's leave, the analyst ran the two repair commands. The owner's `--clean` alone then gave 580 passed, 0 failed, on genesis `3ed69b61…`, changing no committed file. R-1 is complete | Analyst | RI-2 `pgc-ri2-domains` `e7ca64f`; the regression | `--clean` deletes and rebuilds the generated files in the working tree: run it alone, and commit only after it ends |
| M-46 | Under D-53, the analyst diagnosed R-2 and R-3 together, and planned them with R-7 (`RI2_CHANGES_FOR_CR_0.md`). R-3 cannot keep CP-2 as it was: the handle fingerprint hashes the whole handle, so it needs the number before hashing, and no step can both hash and read the store. The default makes the store number the issued handles within a names part fingerprint, and the account link to its issued handle. Its package changes are listed in the plan | Analyst | D-53; R-2; R-3; R-7; RC-1, RC-3, CP-2 | Trace each value to the one step that can make it: a value that needs both the secret and the store needs two steps, or a store that does the second half |
| M-47 | Under D-53, the analyst built R-2, R-3, R-5 and R-7 in RI-2 (its D49 to D52) and `web_wallet` on them. **RI-2:** a keyed address the store assigns; a field the store numbers within a key, with law S7; fixed values at creation; execution records chained through `previous`, with a walker; the template's C-1 and O-1 lines; genesis resealed `ab80f098…`; `crypto_wallet`'s CR 1 rebased; six planted defects and three chain checks. **The build found three things:** the store's identity check read a whole number as empty text (fixed, D50); writing `none` as the first record's link failed a content check, because `none` was one case's own request value (the first record now leaves the field out); and a record refuses `0x` before hex digits, so the stored address leaves out `0x`, as `crypto_wallet` does, and a reader writes it in front. **Package (D-29, D-52):** RC-1's identity is a keyed address, without the address and handle fields; RC-3 is numbered within its names part fingerprint; LK-2, the account holds its issued handle; CP-2 gives the two fingerprints; WF-1 sets `account kind` and `use`; BD-1 binds the two capabilities. **Proof:** RI-2's scratch regression, 222 passed, 0 failed, 403 of 403 planted defects; `web_wallet` in `pgc-ri2-domains/`, outside the regression, "web_wallet is complete", 17 of 17 run cases; by hand, two John Smiths get issued handles 1 and 2 at addresses an independent Python reproduces, three refusals show their statuses, a registration through the web page is stored, and the chain holds 6 records. Q-25 is open | Analyst | D-53; RI-2 D49 to D52; RC-1, RC-3, LK-2, CP-2, WF-1, BD-1; Q-25 | Run the real thing by hand after the green build: the content check and the `0x` refusal were rules no plan named, and only real values met them |
| M-48 | The owner committed RI-2 and ran `regression.sh --clean`: 583 passed, 0 failed, on genesis `ab80f098…`. The analyst rebuilt `web_wallet` by runbook §7b to the same executable snapshot `5571b62d…`, and every RI-2 tree stayed clean. The owner asked why the milestone took so long. The analyst's account: six of seven RI-2 needs were new platform features, each resealing genesis; the package ran in RI-2 only after four acceptances, and running it found required fields no step fills (Q-24), which reworked the package (D-52). The owner asked whether `crypto_wallet` is still needed; the analyst found it the only domain past a first release (Q-26, D-55) | Owner, then analyst | D-55; Q-26; `SOTU.md` | Run the thinnest slice end to end before measuring a specification any other way: clarity checks cannot find what only execution finds |
| M-49 | The owner proposed two ways to move drafting judgement to the owner: a problem seed in tabular form, with blanks and requests to rewrite, and a machine-readable table under each line of the statement. The analyst counted `CR_0`'s judgement: 17 of 80 blocks are `accepted default`, all of them domain rules, terms, records, lifecycles or links, and 8 of 20 run cases (RN-13 to RN-20) come from prose rules that the statement gives no example for. The analyst proposed combining the two ideas; the owner added a separate clarifying step, and asked that defaults not invite acceptance without engagement. The owner accepted Q-27 to Q-30 and settled one statement and one YAML package (D-56 to D-59). The owner found the statement copied into RI-2, and the analyst removed it (D-60); RI-2's build reads only the ledger and the decisions | Owner, then analyst | D-56 to D-60; Q-14; D-30 | Judgement hides where a worker turns prose into structure. Put that step in front of the owner, line by line, and keep the rest mechanical |
| M-50 | The proof began with step 1 (D-59). The analyst built `number.py`, which numbers every line of a problem statement `Q<n>.<m>` and never renumbers, and numbered a copy of `CR_0`'s statement in `web_wallet/proof/`: 123 lines; a second run numbers none; without the numbers the copy equals the statement byte for byte; a planted repeat and a misplaced number are refused, and a new line takes the next free number. The analyst read the statement against frozen `CR_0` and wrote `proof/CLARIFY.md`: one wording item, seven precision items, seven completeness questions and one conflict, the last of which answers Q-25. The tier A items give options and consequences, and no default; where `CR_0` already answers, the item says so as a fact. The analyst applied D-56 to D-58 to both READMEs, the format and the template | Analyst | `number.py`; `proof/problem_statement.md`; `proof/CLARIFY.md`; Q-25 | Reading a settled statement against the package it produced finds what the statement never said: here, every `accepted default`, and a line the package contradicts |
| M-51 | The owner answered all sixteen items (D-61), asked the analyst to pick the simpler design for two (D-62), and asked that the worker clarify in the statement itself and remove `proof/` (D-63). The analyst taught `number.py` to skip `Clarify` tables, numbered the original statement, which got the same 123 numbers as the copy, and applied the answers: 17 new lines, and three `Clarify` tables for what the answers imply. `check.py` and `scaffold.py` now read the statement without its numbers and its `Clarify` tables. `check.py` on frozen `CR_0`: 80 blocks, 1 problem, 3 notices; the problem is that eight of Q10's 19 examples trace to no run case. The scaffold writes 47 blocks, with 19 run cases and 20 terms. The analyst removed `proof/` | Owner, then analyst | D-61 to D-63; Q-25; `number.py`; `check.py`; the `CR_0` statement | Write a tier A option as what the business sees, never as how the record holds it: the owner could not judge C-2 and X-1, whose options spoke of fingerprints and plain forms |
| M-52 | The owner asked whether the problem statement is done, set out the path to `baseline-1` (D-65), and allowed a clean-up (D-64). The statement is not done: four `Clarify` rows wait on the owner, and then the sign-off. The analyst raised one method question for step 2, the form of the tables, and confirmed the tag `take-1` holds take-1 before removing `take_1/` from both repositories | Owner, then analyst | D-64; D-65; the workspace `CLAUDE.md`; `spec-sotu` | Check that the backup holds the thing before deleting it: the tag kept take-1 at older paths, which a path check alone would have missed |
| M-53 | The owner accepted the analyst's recommendations on the four `Clarify` rows and on Q-31, and signed the statement (D-66, D-67). The analyst removed the answered `Clarify` tables and wrote the handoff. `check.py` on frozen `CR_0`: 80 blocks, 1 problem, the Q10 trace D-63 expects; `number.py --check`: 140 lines, 0 problems | Owner, then analyst | D-66; D-67; Q-31; `SOTU.md` | Close a step with one sweep once every item holds an answer, and leave no `Clarify` table behind |
| M-54 | The owner asked for the YAML consolidation in one sweep (D-68, D-69). The analyst saved the frozen projection, moved the 80 elements into the statement under 20 lines with a one-off script, and applied D-61's and D-62's answers. `generate.py` writes `package.yaml`, 80 elements, digest `cdbdc1bd…`, read back equal. `check.py`: 0 problems, 3 notices. The ledger diff against frozen `CR_0` shows only the three answers and the signed wording. Six planted defects: an id twice, a wrong key, an unknown label, a line the statement lacks and an example with no case were each refused by name; an unclosed list read as text, and RI-2's ledger check and the views caught it. RI-2 in scratch, then live: 17 of 17, snapshot `75ed835c…` both times; by hand, `john.smith` 1 and 2 and `mary-ann.smith` 1, a repeated email address refused, the chain whole. The analyst retired the block package, `scaffold.py` and `compare.py`, and rewrote the format, the template's header and the READMEs | Owner, then analyst | D-68; D-69; Q-32; `generate.py`; `check.py`; `project.py`; RI-2 `web_wallet` | A table cannot hold what nests; put the machine part in the form the reader already trusts, and keep the owner's part in prose |
| M-55 | The owner cut `baseline-1` and opened `dev/2`, then asked for `main` without commit history. The analyst found `main` already two commits, the empty start and the squash, with exactly `dev/1`'s tree, and `dev/2` on it with no commits of its own; the history the owner would see sits on the remote, which holds `dev/1`, `dev/2` and `take-1`. The owner chose to stay private and give `main` one commit per baseline that states its scope (D-70). The analyst gave the commands that rebuild `main` as that commit, move the tag, and move `dev/2` onto it without touching the working tree | Owner, then analyst | D-70; the workspace `CLAUDE.md` | Look at a branch before rewriting it: `main` was already clean, and the history the owner meant was the remote's |
| M-56 | The owner asked to remove the `take_2` folder level on `dev/2` (D-71). The analyst moved the files up in both repositories, merged the two READMEs into the roots, and rewrote the paths in the tools' usage text, the template, the format, the workspace `CLAUDE.md`, the `spec-sotu` skill and the SOTU. From the new layout: `number.py --check` 140 lines, 0 problems; `generate.py` 80 elements, digest `cdbdc1bd…`, unchanged; `check.py` 0 problems, 3 notices; the schema, the views and the statement are the same bytes as before the move; and the projection still equals RI-2's committed dossier | Owner, then analyst | D-71; both READMEs; the workspace `CLAUDE.md`; `spec-sotu` | Prove a move by bytes: compare every moved file with its committed self, and the projection with what RI-2 holds |
| M-57 | The owner asked whether moving the ledger's creation into PGSpec-RI1 left dead code or duplicates in RI-2 (D-72). The analyst listed RI-2's tools and found none that writes a domain ledger; every `ledger.py` command and `answer.py` has a user in the build, the regression, the runbook or the orchestration sheets. The duplicates were across the two repositories: the R-1 to R-7 plans, which RI-2's `DESIGN.md` now records as D47 to D52, and the runbook's path to the old `take_2` folder | Analyst | D-72; `RI2_CHANGES_FOR_CR_0.md`; RI-2's runbook and SOTU | Before calling code dead, find who calls it: the authoring aids still serve RI-2's own ledgers |
| M-58 | The analyst drafted collatz's statement (D-73) from its ledger and the 50 quotes in its decision log: one workflow, six statuses S0 to S5 with the name checked first, the result log as what the service writes out, 11 terms and 24 examples. `number.py` numbers 87 lines. The draft found two gaps: the template asks for an activity trail, which collatz's owner declined before D-19, so a `Clarify` table asks; and Q8 had no row for a public name that its pattern cannot give, so the template gains one. The loop example runs only with a planted defect, which the package step must express | Analyst | D-73; the collatz statement; the template | A second slice tests the template as much as the domain: draft from the old answers, and the questions that do not fit show |
| M-59 | The analyst finished collatz's rehost (D-74) in one sweep. **Statement:** cleaned and signed, 88 lines, 54 elements; `check.py` gives 0 problems and 1 notice (EV-1 has no listener), package digest `5fa0436f…`. `check.py` learns RI-2's case rule 5: in a domain that remembers nothing, a case with a `given` runs against a planted defect. **RI-2:** the projected ledger and decisions replace collatz's, and every artifact regenerates, `DBEV_SEQUENCE_COMPUTED` new; `run_cases` counts only domain records, and a trail-only case keeps nothing; five ledger defects, one case defect, one build defect and the regression's message follow the new wording. **Two finds:** the decision log confirmed list answers item by item only, so the profile, which cites B-3 and C-5 whole, did not trace; `project.py` now confirms each list as a whole too, and an empty list as a whole only. **Checks:** RI-2's `regression.sh`, scratch: 222 passed, 0 failed, 403 of 403 defects refused, 0 unplanned escapes. `web_wallet`, built in scratch: complete, 17 of 17, snapshot `75ed835c…`, unchanged | Analyst | D-74; the collatz statement; `check.py`; `project.py`; RI-2's collatz, `run_cases.rs`, defects | A ledger check that passes does not show that every artifact traces: run the release trace too. The legacy logs hid the whole-answer entries in hand-written text |
| M-60 | The owner asked whether the take-1 harvest and the RI-2 change list still serve (D-75). The analyst found each one's live part: R-6 and the standard notes, and take-1's hard cases and RI-2 gaps. These moved to §4, and both files went | Analyst | D-75; `RECORD.md` §4; `README.md`; `workspace/CLAUDE.md` | A plan document ends when its plan is built: move what stays open into the record |
| M-61 | The analyst drafted webmail's `CR_0` statement (D-79) from RI-2's ledger and its old statement: list inbox only, as genesis; open, mark and send planned as `CR_1` to `CR_3`. `number.py` numbers 75 lines. The rules changed three things: the success outcome becomes `inbox listed`, with `DBEV_INBOX_LISTED` (D-77); the activity trail joins (D-19); and the old one-change ledger becomes four changes. Two `Clarify` rows ask the owner: whether the service checks the page's form itself, and whether the name must be exactly `mailbox owner`, since today any name passes, against what the old statement claims. `number.py` now prints its usage for a path that is no file, in place of a traceback | Analyst | D-79; the webmail statement; `number.py` | Draft from the old answers, then hold each against the old prose: the gap between what a statement claims and what its rules check shows |
| M-62 | The analyst rehosted `web_mail` `CR_0` in one sweep (D-80). **Statement:** renamed, both `Clarify` rows resolved and removed, 75 lines and 37 elements; `check.py` gives 0 problems and 1 notice (EV-1 has no listener) on the first run, package digest `da53532b…`; RI-2's ledger check exits 0, 58 log entries. **RI-2:** `web_mail` sits beside `webmail`, outside the regression (runbook §7c); its module is generated, and a developer's `INPUT_SETS.json` adds a page past the end. Building it found three gaps, now RI-2's D53 to D55: an event that carries nothing announced on every unrefused run, Collatz's budget stops included, and now announces only on its own outcome; the mail server listed a page past the end as empty, though the `Clarify` row said it answers "no such page", and now it does; and `serve`'s mail page needed all four mail operations and ran as the secrets file's name, and now offers what the domain declares and runs as `mailbox owner`. **Checks:** `regression.sh`, scratch: 222 passed, 0 failed, 403 of 403 defects refused. `web_mail`, built in scratch: complete, 9 of 9, snapshot `dce1c839…`; its page lists the inbox against the stand-in | Analyst | D-80; the web_mail statement; RI-2's `web_mail`, `crates/runtime`, `crates/mail`, `crates/http`, D53 to D55 | Check a proposal's claim about the platform against the platform's code before the owner answers it: the page past the end was a guess. A first workflow alone tests what the platform assumed about a whole domain |
| M-63 | The owner transferred both repositories to RI-2's organization, deleted the old one, and created `pgc-ri2-specifications` (D-81). The analyst copied every tracked file into `engine/`, `domains/` and `doc/`, put `CLAUDE.md` and the skill at the root, and fixed every current path: both READMEs, `CLAUDE.md`, the skill, the format, and RI-2's runbook §7b and §7c, `CLAUDE.md` and `.github/ARCHITECTURE.md`. The tools needed no change: each finds the others beside it. **Checks, from the new place:** all three domains number, generate, draw and check with 0 problems; each projection equals RI-2's committed copy, and RI-2's ledger check exits 0; every view redraws unchanged. `schema.py` changes one line, the digest of RI-2's `DESIGN.md`, which D53 to D55 changed | Analyst | D-81; the new repository; RI-2's runbook, `CLAUDE.md` and architecture | Tools that find their files beside themselves move without a change: keep paths out of the tools, and in their arguments |

---

## 3. Open questions

| Id | Question | Proposed default | Blocks |
|---|---|---|---|
| Q-1 | Is the problem statement a document of its own, or the DNP's purpose and terms sections? | A short document of its own, in business language. The DNP's purpose and terms are drawn from it, and must agree with it | **Answered by D-10** |
| Q-2 | Where does the DNP go in the standard? | A revision of the domain profiles part (`6c`), in the v2 draft. A scope sheet for domains joins `profile_authoring`, beside the platform's | The v2-draft change |
| Q-3 | Does the genesis design hold for a domain whose genesis starts from an outside event? | Yes (`GENESIS_OUTSIDE_EVENT.md`). Walked on paper with the newborn identity case: the outside system is an actor that calls the genesis intent, and the platform identifies it (B-4). No new block kind, no new RI-2 question and no change to `CR_0`. The template's Q4 widens two phrases: "How does the interaction start and end?" and "The sender is told". The cases after genesis fall to Q-4 and to the domain that needs them | **Answered by D-43** |
| Q-4 | How does an event start a follow-on workflow? | **Pull from the activity trail, with a cursor for each listening workflow.** The listening workflow declares the event as its trigger; the announcing workflow never names its listeners (D-5). A platform scheduler reads the entries past each listener's cursor, and starts the listener with the event. The cursor moves in the same save as the listener's changes, so each event takes effect once. A listener run that is refused or fails is kept for review, and the cursor waits. Event-triggered runs act as a system actor. The same scheduler serves timers, such as the 7-day confirmation period. No separate publish-subscribe broker | `CR_1`, the first listener. Decide when `CR_1` opens |
| Q-5 | Is the specification package format accepted: PF-1 to PF-13 in `SPEC_PACKAGE_FORMAT.md` §12? | Accept all thirteen. PF-9 to PF-11 change the `CR_0` model, and PF-10 the statement's Q6 and Q10. PF-12 is an RI-2 change made under D-1 | **Answered by D-20** |
| Q-6 | Must existing RI-2 domains be slimmed once genesis provides services such as the activity trail? | No. Genesis services are a package concept that projects into RI-2's existing questions, so RI-2 receives an ordinary ledger. Existing domains keep working unchanged (D-1). A domain adopts genesis by a declared change, when its owner chooses. New platform capabilities, such as keyed hashing, event dispatch and timers, are additive | **Answered by D-21** |
| Q-7 | Are the project tool's refinements to the format accepted? (a) A merged item, such as a record's RC and LC blocks, takes the label with the most owner involvement, and its log entry names each block with its own label. (b) `designer_said` names the package blocks and the problem statement answers they trace to, and does not quote them. (c) A record's only stage in `CR_0` is final; a later transition out of it counts as an addition in the extension test | Accept all three | **Answered by D-24** |
| Q-8 | How is DN-6's limit on registrations made by machine or in bulk met? | It is a platform service, not a domain rule. Move it into DN-10, which projects to RI-2's P-4, "what support staff need from the platform", so RI-2 sees it as a request to its platform lanes. `CR_0` defines no mechanism. The platform's profile decides it | **Answered by D-25** |
| Q-9 | How does a change of value, such as the name length or the confirmation period, reach a running snapshot? | Two classes. **Governed values,** in VL-1, are business policy: a change is a change request through the pipeline. The package changes, the projection gives a diff that touches only the rules that hold the value, and RI-2's build rebuilds only the artifacts that changed. **Operational settings,** such as the service's secret, rate limits and bindings, belong to the platform. An administrator changes them without a domain change request. Later, rules read governed values from an O-3 table, so a value change is a one-row diff | **Answered by D-26** |
| Q-10 | How can drafting the package, the one step that needs judgment, become more deterministic and more worker-neutral? | Two tools. **A scaffold tool** writes, deterministically, the blocks the statement's own tables fix: a TM block for each Q6 term, an RN block for each Q10 example, the card's inputs from the Q4 field table, its statuses from the Q4 status table, and the names from Q8. The analyst then adds only what needs judgment, each with its label. **A blind re-draft** gives the same statement to a fresh worker, and a compare tool scores the two packages block by block, and on the run cases' outcomes. It measures how worker-neutral drafting is, as take-1's blind test did | **Answered by D-27** |
| Q-11 | **Parked by the owner.** Can the flow from problem statement to snapshot be simplified, so drafting depends less on the worker? | Shrink the judgment step, not the pipeline. (a) **Move judgment upstream to the business** (D-3): each `accepted default` in a package is a question the statement's template did not ask. `CR_0` has 13, such as the authority claim, the trail's readers and the email claim; the template can ask the general ones. (b) **Put more of the statement into tables,** which the scaffold tool (D-27) turns into blocks deterministically. (c) **One command** runs scaffold, project, draw and check, and gives the owner one report | Nothing now. Revisit after the scaffold tool and the blind re-draft |
| Q-12 | Do a package's term meanings keep the problem statement's words? | Yes. A TM block's `means` is the statement's own words, as the scaffold writes them. A rewording the analyst finds useful goes back to the business as a revision of the statement, which the next change brings. The accepted `CR_0` package stays as it is, and `CR_1` takes the statement's words | **Answered by D-29** |
| Q-13 | How is the blind re-draft of `CR_0` run, so the fresh worker cannot see the accepted package? | A fresh worker, a subagent the owner authorizes, works in a scratch folder holding only: the `CR_0` problem statement; the template; `SPEC_PACKAGE_FORMAT.md` without §8 to §11, which name the reference package and its findings; the scaffold's draft; and the tools `scaffold.py`, `project.py`, `check.py` and `draw.py`. It is told not to read the take-2 record, the trail, the SOTU or the `web_wallet` folder. Its package must pass `check.py` with 0 problems. Then `compare.py` scores it against the accepted package. The isolation rests on the instruction, and the report says so | **Answered by D-32** |
| Q-14 | **Parked by the owner.** Should a package have a sealed membership and a signature, as a snapshot does? | Yes, by RI-2's own scheme (its D5, D38, D39, D42). A Merkle tree in canonical JSON (RFC 8785) and SHA-256: one leaf for each block, holding its id, kind, feeds, trace, label, since and value, with prose and drawn views left out; one node for each part, P1 to P9; and a root naming the domain, the change, the problem statement's digest, the predecessor package's identity, and each part's digest. The root's digest is the package identity. A block belongs to the package exactly when it is in the tree, and `check.py` refuses any other. The owner's acceptance is a signature over the identity, kept beside the package: a signed git tag whose message carries it, since Python's standard library has no Ed25519, or RI-2's signer. The projection names the identity in RI-2's decision log, so every snapshot traces to a signed package. Build it after a refactor that gives the tools one shared module for loading, statements, digests and the seal | **Closed by D-58**: a generated package takes its identity from the statement's tables |
| Q-15 | Which fixes follow from the blind re-draft (`blind_redraft/README.md`)? | All nine: (a) the success outcome takes the event's name; (b) a DN block records a decision and an RU block states a condition; (c) `check.py` refuses a required field that is erased; (d) `CR_0` keeps a keyed hash of each handle given in place of the names part; (e) `CR_0` takes the blind draft's five extra run cases; (f) the template asks about trimming and the handle's form, and the statement answers; (g) `compare.py` scores behavior and wording apart; (h) the analyst's own words take `accepted default`; (i) the format carries each block's schema, drawn from RI-2's template by a tool, so an analyst never reads RI-2. (d) to (f) revise `CR_0` under D-29 | **Answered by D-33** |
| Q-16 | Which fixes follow from the second blind re-draft (`blind_redraft_2/README.md`)? | All eight: (a) `schema.py` adds every shape and value the worker learned by trial: a field's `type` values, `unique_within` values, `identity` as a list, C-2 `value` as a list and `works_out` naming a C-2 `by`, `change` on a link in `affects`, inputs read by snake_case name, the law that every input is a T-1 term, the result class words, how a rule's refusal becomes an outcome and in what order rules are judged, whether a rule reads an O-3 value, who stamps a trail entry's time, and what `same_when` cannot express. Where RI-2 has no answer, the schema says so. (b) A rule of form names refusals: every refusal a rule gives is `refused`, and each refusal of a value already used is `refused, <what is in use>`. `check.py` enforces it, and the scaffold writes it. This keeps `CR_0`'s names, which the first blind draft also chose. (c) `CR_0` renames RC-2 `email claim` to `email fingerprint`, under D-29, as both blind workers named it apart; its identity field becomes `fingerprint`, and TM-11 follows. (d) The statement's Q6 says the registered email address stays **taken** for ever, not remembered, so it no longer contradicts forgetting. (e) The template lets an example that needs a later change stay in Q10, naming the change it runs from; the package keeps it as a package-only case with `runs_from`, and `check.py` accepts that trace. `CR_0`'s RN-5 and RN-6 become package-only under D-29. (f) The template asks which characters a name may hold and whether an email address may hold a space; the statement answers that a name may hold any character, only its length counts, and an email address holds no space inside it. Both drafts already behave so. (g) `check.py` reports the exit code and error output of RI-2's ledger check when the check fails with no finding. (h) `compare.py` pairs records by identity, fields and links, and run cases by request, whatever their names, and reports differing names apart from differing behavior. Then a third blind re-draft measures again | **Answered by D-36** |
| Q-17 | Which fixes follow from the third blind re-draft (`blind_redraft_3/README.md`)? | Four: (a) `check.py` runs every run case through its operation's checks, in RI-2's order and with RI-2's own condition language: the authorization, then the rules in RU order. It refuses a case whose `then` or `shows.message` disagrees, and a case ending in `refused, …` must pass every rule. (b) `check.py` and `draw.py` name the block and field when they cannot read a block's shape, as a problem with exit 1, never a crash. (c) `schema.py` adds each answer's shape, drawn from a ledger RI-2 already builds, so `given`, `shows`, `refuses`, `affects`, `result_classes`, `says`, the B-2 answer, a creation transition and an open authorization each show an example. (d) The format states that a kind word is one token, such as `request_record`, and that a key holds no apostrophe | **Answered by D-39** |
| Q-18 | Do the blind re-drafts stop here, and what closes `CR_0` as a milestone? | Yes, they stop. Behavior has converged: every outcome agrees as written, and what remains is shape, which Q-17's checks close by machine. A fourth round runs only if the format changes. The milestone is **`CR_0` genesis, end to end**, and it closes when: Q-17's fixes are in; genesis is checked on paper against an outside event (Q-3); the RI-2 changes `CR_0` needs are made under D-1 (keyed hashing, the account address in Ethereum form, the next handle number from the store, the trail entry's time, chained execution records) and recorded in RI-2's SOTU; RI-2 builds `web_wallet`'s artifacts and genesis snapshot from the projected ledger, and runs its cases, with RI-2's other domains still passing; `CR_0` is frozen, ending D-29; and the SOTU records the milestone. Q-2, the diff tool, Q-4, Q-11 and Q-14 fall after it | **Answered by D-40** |
| Q-19 | Does the owner approve the plan for the RI-2 changes `CR_0` needs (`RI2_CHANGES_FOR_CR_0.md`)? | Yes: R-1 a keyed hash the platform offers; R-2 an identifier in a declared form, Ethereum's among them; R-3 diagnosed in the build, changed only if needed; R-4 the trail keeps what each request announced; R-5 chained execution records; R-6 keyed request entries for a domain that names personal data, with EV-18 reworded in the `v2-draft`. In the order R-4, R-1, R-2, R-3, R-5, R-6, on RI-2's `dev/4`. Each touch on the standard is noted for the `v2-draft` (Q-2), not fixed now | **Answered by D-44** |
| Q-20 | Does the owner approve the plan for R-1, a keyed hash the platform offers (`RI2_CHANGES_FOR_CR_0.md`, R-1)? | Yes: option A, a third door, `PBCS_KEYED_HASH`, which only a domain side effect that names it imports, so transforms stay pure (RI-2 D22); one secret for each domain, in `state/<domain>/service.secret`; HMAC-SHA-256 in lowercase hex, built on the `sha2` RI-2 already uses; offered on both platforms. Genesis is resealed and every domain regenerated, as D46 did | **Answered by D-45** |
| Q-21 | Which fixes follow from the scratch probe of `web_wallet` (M-40)? | (a) `CR_0` writes `unique_within: the service`, and `schema.py` takes that spelling from RI-2's generator; RI-2's ledger check should refuse `service` too, a small RI-2 fix. (b) `CR_0`'s authorization gives `refuses_with`; the schema says every authorization needs one; RI-2's generator should refuse with a finding rather than crash, a small RI-2 fix. (c) **The owner decides the registration authorization:** `actor.name != ''`, the caller gives a name, as every RI-2 domain does, with a run case for an empty name; or keep `true` and ask RI-2 to exempt an authorization that admits everyone from its coverage law. The analyst proposes the first. (d) `CR_0` adds a run case for a last name of 101 characters, and `check.py` applies RI-2's coverage law: every rule and authorization refuses some case. (e) A run case names the earlier cases that reach its starting state, `after: [RN-1, RN-2]`, and `project.py` writes `CASE_REQUESTS_<DOMAIN>.md` from the run cases and the card's `affects`, so the package stays the one source. (f) The keyed-hash door's domain side, a C-2 computation that uses the secret, comes with the build, with R-2 and R-3 before it | **Answered by D-47** |
| Q-22 | WF-1 now holds the statement's words and the analyst's authorization message, `Registration is not available.`, under one label, `decision`. The format says a block whose parts carry different labels splits into two (§2), and it has no block for an authorization apart from its card. How does the message get an honest label? | The owner adds a status to the statement's Q4 table in the owner's own words, for example S5 · The service cannot tell who is asking · "Registration is not available.". WF-1 then stays `decision`, and RN-20 traces to Q4. The template's Q4 table gains the same row for every operation, beside the two words `GENESIS_OUTSIDE_EVENT.md` widens. The alternative, an authorization that carries its own `label`, adds a key RI-2 does not read | **Answered by D-48** |
| Q-23 | Does the owner approve the plan for R-1's domain half (`RI2_CHANGES_FOR_CR_0.md`, "R-1, the domain half")? | Yes: `reads_only` takes closed words, `its inputs` or `its inputs and the domain's secret`; the side-effect kind contract gains the effect `{reads: domain_secret}` and its law, and genesis is resealed; the generator writes a keyed computation as a side effect that imports `keyed_hash`, and refuses one on a platform without the door at stage 2; the proof is planted defects in RI-2's regression and a scratch fixture built end to end; R-3's diagnosis tries the earlier-step route first, because the handle fingerprint needs the number | **Answered by D-50** |
| Q-24 | The scratch fixture (M-44) found that `CR_0`'s registration leaves three required fields empty, so RI-2's store refuses to save: the account's `account address`, its `account kind` (`personal`, statement §Q6) and the email fingerprint's `use` (`registered and current`). The workflow card sets only a record's stage when it creates one. The build also needs M-1, which binds each capability to a place, and the package has no block for it. How does `CR_0` give them? | (a) **The account address is the account's identifier, not a field:** RC-1 drops the field, and R-2 makes the store assign the identifier in the address form. (b) **An RI-2 change, R-7: a created record may take fixed values.** O-1 `affects` gives `sets`, such as `{account kind: personal}`, and the store module writes them; the card's `affects` in the package gives them. (c) **A package block kind for M-1,** `BD-n · binding`, feeding M-1, written at the build, labelled `platform constraint`. All three are package changes under D-29, made with the build | **Answered by D-52** |
| Q-25 | RC-1 keeps a `registered email address`, which registration sets to the email address entered (Q5). RI-2's store module writes a field only from an input of the same name, and `sets` (R-7) gives fixed values only, so the field stays empty at registration. It is optional, and the email fingerprint holds its keyed hash, so no rule breaks. How does registration fill it? | Leave it empty in `CR_0` and fill it in the change that first changes the current email address (`CR_1` or later), which is the first point where the two can differ. The alternative, `sets` taking a value from an input, is an RI-2 change the owner can ask for | **Answered by D-62**: the service keeps no plain registered email address |
| Q-26 | Does RI-2 still need `crypto_wallet`, now that `web_wallet` redesigns the wallet and the regression is slow? | Keep it until `web_wallet`'s `CR_1` takes over its change-request checks, then retire it in RI-2. It is the only domain that tests a release after the first | **Answered by D-55** |
| Q-27 | How does the worker move judgement into the owner's hands when drafting from a problem statement? | Tier A, no default. Recommended: five steps, with clarify and tabulate as separate deliberate steps, each closed by the owner's sign-off | **Answered by D-56** |
| Q-28 | When does a question carry a default? | Tier A, no default. Recommended: by tier; none on a business consequence | **Answered by D-57** |
| Q-29 | What becomes of the package? | Tier A, no default. Recommended: one YAML, generated from the statement's tables, ignored by git | **Answered by D-58** |
| Q-30 | How is the new form proven? | On `CR_0`, in a folder of its own, agreeing in behavior with frozen `CR_0` | **Answered by D-59** |
| Q-31 | Step 2 (D-56) puts a table under each line. Which lines get one, and in what shape? | Tier B. Recommended: only the lines that state what the service does, keeps or shows, such as a rule, a kept item, a value, a status, a term or an example. The statement's own tables already count. Descriptive lines get none. A small fixed set of table shapes, which the template defines and the generator reads | **Answered by D-67** |
| Q-32 | D-17 asks for a full package at every change, and D-58 makes the statement the source. How does `CR_1`'s statement hold `CR_0`'s elements that it does not change? | Tier B, for `dev/2`. Options: `CR_1` starts as a copy of `CR_0`'s statement and changes it in place, with the extension test listing what changed; or `CR_1` holds only its new lines, and `generate.py` reads the statements of `CR_0` to `CR_1` in order | Open |

---

## 4. Next

The milestone **`CR_0` genesis, end to end** (D-40):

1. ~~The owner accepts the revised `CR_0` package~~ **Done** (D-41). D-47 and D-48 revised it, and the
   owner accepted it again (D-49).
2. ~~Check genesis on paper against the outside-event case~~ **Done** (D-43).
3. ~~Make the RI-2 changes `CR_0` needs~~ **Done**: R-4 (M-36), R-1 (M-38, M-44), R-2, R-3, R-5
   and R-7 (M-47). The trail's time was already there. R-6 follows the milestone (D-44).
4. ~~Build genesis in RI-2~~ **Done** (M-47): `web_wallet` is complete, 17 of 17 run cases, on D-46's
   terms.
5. ~~Freeze `CR_0`~~ **Done** (D-54).
6. ~~Write the SOTU~~ **Done** (`SOTU.md`, 2026-12-04). **The milestone is complete.**

After the milestone:

- **R-6, keyed request entries,** once the owner settles what EV-18 promises (D-44).
- ~~Q-25~~ **Answered** (D-62): the service keeps no plain registered email address.
- ~~The proof of D-56 to D-58 on `CR_0`~~ **Done** (D-69): the signed statement holds the package, and RI-2 runs it.
- ~~`baseline-1`~~ **Done** (D-65, D-70): `main` holds one commit, tagged `baseline-1`; work runs on `dev/2`.
- ~~Collatz, the second vertical slice~~ **Done** (D-73, D-74, M-59): RI-2 builds it from its signed statement.
- ~~`web_mail` `CR_0`~~ **Done** (D-80, M-62): list inbox, beside `webmail`. **Next:** Q-32, then `CR_1`, open a message.
- ~~One repository~~ **Done** (D-81, M-63): `pgc-ri2-specifications`, at `baseline-2`.
- **In `dev/2`:** Q-32, how a later change holds the elements it keeps; the simplifications the owner will discuss.
- **Retire `crypto_wallet` in RI-2** once `web_wallet`'s `CR_1` takes over its change-request checks (D-55).

7. **Draft the v2-draft change for the DNP and domain genesis** (Q-2), in the standards repository,
   with the notes R-1 to R-7 leave for it (D-75): who holds a domain's secret, which never enters a
   snapshot, ledger, request, record or evidence; a computation with a held secret is a side
   effect, deterministic for a replay that holds the same secret; identifier forms, a keyed one
   included, and what EX-17's replay promises for it; a number the store gives within a key; the
   request record holds the events announced; execution records chain for each domain; fixed values
   a created record takes; and EV-18, who can match a captured input that is keyed (R-6).
8. **Build the diff, with its round trip through `ledger.py apply`,** when `CR_1` opens.
9. **Answer Q-4 when `CR_1` opens:** how an event starts a follow-on workflow. `CR_1` also decides
   how a released email fingerprint stops holding its address, since RI-2 never removes a record.
10. **Revisit the parked Q-11.** Q-14 closed with D-58.
11. **Pick later slices for the hard cases take-1 found** (D-75). A workflow model must handle: a
    first event from outside, a match that waits on a person's review, a request that waits on
    another service's reply, messages out of order, a wrong merge undone, one event that closes many
    lifecycles, and a rule that varies by jurisdiction. RI-2 lacks operations started by time, and a
    way to declare which outside events a domain reacts to.

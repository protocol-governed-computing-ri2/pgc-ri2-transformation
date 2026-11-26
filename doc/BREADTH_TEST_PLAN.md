# The breadth test: a book library through the RI-2 ledger

RI-2 has not yet shown that its one domain ledger template can express a rich domain. This test
answers that with a library catalog: ten operations, three linked objects, natural identities and an
append-only trail. Its requirements come from the catalog RI-1 delivered. If the catalog fits the
template without the template growing out of shape, the template generalizes. If it does not, the
test shows where the template must change.

## 1. The subject

**The catalog of a community library, as RI-1 last delivered it.** It keeps one authoritative record
for each work, each edition the library holds, and each copy it owns.

| Object | Identified by | Same when | States |
|---|---|---|---|
| Work | title and author | the same title and author, ignoring letter case and repeated spaces | none: a work is never retired |
| Book, an edition of a work | title, author and publication year | the same three, ignoring case and repeated spaces | registered, retired |
| Physical copy | barcode | the same barcode | registered, retired |

**Ten operations.** Register book, which records a work, a book and a copy. Register additional
edition. Register physical copy. Update bibliographic information. Retire and reinstate a book.
Retire and reinstate a copy. Retrieve book details, with its work and copies. Search the catalog.

**Seven invariants:**
- no two works share their identity;
- no two books share theirs;
- no two copies share a barcode;
- each book belongs to exactly one work;
- each copy belongs to exactly one book;
- updating bibliographic information never changes a book's state;
- every operation writes the operation, the staff member and the subject to an append-only catalog
  trail.

**Twelve acceptance criteria.** Each registration refuses a duplicate. A registration refuses a
missing parent. An update refuses a missing book, and an update that would make two books the same.
Each retire and reinstate refuses a record in the wrong state.

**RI-1's four later change requests fold into CR_0:**
- the catalog is derived from a decision ledger;
- search leaves out retired books;
- an empty search answers with nothing;
- reinstatement announces an event.

P5, the release chain, is not built yet, so this test describes the catalog as RI-1 last delivered
it, in one CR_0.

**Out of scope, as in RI-1:** circulation, patrons, staff management, reservations, acquisitions,
reporting, retiring a work, and importing today's manual records.

## 2. The method

1. **Problem statement.** A new domain folder, `pgc-ri2-domains/book_library/`, under the namespace
   `book_library`. The problem statement restates RI-1's catalog in its own words. RI-1 is read as a
   source of requirements only. RI-2 imports no file and no code from it.
2. **The ledger.** The domain ledger is copied from `DOMAIN_LEDGER_TEMPLATE` and answered through
   `DOSSIER_PROCESS`. A worker asks and records. The owner, acting as the designer, confirms each
   answer in the decision log.
3. **Gaps.** When a requirement fits no question, the worker records it in X-3, unplaced. The
   template steward then decides how to close it (§4). The ledger stays incomplete until X-3 is
   empty.
4. **The build.** The one-command build runs from the confirmed ledger, or the controlled pipeline
   once it exists. Each refusal and each missing implementation is counted.
5. **The run cases.** O-5 states a case for each acceptance criterion, and for each invariant that
   only a run can show.

## 3. The fit, as checked

The template's questions, the generators and the platform's record store, checked against the
catalog before any ledger is written.

**Where it stands today:**
- **The store:** `create`, `read`, `update`, `remove` and `list`, where `list` matches fields exactly.
  Ownership is optional for each record type, and uniqueness applies to one field at a time.
- **The generators** were built around address_book. Every record there belongs to an account, and
  every unique field is unique within the account. They write nothing for O-4 yet.

| Requirement | Where it lands | Result |
|---|---|---|
| Book and copy lifecycles; a work with one state | C-1 `lifecycle`, as address_book's account has | **Fits** |
| A book belongs to one work; a copy to one book | C-4 links, one to many | **Fits** |
| The update keeps the book's state | O-1 `keeps`, and `affects` from and to the same state | **Fits** |
| Staff authorization; every signed-in caller is staff | B-4, B-5 | **Fits** |
| The append-only trail of operation, staff member and subject | C-5, as address_book's activity log | **Fits** |
| An identity of several fields, the same when equal ignoring case and repeated spaces | C-1 `unique_within` holds one field | **Template gap 1.** A structured C-1 `unique` entry: the fields that are unique together, within what, and `same_when` from a closed list, such as `exactly` or `ignoring case and repeated spaces`. Each record keeps an identifier the store assigns |
| Records shared by all staff, owned by no account | the store allows it; the generators assume an owner | **Generator gap A.** Uniqueness within the service, and list labels for records no account owns |
| Refuse a registration whose parent is not recorded | create acts on one `thing` | **Template gap 2.** O-1 `finds`: each existing record the operation looks up by the inputs that identify it, with the outcome that reports it missing |
| Register book records a work, a book and a copy, and links them, as one commit | `affects` can list several; the generator creates only `thing` | **Generator gap B.** A create of each state `affects` names, in order, then each link it adds |
| Update changes title, author or year | with an assigned identifier, this is a change of the unique fields | **Fits, given gap 1.** The copies link to the book's identifier, so nothing moves. Whether the book moves to another work is a design question (§3.1) |
| Retrieve a book with its work and its copies | a read gives the record's own fields only | **Generator gap C.** A read that follows the record's links, as a query already does |
| Search by criteria, retired books left out, nothing when no criteria are given | a query lists every record | **Template gap 3.** O-1 `filters`: each input and the field it matches, from a closed list of matches; the lifecycle states the query lists; and what an empty search answers. **Generator gap D** applies them |
| Eight business events | O-4 exists; the generator refuses it | **Generator gap E, and a runtime and platform gap.** The domain event artifact, a place where an announced event lands, and the run case that shows it. This is the largest gap |

**The count:**
- **Three template additions:** `unique` on C-1, `finds` on O-1 and `filters` on O-1. Each is
  general, and none names a catalog term.
- **Five generator gaps,** A to E.
- **One runtime and platform gap:** where announced events land.
- **No component a developer writes**, if the gaps close as above.

That sits within §5's budget for a pass. Events need the most work, because they touch the platform
as well as the generators.

### 3.1 Questions for the designer

The ledger needs the designer's answer to each of these. The fit check cannot settle them.

1. **An update that changes the title or author.** Does the book stay with its work, or move to the
   work its new title and author identify, creating that work if needed?
2. **Register book when the work already exists.** Refuse it, and send the person to register an
   additional edition? Or reuse the work?
3. **How the search matches.** Exactly, or by a word that appears in the field? Which fields can it
   search?
4. **Grouping.** Does the search group its results by work, as RI-1's catalog did?
5. **Where an event goes.** Does an announced event only enter the record, or does someone read it?

## 4. How the template may grow

A gap closes in one of four ways, in this order of preference:
1. **An answer the template already allows**, which a worker first misread.
2. **A field or option on an existing question**, such as a `same_when` on C-1, or `criteria` on an
   O-1 query.
3. **A generator capability**, such as a store module that moves a record to a new identity.
4. **A component a developer writes**, bound by M-1 and checked in stage 5, when no rule can say it.

**The template stays in shape when each growth meets five tests:**
- **General.** It names no catalog term, and at least one other domain could use it.
- **Closed.** It adds options or typed fields, never free text that a generator must interpret.
- **Rule-driven.** A generator reads it as data. No new prose rule appears in generator code.
- **Backward-safe.** Collatz, address_book and webmail regenerate byte for byte, or change only
  through confirmed decisions.
- **Proven.** A planted defect breaks it, and a lookalike passes it.

## 5. What counts as the result

**Pass.** All of these hold:
- every one of the ten operations comes from the ledger;
- the twelve acceptance criteria pass as run cases;
- the seven invariants hold, by construction or by a run case;
- the domain is complete on all three measures;
- the release package verifies and traces;
- the template grew by at most five additions, each meeting §4's five tests;
- at most two components need a developer.

**Strained.** The catalog builds, but needs more than five template additions, or more than two
hand-written components, or one addition fails a test in §4. RI-2 continues, and the template gets a
redesign pass before the next domain.

**Fail.** The catalog cannot be expressed without a question or a field specific to the catalog, or
without free text a generator must interpret. That would mean the template does not generalize, and
the template needs a redesign before RI-2 takes another domain.

## 6. The steps

1. **Fit check.** Done: §3 gives three template additions, five generator gaps, one runtime and
   platform gap for events, and five questions for the designer.
2. **Problem statement** for `book_library`, in the domain's own words.
3. **The ledger,** answered with the owner as designer, with every gap in X-3.
4. **Template growth,** decided by the steward, each change with its planted defect and lookalike.
   The existing domains regenerate.
5. **Build and run,** through the one-command build or the pipeline.
6. **The result,** pass, strained or fail by §5. The SOTU records it.

## 7. The result

**Pass.** The catalog builds from its ledger, and every criterion of §5 holds.

| Criterion | Result |
|---|---|
| Every operation comes from the ledger | All ten. The generator writes every side effect, and no developer writes a component |
| The twelve acceptance criteria pass as run cases | 40 of 40 run cases pass. Sixteen of them exist so that each rule and each authorization refuses in one case |
| The seven invariants hold | By construction or by a run case, as the table below shows |
| Complete on all three measures | Yes |
| The release package verifies and traces | 16 of 16 release cases pass. All 92 domain artifacts trace to a confirmed answer |
| At most five template additions, each meeting §4 | Four additions and two narrowings, below |
| At most two components need a developer | None |

### How the template grew

**Two gaps closed with answers the template already allowed.**
- **An identity of several fields** is C-1 `identity` written as a list, such as
  `[title, author]`. The object type's `identified_by` already held a list.
- **A lifecycle state kept in a field** is a C-1 field with `role: lifecycle`. Retired is then an
  ordinary state, and reinstating moves a record back.

**Four fields were added:**
- **C-1 `same_when`:** how two identities compare, `exactly` or `ignoring case and repeated spaces`;
- **O-1 `finds`:** each input that names a record by its identifier, with the outcome for a missing
  record and, for a change, the outcome for a record in the wrong state;
- **O-1 `filters`:** for a query, the inputs and the fields they match, how they compare, the states
  it lists, and what an empty search answers;
- **O-1 `shows`:** for a read, the links whose records it shows beside the record.

**Two fields became stricter:**
- **O-1 `refuses`** may name a state the operation affects, meaning its identity is already held.
- **O-4** names each event once, and `carries` lists the C-1 states whose identifiers the event
  carries.

**Each change meets §4's five tests:**
- **General.** No change names a catalog term.
- **Closed.** Each field takes options from a closed list or names what the ledger declares.
- **Rule-driven.** The generators read each field as data.
- **Backward-safe.** Collatz, address_book and webmail regenerate their models, intents, modules
  and run cases byte for byte. Their ledgers change only in the template's own field lines.
- **Proven.** 13 planted ledger defects are found, 6 lookalikes are allowed, and 3 planted module
  defects are each caught by a run case.

### The invariants

| Invariant | Where it holds |
|---|---|
| No two works share their identity | The generated module, ignoring case and repeated spaces. Run case 2, and a planted defect that skips the check |
| No two books share theirs | The generated module. Run cases 6 and 12 |
| No two copies share a barcode | The generated module. Run cases 3 and 9 |
| Each book belongs to exactly one work | Registration creates the one link, and no operation may add another, because the runtime grants link changes only to registrations |
| Each copy belongs to exactly one book | The same. A planted defect that drops the link fails run case 8 |
| A correction never changes a book's state | The correction writes no state. Run case 11 shows exactly two fields changed |
| Every request enters the trail | The runtime's request log names the operation, the staff member by the digest of their name, and every record changed. Every run case checks it |

### What the test found beyond the template

- **A platform defect.** The event kind referred to its workflow. That breaks the category rule
  (GO-5), because an event is definitional and a workflow operational. The workflow now names its
  events in `announces`, and the event names nothing.
- **Events enter the execution record.** A run that changes a record of every state an event
  carries names that event, and the identifiers it carries, in the record's new `announced` field.
  Nothing reads events yet.
- **Requests in a domain with no accounts.** The trail named only an account. It now names the
  caller by the digest of their name, the same digest the execution record captures.

### Open

- **The runtime's own check knows only single-field uniqueness.** It runs before each commit as a
  backstop, and it does not know an identity of several fields or `same_when`. The generated
  module enforces both, and the run cases prove it.
- **The content check matches text inside field names.** A caller named `ann` matched the field
  `announced`, so the cases use `ruth`.
- **Hand-written test data remains.** A developer writes each side effect's `INPUT_SETS.json`, and
  the owner confirms the restated cases. address_book needs the same.
- **The single-operation generator still refuses O-4.** Only Collatz takes that path, and it
  announces nothing.

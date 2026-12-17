# Slice 1 — the eight state workflows, proven by web_contacts

The platform gains its eight state workflows (design 3b, D104), and every record operation goes
through them. A new domain, `web_contacts`, exercises each one. The new repository
`pgc-ri2-conformance` holds it with the cases that prove it, and that suite becomes RI-2's
regression.

The slice runs in three sweeps. Each sweep ends at a checkpoint: the owner reviews what it built,
and commits it in every repository it touched.

## Decisions

| # | Decision |
|---|---|
| 1 | **The state workflows run in the runtime itself.** The store is already native (`records.rs`), and the platform's `store_records` component only passes commands through. The pass-through goes. Each reply keeps earning `per_record` and `per_byte`, so fuel needs no new model |
| 2 | **A state workflow call is a step, routed like any step.** The step names `create`, `read`, `update` or `delete`, the record type, and where each value comes from. Its outcomes route through the same `on:` list a component step uses. A `guard` tests only a lifecycle state, a field comparison, existence or uniqueness |
| 3 | **The record type state workflows run only in the release process.** Readiness calls `CREATE_RECORD_TYPE`. A release that changes a record type calls `UPDATE_RECORD_TYPE` with its migration, and one that retires a type calls `DELETE_RECORD_TYPE` |
| 4 | **`web_contacts` lives in `pgc-ri2-conformance`,** on `local_unsigned`, resealed with the state workflows |
| 5 | **The old regression retires.** `pgc-ri2-domains` and `pgc-ri2-federations` stay frozen until slice 2 rehosts them |
| 6 | **The eight state workflows are authored once,** in the shared platform registry, `pgc-ri2-platforms/registry/platform-behavior/STATE_WORKFLOW/`, beside the kind contracts. Every genesis lists them, and no ledger question chooses them |
| 7 | **An atomic workflow may have no component.** `web_contacts` needs none: each of its steps is a state workflow call |
| 8 | **A commit takes the store's lock, checks every revision its run read, and writes.** That is the revision check at commit (design 3b §7.1). Partitions and leases wait for slice 3 |
| 9 | **Every successful run announces one event, a read included.** The rule stays as it is, and design 3a §13 closes |
| 10 | **`web_contacts` is specified by one signed change request, `CR_0`,** as slice 2's members are. `CR_0` defines every field the domain needs up front, so the domain needs no later change in slice 1. Two test change requests, on a copy of `web_contacts` that the suite keeps, prove the record type state workflows |

## Sweep 1 — declare

**Goal:** `web_contacts` generates, seals and is refused on each planted defect. Nothing runs yet.

**`CR_0`.** `pgc-ri2-conformance/web_contacts/dossier/change_requests/cr_0/CR_0_REQUEST_WEB_CONTACTS.md`
holds the owner's requirements, edited for clarity with the owner's leave, and the worker's clarifications as the owner's proxy.
It registers, views, lists, changes the current email of and forgets a contact, and it lets another
member verify that a caller is registered. The registration email is the contact's key: unique and
never changing. Forget deletes the contact. Its examples draw their people from the shared cast,
`pgc-ri2-conformance/cast/CAST.json`. Its package projects to the ledger, and `check_cr.py`
reports one problem: RN-11 needs the ownership guard, which this sweep teaches the run-case checker.
The owner signs `CR_0` once it passes.

**Two test change requests.** The suite keeps them beside its copy of `web_contacts`: `TEST_CR_1`
adds an optional field, so its release migrates every contact, and `TEST_CR_2` retires a record
type. Neither belongs to the domain's own history.

**`pgc-ri2-conformance`.** A new repository on `dev/7`, with `web_contacts/` in the five folders
(`dossier/`, `registry/`, `implementation/`, `construction_proposals/`, `verification/`), its
`README.md` and `ARCHITECTURE.md`.

**`pgc-ri2-platforms`.**
- The kind `state workflow` (`PBSW`): its vocabulary entry and its kind contract.
- The eight `PBSW` artifacts, each with its inputs, outcomes and checks.
- The workflow kind contract admits state workflow steps and guards, and an atomic workflow with no
  component.
- The `store_records` component, its contract and its binding go. Each genesis reseals.

**`pgc-ri2-construction`.** Construction checks each state workflow step:
- a change names a record type in the intent's `affects`, and a read one in `affects` or `reads`;
- a change requests a transition the calling workflow owns;
- an erasure names only fields the intent's `erases` lists;
- a guard tests only what decision 2 allows.

**`pgc-ri2-transformation`.**
- `ledger_to_behavior.py` writes each workflow's steps from its O-1 answer: a read for each record
  it reads, then a create, update or delete for each change.
- `ledger_to_components.py` writes components only for computations and outside effects.
- `build.py` builds a domain from `pgc-ri2-conformance`, and lists the state workflows in the
  genesis.

**Checkpoint 1:** `build.py domain pgc-ri2-conformance/web_contacts` seals `CR_0` on the new genesis.
Construction refuses each planted defect of the four checks, and the derivation record matches the
registry's regeneration.

## Sweep 2 — run

**Goal:** every `web_contacts` operation runs through the state workflows, with the guarantees of
design 3b.

**`pgc-ri2-execution`.**
- `CREATE_RECORD`, `READ_RECORD`, `UPDATE_RECORD` and `DELETE_RECORD` replace the store's commands.
  `UPDATE_RECORD` carries erasure, and checks that the caller owns the transition it requests.
  `READ_RECORD` serves a bounded selection.
- `run_steps` runs a state workflow step beside a component step, and evaluates its guard.
- **The revision check at commit** (decision 8). A refused commit runs the workflow again, within a
  bound. A run that loses every retry ends `unavailable`.
- **Uniqueness at commit.** Two runs that create the same unique value commit at most once.
- **Request identity.** `run --request <id>` binds an identity to the caller, the operation and the
  input. A retry returns the committed outcome, and other input under the same identity is refused.
- **Readiness.** A new command establishes each sealed record type in an empty store before the
  first request.
- The run record lists each state workflow call as a step.
- **The contacts view.** After each commit, the runtime writes `data/web_contacts/contacts.json`:
  every registered contact, keyed by registration email. The record store stays the truth.
- The host keeps the store away from components: no component reaches a record.

**Checkpoint 2:** `web_contacts`' run cases and its scenario pass, each operation runs end to end,
and cases SW-01 to SW-11 pass.

## Sweep 3 — change and close

**Goal:** the record type state workflows run through releases, the suite stands alone as the
regression, and the design records what the slice decided.

- `TEST_CR_1` and `TEST_CR_2` build on the release before each. Their releases call
  `UPDATE_RECORD_TYPE` with its migration, and `DELETE_RECORD_TYPE`.
- `pgc-ri2-conformance/conform.sh` builds everything from a clean slate, runs every case, and reports
  each count and the four measures: law coverage, defect detection, mutation detection and
  unplanned escapes. `.github/process/regression.sh` retires.
- **The design batch.** Design 3a and 3b take the step syntax and the decisions above. Design 1b gains
  any new term. `DESIGN.md` records D105 onward. The roadmap closes the slice, and the open
  questions it answered leave it.
- CLAUDE.md's repository table gains `pgc-ri2-conformance`, and the SOTU records the slice.

**Checkpoint 3:** `conform.sh --clean` passes twice, with every count it reports.

## The cases

| Case | Observation |
|---|---|
| SW-01 | Readiness with zero records establishes every record type, and the first registration takes the normal path |
| SW-02 | A registration that fails at its last create leaves no record and no event |
| SW-03 | Two registrations of one email address commit at most once |
| SW-04 | Two changes of one contact's email address at the same revision commit at most once, and the loser runs again against the new revision |
| SW-05 | A retry with the same request identity returns the first outcome and changes nothing more |
| SW-06 | A request identity reused with other input is refused |
| SW-07 | A component that tries to reach a record is refused, and the attempt is recorded |
| SW-08 | A run that requests a record type change is refused |
| SW-09 | Forgetting deletes the contact, frees its addresses, and the event carries no personal field |
| SW-10 | Changing the current email address keeps the registration email |
| SW-11 | A list returns only permitted fields, within its bound, and changes no record |
| SW-12 | `TEST_CR_1`'s release migrates every existing contact, and `TEST_CR_2`'s retires its record type |
| SW-13 | Construction refuses each planted defect of sweep 1's four checks |

Each of the eight state workflows has at least one passing case and one refusing case among them.

## Done when

`conform.sh --clean` passes twice, with every count it reports. `web_contacts` holds no component.
Every record operation in RI-2 goes through a state workflow, and the design documents record the
slice.

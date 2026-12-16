# Slice 1 hardening — answering the instance 7 review

The review of instance 7 (`REVIEW_INSTANCE_7.md`) found seventeen defects, F1 to F17. Eleven of them
break a guarantee. This plan fixes all seventeen before slice 2 starts. Each fix lands with a case
that fails on the old code and passes on the new.

The review's four strategic proposals shape slice 2. This plan takes the parts that the fixes
themselves need: one checked scope per attempt, a per-step identity in the plan, and refusal of
unsupported declarations at construction.

## Decisions

| # | Decision | Answers |
|---|---|---|
| H1 | **Ingress checks every input against its declared type before any rule runs.** A yes or no input that is neither `true` nor `false` is refused with the ingress's normalization message. The store checks each stored and carried value against its sealed type at commit | F2 |
| H2 | **A field may declare a normalization, and ingress applies it.** `normalize: lower_case_trimmed` on both email fields. Storage, uniqueness, guards and the view then compare one form | F15 |
| H3 | **A record type may declare one reservation across several fields.** `reserves: [current email, registration email]` makes a value held in either field unavailable to every other record, in either field. The check runs at staging and again at commit | F3 |
| H4 | **A query enforces its declared filter.** `when_none_given: lists nothing` refuses an empty or missing filter input. `states` limits the selection. Verify returns one declared answer, `registered: yes` or `no`, and no identifier | F1 |
| H5 | **Each run returns one typed public response, built from its egress.** The CLI, the web edge, replay and the scenario report read only that response. No client searches step outputs | F4, F16 |
| H6 | **Guards apply on every path, or construction refuses them.** A create checks `caller_is`. A selection checks `caller_is` before it lists. A field guard on a create or a selection is refused at construction | F9 |
| H7 | **State workflow outputs carry the real revisions.** A read returns the revision it read, and an update returns the revision it committed | F12 |
| H8 | **One checked scope per attempt.** Readiness, the request identity lookup and every state step use the store opened once per attempt. The binding is inserted conditionally under the commit lock, so one interaction wins | F5 |
| H9 | **The commit is the unit of truth.** A run that does not commit clears every provisional output and event. The commit holds the public response with the binding. Views and evidence are rebuilt from the committed store when missing or stale, and their publication is ordered by store revision | F6 |
| H10 | **Run and event identities come from committed state.** A run's identity hashes its interaction, the snapshot and the store's committed sequence number. Times and durations stay in observations | F10 |
| H11 | **Readiness accepts only an authorized successor.** The store records the release that established each type. `ready` refuses a snapshot that is not that release's successor in the release chain, and refuses any migration that drops a field unless the change request declares it | F7 |
| H12 | **Each step has its own identity in the plan.** A workflow may call one state workflow several times, each call with its own inputs and routing. Rule S6 retires. A failure at a later create discards every earlier stage | F8 |
| H13 | **The build reprojects the signed CR and compares.** A domain build projects its CR again at stage 1 and refuses a ledger that differs. The manifest records the package digest the owner accepted | F11 |
| H14 | **The measures report what ran.** Each defect case names its law by catalog identifier. Controls are counted apart. Mutation detection reports observed runtime mutants, not predictions | F13 |
| H15 | **The two readers share fixtures.** One fixture set fixes the integer range, the identifier alphabet and quote escaping. Both readers must give the same reading, and `conform.sh` runs it with the condition suite | F14 |

## Sweep R1 — contacts is safe to call

H1, H2, H3, H4, H5, H6, H7. `CR_0` takes the verify answer, the email normalization and the shared
reservation, as the owner's proxy. The template gains `normalize` and `reserves`.

Cases: the negative cases of F1 to F4 as the review states them, a lowercase caller after a
mixed-case change, a guarded query, a denied create, returned revisions 1, 2 and 3 against the
envelopes, and 101 distinguishable contacts listed as identifiers 1 to 100 in order. The state
judge asserts exact values, with hidden fields populated.

**Checkpoint R1:** every F1 to F4, F9, F12, F15 and F16 reproduction is refused or corrected.

## Sweep R2 — the commit is authoritative

H8, H9, H10, H11.

Cases: the F5 race, using a pause hook before the lookup; the three F6 failure probes; replay of the
same history in two fresh stores, with equal run and event identities; release 0 refused on a
store that release 1 migrated; a store that loses three attempts in a row; and a retried view and
change that return the full first response.

**Checkpoint R2:** the F5, F6, F7, F10 and F16 reproductions fail as the design requires.

## Sweep R3 — the model is proven

H12, H13, H14, H15, and:

- `TEST_CR_2` retires a record type through construction. The CR projection learns to remove an
  element, and a test copy gains a second record type through `TEST_CR_1`.
- A test workflow creates several records and fails at its last create, leaving no record,
  reservation or event.
- `READ_RECORD_TYPE` answers with the definition and revision it holds.
- Planted defects for S1 and S7, beside the existing ones.
- The dead store door goes: `Door`, `run_store`, `run_with_store`, `check-store`, and the old storage
  generator.
- The runbook points to `conform.sh`, and shows `ready` before the first request (F17).
- `conform.sh` compares the identities of two clean runs.

**Checkpoint R3:** `conform.sh --clean` passes twice, and the measures name each law they prove.

## What slice 2 takes from the review

Slice 2 starts with one complete interaction between two authorities: registration in
`web_contacts`, then a notice request to `web_mail`. It proves recovery, privacy, duplicate
prevention and an upgrade before more members join. Its design batch decides:

- the commit as the unit of recovery, extended to outgoing service requests (proposal 1);
- membership, personal identity and permission as separate decisions, with a member-scoped opaque
  reference in place of an email address (proposal 2);
- release admission apart from store activation, with coexisting releases (proposal 4).

## Owner decisions

1. **Verify's answer.** It returns only `registered: yes` or `no`, and no identifier.
2. **Email storage.** Both email fields are stored lower case and trimmed.
3. **Replay after forget.** A retry returns the outcome and the public message, and no personal
   field of a forgotten contact.
4. **Registration and the mail notice** (slice 2). Registration waits in a pending stage until the
   notice is sent.

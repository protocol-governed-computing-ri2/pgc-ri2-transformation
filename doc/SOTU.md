# SOTU Handoff — RI-2

The newest entry is the current state. Read it before you start work, and replace it before you
stop. Earlier entries live in the history of this repository.

## SOTU Handoff — 2026-11-26 · Events with one operation, removal, rebase and the release tag

### What changed
- **The single-operation generator announces events.** It writes one DBEV per O-4 event and an
  `announces` line in the workflow. It refuses an event that carries states, because such a domain
  keeps none. The runtime now announces an event that carries nothing in a run with no record
  store. The regression gives a copy of Collatz an event, and every run's record names it.
- **A change request may remove an artifact.**
  - A proposal against a baseline may list `removes`. Construction drops each identity from the
    baseline and judges the whole package again.
  - Construction refuses a removal the baseline lacks, a platform artifact, one the change also
    proposes, and one that something still names.
  - The build removes each artifact the ledger no longer implies, and deletes its registry file.
  - `draft_proposal.py --removes` writes the list.
  - The regression removes an event in a change request 2 on crypto_wallet. The chain of three
    releases verifies.
- **`ledger.py rebase`** points a change request at its rebuilt predecessor release after a platform
  change. It rewrites only the header line. The build's refusal names it.
- **`tools/release/tag.py`** prints the signed tag command that publishes a release's identity
  (RP11). The owner runs it.
- **`tools/tests/answer.py`** changes one answer of a test copy of a ledger, or writes a diff, and
  confirms it in the copy's log.
- **The owner decisions close on KISS defaults** (DESIGN D38):
  - policy and behavior seal separately;
  - each domain keeps its own chain;
  - the case requests, input sets and planted defects stay authored;
  - a domain's package carries no platform prose.
- **The documents are consolidated into a lasting set.**
  - `RI-2_ARCHITECTURE_DISCUSSION.md` became `DESIGN.md`. It gained Part VIII (designing a domain),
    Part IX (releases and change requests), Part X (what RI-2 can prove) and decisions D33 to D38.
  - `DOMAIN_DESIGN_PROPOSAL.md`, `BREADTH_TEST_PLAN.md` and `SKILL_PIPELINE_PLAN.md` are folded into
    `DESIGN.md` and `ROADMAP.md`, and deleted. The snapshot's `doc/INSPECTOR_PLAN.md` is folded into
    its `ARCHITECTURE.md`.
  - `ROADMAP.md` holds only open work, open decisions and the parked ideas. `SOTU.md` keeps only its
    newest entry.
  - `.github`'s `ARCHITECTURE.md`, `README.md` and `RUNBOOK.md` describe the current state. The
    runbook is regrouped: set up, build, check, look inside, run, release, step by step, clean, and
    cut an instance. Every reference to a moved section or file follows.

### Gate
- scratch: 205 of 205.
- The four measures:
  - 13 of 13 laws have a planted defect;
  - 372 of 372 planted defects are refused;
  - 43 of 43 removed rules are noticed;
  - no unplanned escape.
- Genesis `32129a78…`.

### Open
- `signed_federated` waits on seven answers from its designer.
- The independent conformance checker, `pgc-ri2-conformance`.
- Standard revision `v2`.

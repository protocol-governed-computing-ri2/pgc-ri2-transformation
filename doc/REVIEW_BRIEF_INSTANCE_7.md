# Review brief: RI-2, instance 7

RI-2 is a reference realization of the Open PGC Standard. People state what a domain must do in a
signed change request. Machines project it into a ledger, generate four lanes of artifacts, seal
them into snapshots, and run requests against the sealed snapshot. Instance 7 proves the platform's
eight state workflows with one domain, `web_contacts`.

## What to review

| Area | Where |
|---|---|
| The design and its decisions | `pgc-ri2-transformation/design/`: `DESIGN.md`, and documents 1a to 4d |
| The tools that project, check and generate | `pgc-ri2-transformation/tools/` |
| The platforms and the eight state workflows | `pgc-ri2-platforms/registry/`, `pgc-ri2-platforms/platforms/` |
| Construction: admit, refuse and seal | `pgc-ri2-construction/` |
| The snapshot format and the inspector | `pgc-ri2-snapshot/` |
| The runtime, host, checks and web edge | `pgc-ri2-execution/` |
| The domain, its cases and the regression | `pgc-ri2-conformance/` |

Start with `pgc-ri2-transformation/doc/SOTU.md` (newest entry), then `.github/ARCHITECTURE.md`.
Reproduce every result with `bash pgc-ri2-conformance/conform.sh --clean`.

## Questions to answer

1. **Guarantees.** Does the code deliver each guarantee the design states? In particular:
   - only the state workflows change records;
   - a commit is whole or absent;
   - the revision check, uniqueness and request identity hold;
   - readiness and migration at a release work as specified;
   - a read shows only its visible fields.
   Where can a guarantee break?
2. **Design against code.** Where does the code do something the design does not say? Where does
   the design promise something no code enforces?
3. **The two readers.** Construction (Rust) and the checker (Python) must judge alike. Where can
   they disagree?
4. **Determinism and identity.** Can the same inputs give a different snapshot identity, digest or
   record? Where does a path, a clock or an ordering leak into an identity?
5. **Rules in code.** The design holds that authored artifacts hold no code and code holds no rules.
   Where does code decide something a declaration should?
6. **The cases.** Would the suite notice a plausible bug? Name a change to the code that every case
   would miss.
7. **Security and privacy.** Can a caller reach another person's record, see a hidden field, forge a
   snapshot, or read a secret? Does any personal field reach an event, a log or evidence?
8. **Workflow for people.** Can a domain designer go from requirements to a running domain using
   the documents alone? Where do they get stuck?
9. **Simplicity.** What could be removed, merged or made smaller without losing a guarantee?

## What to deliver

1. **A findings list, most severe first.** Each finding gives:
   - its severity: blocks a guarantee, wrong but contained, or a nit;
   - the file and line;
   - the concrete input or sequence that shows it;
   - the design rule or standard requirement it breaks.
   Confirm each finding by running it, or mark it as suspected.
2. **A verdict for each guarantee in question 1:** holds, holds with conditions, or breaks, each
   with its evidence.
3. **A design-to-code table.** Each decision D104 to D111, the code that enforces it, and the case
   that proves it. Mark every gap.
4. **Missed bugs.** At least three changes to the code that every case would miss. For each, the
   case that would catch it.
5. **The workflow walkthrough.** Where a new designer would stall, and what document or tool fixes it.
6. **Simplifications.** Each one with what it removes, and the guarantee it keeps.
7. **An overall judgement.** Is instance 7 a sound base for slice 2, the conformance federation?
   State the three things to fix first.

Write each finding plainly, so the owner can act on it without asking.

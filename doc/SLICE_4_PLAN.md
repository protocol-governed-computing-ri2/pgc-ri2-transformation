# Slice 4 — every law proven, and every member's data on disk

Slice 4 has two parts.

- **Part A, law coverage.** Each of the 50 coherence laws gets a planted defect that breaks it, at
  the stage the law names. The suite then proves each law by a refusal it observes, instead of by
  the design's word.
- **Part B, every member's data.** After `conform.sh --clean`, every member's databases and views
  sit in `data/` for people to read, and the runbook says where.

The owner approves this plan before any work starts.

## Where coverage stands

`catalogs/COHERENCE_LAWS.md` lists 50 laws. Each names the stage that stops a breach:

| Stage | Laws | Proven today |
|---|---|---|
| Ledger | 21: S1, S2, S3, S4, K1, K2, K3, K4, K5, K7, K8, G1, S8, M1, M2, M3, M4, M5, E1, V4, P1 | none |
| Construction | 27: G2, M6, A1, N1, K9, K10, I1, V1, V2, V3, T1, T2, T3, U1, U2, U3, C1, W1, D1, B1, F1 to F6, O1 | T3, U1, U2, U3, F1, F3, F5, F6 |
| Runtime | 2: K6, G3 | none |

The measures credit a law only when a planted defect names it in its `law` field and the runner
observes the expected refusal (D121). Most planted defects today carry a kind contract's rule
number, such as `S1` to `S11` of the workflow contract, `CA-13`, `F7` or `F8`, and so earn no
coverage. No fixture plants a ledger-stage defect: the ledger is now projected from contract CRs,
so a ledger defect must start from a CR.

## Part A — law coverage

### How a law gets its defect

1. **A ledger law** gets a defect in a copy of a member's contract CR: one minimal edit that breaks
   the law, such as an object type with two identities (S1). The build must refuse it at stage 1,
   *declare*, and the refusal must name the law.
2. **A construction law** gets a defect in the generated registry or the proposal, as the build
   defects do today. Construction and the Python checker must both refuse it, naming the law, so
   `check_parity.py` still holds.
3. **A runtime law** gets a planted component or a state case: a run that stops after its first
   write leaves no record (K6), and a caller who names another account's record is refused before
   any step (G3). The run case names the law.
4. **A federation law** gets a manifest defect: a domain listed twice in one version (F2), and a
   member event path that no subscription lists (F4).

Each defect names its law in a `law` field. A defect that the checker does not refuse is an escape:
the slice then adds the check, in construction and in the Python checker together, before the
defect counts. Each law's refusal message names the law, as `T3` does today.

### Where the defects live

| Fixture | Holds |
|---|---|
| `web_contacts/verification/defects/CR_DEFECTS.json`, new | The ledger laws a single subdomain shows: S1, S2, S4, K1 to K4, K8, G1, S8, E1, V4, P1 |
| `web_wallet/verification/defects/CR_DEFECTS.json`, new | The laws that need two subdomains: M1 to M4, and S3, on a link |
| `web_fun/verification/defects/CR_DEFECTS.json`, new | The capability-binding laws, which need M-1: K5 and K7 |
| `web_contacts/verification/defects/BUILD_DEFECTS.json` | The construction laws of one domain: G2, M6, A1, N1, K9, K10, I1, V1 to V3, T1 |
| `web_shop/verification/defects/BUILD_DEFECTS.json`, new | The laws of event paths, joins and deadlines: T2, C1, W1, D1 |
| `web_fun/verification/defects/BUILD_DEFECTS.json`, new | B1, on a runtime binding |
| `web/verification/defects/FEDERATION_DEFECTS.json` | F2 and F4 |
| `local_unsigned/verification/defects/` | O1, on a kind contract |
| `web_contacts/verification/RUN_CASES_WEB_CONTACTS.json` and its planted components | K6, G3 and M5. The machine works out what an operation reads, so a change request cannot breach M5, and the runtime refuses any other read |

The existing defects keep their names. Where one already breaks a catalog law, it gains the `law`
field.

S1 escaped the first trial: the build accepted a key that an operation changes. `DOMAIN_LEDGER_LAWS.md`
now states S1: a change that keeps its record writes neither its key nor an identity field. A refused
seal now names every refused candidate with its reasons, so each defect finds its law's line.

## Part B — every member's data

- **The federation's stores are already on disk.** The federation scenario writes every member's
  databases and views into `data/federations/web/<member>/`: `web_contacts`, `web_mail_client`,
  `web_wallet` and `web_shop`. The runbook says so, beside `data/web_contacts/` and `data/web_shop/`,
  which their own scenarios write.
- **web_fun leaves its runs.** web_fun keeps no records: its Collatz runs go to a result log, a side
  effect's place. Its scenario runs into `data/web_fun/`, so the result log stays there for people to
  read.
- **No standalone scenario for web_wallet or web_mail_client.** Most of their operations start only
  from another member's request or event, so a scenario of their own cannot run every operation, and
  `run-scenario` refuses one that leaves an operation unexercised. Their stores come from the
  federation's scenario.

## The order of the work

Each change ends with one `conform.sh --clean` and one set of commit commands.

1. **The ledger and construction laws.** The CR defect fixtures, the `law` fields on the build
   defects, and each check an escape shows missing, in construction and the Python checker.
2. **The runtime and federation laws, and the measures.** K6, G3, M5, F2, F4 and O1, and the measures
   reporting 50 of 50. F4 needs a member that holds a member event path: TEST_CR_1 gives web_contacts
   one, and construction judges a manifest that lists that release and no subscription.
3. **Every member's data, and the documents.** web_fun's scenario into `data/web_fun/`, the runbook's
   map of `data/`, and the SOTU. The slice cuts no instance: the owner's cleanups, the freeze and the
   rebaseline come first.

## Decisions for the owner

| # | Question | Recommendation |
|---|---|---|
| 1 | Is the target 50 of 50, or may a law stay unproven with a reason? | 50 of 50. A law no defect can break is a law no check enforces, and that is a finding the slice fixes |
| 2 | Where does a ledger law's defect start? | From a copy of a contract CR, since people write CRs and the ledger is projected from them |
| 3 | When a defect escapes, does the slice add the check? | Yes, in construction and in the Python checker together, so parity holds |
| 4 | Do web_wallet and web_mail_client get standalone scenarios? | No. The federation's scenario writes their stores, and a standalone one cannot run their operations |

## Done when

- The measures report law coverage 50 of 50, and every planted defect is refused at its declared
  stage, naming its law.
- `check_parity.py` still finds construction and the Python checker in agreement.
- After `conform.sh --clean`, every member's data sits in `data/`, and the runbook maps it.
- The slice ends on `dev/10`, with no instance cut.

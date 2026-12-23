# RI-2 handoff · 2026-12-22 · Instance 8 is ready to cut: contract CRs, the security binding, the web federation

- `dev/8` holds every member as contract CRs: a parent, `CR_<n>_PARENT_<DOMAIN>.md`,
  one child contract per workflow and a translation. Every binding clause carries a permanent name,
  such as `register_contact/rule.valid_names`. `catalogs/CR_AUTHORING_GUIDELINES.md` states the
  rules, beside `CR_PARENT_TEMPLATE.md` and `CR_CHILD_TEMPLATE.md`. RI-2 keeps no support for the
  legacy format. Each parent's notes link its five diagrams, which the machine draws beside it, and
  the parent template carries the same line.
- Each workflow now has one security binding, `DESB_<WORKFLOW>`, in the domain binding part
  (D149, `doc/SECURITY_BINDING.md`). It holds one grant per way the workflow may start: the command,
  with the actors it admits by their words, its condition, refusal, account and owned records; and
  each event, request, reply or deadline, with the owner's reason. The ingress keeps only the
  mechanics of each path. The constitution's standing rows keep their requirement and reason, and
  drop `authorizes`.
- `PPKC_DOMAIN_SECURITY_BINDING` states the rules, and construction checks them. Law T3 matches
  each ingress path to one grant, U1 holds each grant to one trigger, U2 admits only declared
  actors, and U3 holds a grant's condition to its own constitution. Both platform ledgers admit
  `DESB` in A-2, and both genesis seals rebuild: `local_unsigned.0:binding` is `f1002f8d…`.
- The plan names each operation's `security` binding. The runtime starts a run only through a
  grant, and an operation with no binding admits nobody. The listener finds the grant for each
  event, request, reply and deadline. Each run's rules name the grant, as in
  `web_wallet::DESB_ENROLL_USER#request_enroll`. The inspector's rules page lists every grant.
- Every domain seals its binding part, and the binding seal is the snapshot that runs:
  `web_contacts.0` `88ea935d…`, `web_mail_client.0` `6c358026…`, `web_wallet.0` `14383c97…`,
  `web_shop.0` `b81a9aa4…`. The federation tools read only the binding seal.
- Every run case, state case and scenario gives the same outcome and message as before the patch.
  Only the rule names in the run cases changed, from `DBTI_X#authorization` to `DESB_X#command`.
- Planted build defects in `web_contacts` and `web_wallet` prove laws T3, U1, U2 and U3. A runtime
  test proves that an operation with no binding starts no run.
- Designs 1b, 3a, 3c and 3d, the laws catalog and `CR_SCHEMA.md` describe the grants.
- `conform.sh` passes 35 of 35 checks: 132 behavior cases, 19 of 19 planted defects, 42 of 42
  removed rules noticed, and law coverage 4 of 50.

- `web_fun` is back at a standalone `CR_0`, with the Collatz game as its subdomain
  `collatz_conjecture`: two contracts, 53 elements, 28 run cases, and `check_game.py` for the four
  cases that need a failed write or a second request. Its registry equals the pilot's, apart from
  the security binding and the check record digests. The build ports the pilot's two generator
  fixes, and the component check now expects the digest-only intent D131 keeps.
- A request repeated under its identity repeats its first outcome and plain values, and the
  request binding keeps no list or mapping, so no record content outlives a forget. `web_fun`'s
  `case.same_identity` states this: the replay leaves out the sequence.

**Step 3.4 of the [Slice 2 plan](SLICE_2_PLAN.md)**, the cross-member changes, runs under the
federation name `web`. Each grant a change adds goes into the receiver's security binding.
- `web_mail_client` holds two CRs. `CR_0` folds in the legacy `CR_1`, the notice, and `CR_3`, the
  wallet notice: six contracts, 100 elements, 36 run cases and the `send_notice` component.
  `DESB_SEND_NOTICE` grants the command and the requests `notice` and `wallet notice`, each from
  `web_contacts`. `CR_1` is the legacy `CR_2`, the notice's new words. Its diff changes O-1 alone.
- `web_contacts` holds one CR per federation path, each built on the release before it:
  - `CR_1`, the mail path, is the legacy `CR_1` and `CR_2`: registration waits for its notice, and
    a person may be forgotten at every stage. 12 contracts, 49 run cases;
  - `CR_2`, the wallet path, is the legacy `CR_3`, `CR_4` and `CR_5`: KYC, the enrollment, the
    pseudonym, the wallet notice, and a forget that reaches `web_wallet`. 10 contracts, 66 run cases;
  - `CR_3`, the shop path, is the legacy `CR_6`: web_contacts vouches to `web_shop` for a wallet
    holder. 2 contracts, 68 run cases.

  Each path's full ledger equals the legacy one it replaces, apart from the new names: the
  federation `web`, and clause names where the legacy text cited question numbers.
- `web_wallet`'s `CR_0` folds in the legacy `CR_1`, a person's own wallets, `CR_2`, the forget
  from `web_contacts`, and `CR_3`, a wallet opens only under a known User_ID. No case needs their
  upgrade. Nine contracts, 85 elements and 28 run cases. Its full ledger equals the legacy `CR_3`
  one, apart from the new names.
- `web_shop` holds two CRs. `CR_1` is the legacy `CR_1`: a wallet holder signs in through
  web_contacts, joins the shop, and owns their orders. An order is its own record. Join the shop
  replaces record a customer, so CR_1 removes that workflow, its event, rule, term and cases, and
  renames three cases whose meaning changed. CR_1 starts on an empty store. Eleven contracts, 43 run
  cases. Its full ledger equals the legacy one, apart from the new names and the order of the
  renamed cases. Release 1 builds on release 0, the same as a build from scratch.
- Federation changes pin `web_mail_client` release 0 where the legacy manifests pinned 1, and
  release 1 where they pinned 2 or 3. They pin `web_wallet` release 0 wherever the legacy manifests
  pinned a wallet release, and `web_shop` the same release number as before.
- The `web` federation seals three manifest versions on those releases. Version 0 is the mail path,
  web_contacts release 1 with web_mail_client release 0. Version 1 adds the wallet path: web_contacts
  release 2, web_mail_client release 1 and web_wallet release 0. Version 2 adds the shop path:
  web_contacts release 3 and web_shop release 1, under four authorities. Its ledger keeps the four
  federation questions, and each version's diff changes the members and the requests alone.
- The federation's cases come back on the new versions: 10 of 10 planted defects (F1, F3, F5 to F8),
  21 of 21 SF cases on one platform, 6 of 6 over the link, and one server that runs the four members,
  15 of 15. SF-08 and SF-09 start on version 0 and upgrade to version 2, so web_mail_client moves
  from release 0 to 1 while a notice waits. The link runner now starts each member once the one
  before it listens, so an ask a member makes at start finds its peer.
- The three groups of checks the instance-7 suite held come back:
  - the release test: test CR_1 and CR_2, now parent and child contracts in
    `web_contacts/verification/release_tests/`, build on a copy of web_contacts that holds CR_0
    alone, in a store of its own. They prove migration, readiness, activation and retirement
    (SW-12, UPDATE_RECORD_TYPE and DELETE_RECORD_TYPE), in 24 checks;
  - the web interface probe, 10 of 10: a person registers through the pages, and only the
    administrator reads the contacts view;
  - web_shop's scenario on release 1: 55 steps, 12 of 12 operations, and an hour expires each
    unpaid order.
- `conform.sh` builds each member's chain from copies of the dossier that hold one CR more each
  time, proves each later release equals a build from scratch, then seals and runs the federation.
  It passes 89 of 89 checks: 863 behavior cases, 28 of 28 planted defects, 58 of 58 removed rules
  noticed, and law coverage 8 of 50 (T3, U1, U2, U3, F1, F3, F5, F6). `testdrive.sh` runs the head
  manifest, and a hand drive goes from registration to a shipped order.

- A published release's change requests never fold (D150). From instance 8 on, every new
  requirement goes into a later change, so a store upgrades along the chain that built it.

- The owner's `conform.sh --clean` passes 89 of 89 checks, and every regenerated file equals its
  committed bytes.
- Instance 8 is prepared on `dev/8`. `.github/INSTANCES.md` holds its entry: the snapshot and
  component tables from the clean run's `snapshots/names.json`, the change requests per member, the
  conformance results and the deferred work. `.github/process/cut_instance_8.sh` cuts it: `check`,
  `publish` and `retire`, as for instance 7, with one release commit on `instance-7` per repository,
  the `instance-8` tag and `dev/9`. Runbook §11 describes the cut, and §9a the contract CRs.

**Open.** Step 3.4 is closed, apart from F4: no member yet takes another member's event, so no
release can hold the event grant the manifest leaves out. F4's defect comes with the first
cross-member event. The pilot's graph page for the game waits, since `serve` moved on since the pilot. A replay that
repeats a list is parked: a member that needs one asks for it in its own CR, as a declared
retention rule the construction checks.

**Next: cut instance 8.** The owner drives the federation once through its pages
(`pgc-ri2-conformance/testdrive.sh --fresh`, then the Guide: register with a wallet, accept KYC,
My wallets, join the shop, order, pay, pick, shipped), and compares `snapshots/names.json` with the
INSTANCES table. Then `bash .github/process/cut_instance_8.sh check`, and `publish`. After the
remote defaults are `main`, `retire` deletes `dev/8`. Slice 3, runtime scaling, starts on `dev/9`.

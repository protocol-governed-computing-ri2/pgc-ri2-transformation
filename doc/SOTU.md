# RI-2 handoff · 2026-12-22 · The security binding: every workflow starts only through a grant

- `dev/8` holds the four members at their standalone `CR_0`, as contract CRs: a parent, `CR_<n>_PARENT_<DOMAIN>.md`,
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
- `conform.sh` builds each chain from copies of the dossier that hold one CR more each time, and
  proves each later release equals a build from scratch. It passes 55 of 55 checks: 697 behavior
  cases, 19 of 19 planted defects, 58 of 58 removed rules noticed, and law coverage 4 of 50.

**Open.** The defect of an event grant outside the federation manifest waits for the federation.
The `conformance` federation still holds legacy content, and the suite leaves it out until it
becomes `web`. The pilot's graph page for the game waits, since `serve` moved on since the pilot.
A replay that repeats a list, such as the game's sequence, is parked: a member that needs one asks
for it in its own CR, as a declared retention rule the construction checks. `testdrive.sh` waits
for the federation. `web_fun`'s README still describes the pilot.

**Next: the federation `web`** in three versions: contacts and
mail, then the wallet, then the shop, with a mail successor for SF-08. The federation's planted
defects return with it, and with them the rest of the law coverage. Take each legacy CR and the
tools that read it from `72f0415`, through a temporary worktree of `pgc-ri2-transformation`.

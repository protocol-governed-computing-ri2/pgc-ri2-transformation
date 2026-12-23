# RI-2 handoff · 2026-12-23 · Slice 2 is closed: the web federation on contract CRs

## Where RI-2 stands

`dev/8` holds instance 8, ready to cut. `.github/INSTANCES.md` lists its snapshots, components and
results, and `.github/process/cut_instance_8.sh` cuts it.

**The platform.** `local_unsigned` release 0 seals genesis, with the binding seal
`local_unsigned.0:binding` `f1002f8d…`. `signed_federated` keeps its ledger, and seals no release
yet. Both platform ledgers admit the security binding, `DESB`.

**Change requests.** The owner states each domain in contract CRs: a parent,
`CR_<n>_PARENT_<DOMAIN>.md`, one child contract per workflow and a translation. Every binding
clause carries a permanent name, such as `register_contact/rule.valid_names`. The machine projects
the ledger and the decision log from the contracts, and draws five diagrams beside each parent.
`catalogs/` holds the rules and the templates: `CR_AUTHORING_GUIDELINES.md`, `CR_PARENT_TEMPLATE.md`,
`CR_CHILD_TEMPLATE.md` and `CR_SCHEMA.md`. A published release's change requests never fold
(D150), so every new requirement goes into a later CR.

**The security binding.** Each workflow has one `DESB_<WORKFLOW>` in the domain binding part. It
grants each way the workflow may start: the command, with the actors it admits, its condition,
refusal, account and owned records; and each event, request, reply and deadline, with the owner's
reason. Construction checks laws T3, U1, U2 and U3. The runtime starts a run only through a grant,
and each run's rules name it, as in `web_wallet::DESB_ENROLL_USER#request_enroll`.

**The members.** Each member runs under its own authority. The binding seal is the snapshot that
runs.

| Member | Releases | What it holds |
|---|---|---|
| `web_contacts` | 0 to 3 | Registration (`CR_0`); the mail path: registration waits for its notice, and a person may be forgotten at every stage (`CR_1`); the wallet path: KYC, enrollment, the pseudonym, the wallet notice and a forget that reaches `web_wallet` (`CR_2`); the shop path: it vouches to `web_shop` for a wallet holder (`CR_3`) |
| `web_mail_client` | 0 and 1 | The owner's inbox, the notice and the wallet notice (`CR_0`); the notice's words (`CR_1`) |
| `web_wallet` | 0 | Identity and Wallet: an opaque User_ID per person, a person's own wallets, a wallet opens only under a known User_ID, and the forget from `web_contacts` |
| `web_shop` | 0 and 1 | The shop (`CR_0`); a wallet holder signs in through `web_contacts`, joins the shop and owns their orders (`CR_1`) |
| `web_fun` | 0 | The Collatz game, subdomain `collatz_conjecture`, standalone |

**The federation `web`** seals three manifest versions, one per path. Version 0 is the mail path,
version 1 adds the wallet path, and version 2 adds the shop path under four authorities. Members
reach each other only through the requests the manifest permits. One `serve` runs all four
members, and two platforms join over an HTTP link.

**Conformance.** `pgc-ri2-conformance/conform.sh` is the regression. It builds each member's chain
one CR at a time, proves each later release equals a build from scratch, then seals and runs the
federation. The owner's last `--clean` run passed 89 of 89 checks: 863 behavior cases, 28 of 28
planted defects, 58 of 58 removed rules noticed, and law coverage 8 of 50 (T3, U1, U2, U3, F1, F3,
F5, F6). The suite also runs the release test, the web interface probe and `web_shop`'s scenario.
`testdrive.sh` drives the head manifest in the browser.

## Gaps

1. **Law coverage is 8 of 50.** The other 42 laws have no planted defect.
2. **F4 has no defect.** No member takes another member's event yet, so no release can leave out
   the event grant the manifest gives.
3. **No governed exit.** `web_fun` stays standalone. A member that joins, upgrades and leaves the
   federation, with its pending work drained and every later call refused, remains unbuilt.
4. **Evidence mismatch.** The runtime writes `determinative.run`, and the platform's determination
   record omits it (runbook §7).
5. **Confidentiality per record type.** One domain shares one store, inspector standing covers the
   whole platform, and a request binding keeps plain values. RI-2 enforces separation through
   declared reads alone.
6. **Platform release 1.** The builder selects platform release 0 only, and the store may replace a
   development name (`doc/RELEASES.md`).
7. **Sign-in takes a role word as a name.** One field takes an email address or a role word such
   as `contacts administrator`, on trust. A grant matches the word, so a role works as a group
   account, and no run records which person acted. `doc/PRINCIPALS_AND_ROLES.md` proposes the fix.
8. **A replay never repeats a list.** A member that needs one asks for it in its own CR, as a
   declared retention rule.
9. **The game's graph page** waits for `serve` to draw it.
10. **Five roadmap questions** name slice 2 and remain unanswered: a retry after a refused commit
    that changed the outside world, where a system declares its subsystems, what a caller receives
    for a queued run, whether a cross-domain reference is checked, and where a projection's
    freshness bound lives. The owner assigns each to a later slice.

## Next: cut instance 8

1. The owner runs `conform.sh --clean` once more, since this session changed tools and docs.
2. The owner drives the federation once through its pages (`pgc-ri2-conformance/testdrive.sh
   --fresh`, then the Guide: register with a wallet, accept KYC, My wallets, join the shop, order,
   pay, pick, shipped), and compares `snapshots/names.json` with the INSTANCES table.
3. `bash .github/process/cut_instance_8.sh check`, then `publish`. Once the remote defaults are
   `main`, `retire` deletes `dev/8`.
4. On `dev/9`, the owner settles the open questions in `doc/PRINCIPALS_AND_ROLES.md`: every run
   names the person or system who acted and the role they acted in. That work comes before
   slice 3, runtime scaling (`doc/ROADMAP.md` §2).

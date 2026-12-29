# RI-2 runbook

`pgc-ri2-conformance` holds the five domains and the `web` federation.
Section 11 cuts an instance. Its script takes the instance number.

| Task | Section |
|---|---|
| Set up a new machine | [1](#1-set-up-a-new-machine) |
| Build the machines | [2](#2-build-the-machines) |
| Build a platform or a domain, in one command | [3](#3-build-a-platform-or-a-domain) |
| Rebuild everything and run every check, in one command | [4](#4-rebuild-and-check-everything) |
| Check the platform: parity, baseline, acceptance, census and rows | [5](#5-check-the-platform) |
| Look inside a snapshot, in the web page or one question at a time | [6](#6-look-inside-a-snapshot) |
| Run a domain: its run cases, one request, the web page, the four-member federation | [7](#7-run-a-domain) |
| Release a domain, and build a change request on a release | [8](#8-release-a-domain) |
| Work step by step: ledgers, seeds, lanes, components and bindings | [9](#9-step-by-step) |
| Clean the workspace to ground zero | [10](#10-clean-to-ground-zero) |
| Cut an instance | [11](#11-cut-an-instance) |

The reference at the end describes the workspace, what each check proves, and the git rules.

## 1. Set up a new machine

Set `N` to the current development branch, `dev/<N>`.

```sh
N=13
mkdir -p ~/protocol-governed-computing-ri2 && cd ~/protocol-governed-computing-ri2
for r in .github pgc-ri2-transformation pgc-ri2-platforms pgc-ri2-conformance pgc-ri2-construction pgc-ri2-snapshot pgc-ri2-execution; do
  git clone -b dev/$N https://github.com/protocol-governed-computing-ri2/$r.git
done
mkdir -p snapshots evidence component_cache data
/opt/homebrew/opt/python@3.12/bin/python3.12 -m venv .venv
curl https://sh.rustup.rs -sSf | sh
mkdir -p ~/protocol-governed-computing-standards && cd ~/protocol-governed-computing-standards
git clone https://github.com/protocol-governed-computing-standards/standards.git
```

Return to the RI-2 workspace and activate `.venv` with `source .venv/bin/activate`.
Then build the machines (section 2), and run the suite (section 4). The Python tools use only the
standard library, so the environment needs no package.

## 2. Build the machines

```sh
. "$HOME/.cargo/env"
W=~/protocol-governed-computing-ri2
(cd $W/pgc-ri2-snapshot && cargo build --release && cargo test --release)
(cd $W/pgc-ri2-construction && cargo build --release && cargo test --release)
(cd $W/pgc-ri2-execution && cargo build --release && cargo test --release)
```

Construction and execution depend on the format and conditions crates in `pgc-ri2-snapshot`, so the
snapshot workspace builds first. The build tool builds each component itself (section 3).

## 3. Build a platform or a domain

`build.py` runs the whole chain from a dossier to an executable snapshot. It calls the same tools as
section 9, in a fixed order, and decides nothing of its own. A domain builds its platform first.

```sh
. "$HOME/.cargo/env"
W=~/protocol-governed-computing-ri2
T=$W/pgc-ri2-transformation/tools
PL=$W/pgc-ri2-platforms/platforms/signed_federated
python3 -I $T/build.py platform $PL --workspace $W
```

For the domain release chains, use section 4. The runner builds each successive
release with the preceding package and checks it against a fresh build.

| System | Stages |
|---|---|
| Platform | 1 the seeds · 2 the lanes · 3 the genesis proposal · 4 the platform components · 5 the genesis seal |
| Domain | 1 declare: the ledger under the kind definitions, or the change request applied · 2 derive: the model, the policy, the generated components, the behavior and the run cases · 3 seal the policy · 4 seal the behavior · 5 realize: build and check each component · 6 bind: generate and seal the identifications (`DEID`) and the realization bindings (`DERB`) · 7 run the run cases, and write the derivation record · 8 the release package, with `--package` |

The build prints each identity it seals, each check record, the record of the run cases, and whether the domain
is complete. `--into <dir>` seals into `<dir>/snapshots` and records into `<dir>/evidence` instead
of the workspace's. Components always go to `component_cache/`, named by their digests. Construction reads
each component a binding names from there when it seals, and keeps it as a component leaf.

A refusal reports the failed stage and cause. Review regenerated files in
`pgc-ri2-platforms` and `pgc-ri2-conformance`.

Each domain starts at `CR_0` and can add incremental CRs during development.
The federation has its own release sequence. See
`pgc-ri2-transformation/doc/RELEASES.md` for rebaselining and publication.

## 4. Rebuild and check everything

The runner builds the machines and the platform `signed_federated`, then exercises `web_contacts`,
`web_mail_client`, `web_wallet`, `web_shop`, `web_fun`, their federation and the web interface.
It tests two release changes on a copy of Contacts and reports the measures. One run holds the
workspace at a time: a second run refuses to start. A clean run takes about five minutes.

```sh
cd ~/protocol-governed-computing-ri2
bash pgc-ri2-conformance/conform.sh           # use scratch snapshots, evidence and data
bash pgc-ri2-conformance/conform.sh --clean   # move snapshots/, evidence/ and data/ aside, and build them fresh
```

Both modes regenerate tracked artifacts. A clean start checks their bytes
against Git, including `web_contacts/verification/IDENTITIES.txt`. A dirty
start lists changed files for review. Keep the printed scratch folder for
the package examples in sections 8 and 9.

**Read the results.** The final line counts shell checks. A declared open
case that still misses its expectation blocks its check. The runner reports
it separately and exits nonzero for failures. A setup error blocks the
case and fails its enclosing check. The measures count runtime,
state and federation case executions separately from planted defects and
positive controls. Rebuilds and additional transports repeat executions.
State cases assigned elsewhere earn no local pass.

A defect earns law coverage only when it explicitly names a catalog law
and the runner observes the expected refusal. The measures check the
reports against both ordered defect fixtures. Missing or stale reports
fail the check. Mutation detection still reports model predictions.
See `checks.log` and `out/` in the scratch folder for details.

**Use the system in a browser.** After a clean rebuild, run
`pgc-ri2-conformance/testdrive.sh` from the workspace root. It starts one node with the
four members on http://127.0.0.1:7879/ and prints a walk-through. It keeps
the drive in `data/drive/`. Section 7 also shows standalone examples.

A store must be activated before its first request. After `--clean`, the scenario has already
activated `data/web_contacts`. Use a fresh scratch store for this example. For a new data folder, or a new release, check readiness, then activate
at the revision it reports. Readiness only checks and reports. Activation checks the domain, the
release before and the store's revision, and commits once:

```sh
W=~/protocol-governed-computing-ri2
R=$W/pgc-ri2-execution/target/release
S=$W/snapshots/signed_federated.0/web_contacts/releases/0/binding
Q=$(mktemp -d)
mkdir -p "$Q/data/platform/secrets"
cp "$W/data/platform/secrets/web_contacts.secret" "$Q/data/platform/secrets/"
"$R/ready" "$S" --data "$Q/data"
"$R/activate" "$S" --data "$Q/data"
"$R/ready" "$S" --data "$Q/data" --type web_contacts.contact
"$R/run" "$S" contacts.register --signed-in isha.adams@omnibachi.org --data "$Q/data" --evidence "$Q/evidence" --fuel 1000000 first_name=Isha current_email=isha.adams@omnibachi.org web_wallet=false
```

For an existing store, review `ready` and pass the exact `--expect`
arguments it prints to `activate`. Check readiness again if the revision changes.

## 5. Check the platform

Run this after any platform change and before any commit. Check the final count from each command.

```sh
W=~/protocol-governed-computing-ri2
B=$W/pgc-ri2-construction/target/release/construct
SPEC=~/protocol-governed-computing-standards/standards/spec
T=$W/pgc-ri2-transformation/tools
cd $W/pgc-ri2-platforms/platforms/signed_federated
G=construction_proposals/GENESIS_SIGNED_FEDERATED.yaml
C=verification/defects              # the platform's planted defects
python3 -I $T/lanes/check_lanes.py $G | tail -1                                                        # ... 0 refused
python3 -I $T/evidence/check_parity.py $B registry:../../registry $G $C/PARITY_CASES.json | tail -1               # 0 failed
python3 -I $T/tests/baseline_cases.py $B registry:../../registry $G $C/BASELINE_CASES.json --components $W/component_cache | tail -1   # 16 cases, 0 failed
python3 -I $T/tests/construction_cases.py $B $G --components $W/component_cache | tail -1                             # 13 cases, 0 failed
python3 -I $T/tests/acceptance_cases.py $B $G $C/ACCEPTANCE_CASES.json --components $W/component_cache | tail -1      # 7 cases, 0 failed
python3 -I $T/lanes/check_census.py $SPEC $G | tail -1                                                        # every requirement belongs to exactly one place
python3 -I $T/tests/cel_cases.py $W/pgc-ri2-construction/tests/cel_cases.txt | tail -1                    # conditions evaluated alike, 0 failed
K=$W/pgc-ri2-transformation/catalogs
mkdir -p views
python3 -I $T/lanes/check_model_rules.py $K/MODEL_RULES.md $K/COHERENCE_LAWS.md ../../registry/platform-policy/PLATFORM_CONSTITUTION --view views/MODEL_RULES.md
```

`check_model_rules.py` says how many of the model's 122 rules hold, hold in part and wait. Its view lists
each rule with what proves it, or what it waits for.

When parity prints `DIFFERENT`, the two reports wait in the system's temporary folder:

```sh
diff "$(python3 -c 'import tempfile;print(tempfile.gettempdir())')"/parity_py.txt "$(python3 -c 'import tempfile;print(tempfile.gettempdir())')"/parity_rs.txt
```

**Check the rows after changing a constitution.** A constitution's rows decide its requirements, and
each row is the rule for its requirement. This block checks each constitution's rows against the
part of the standard it restates, and writes a reading view per constitution into `views/`, which
joins each row with the standard's text. Git ignores `views/`. Then redraft and reseal the genesis
(section 9c).

```sh
SPEC=~/protocol-governed-computing-standards/standards/spec
T=~/protocol-governed-computing-ri2/pgc-ri2-transformation/tools
cd ~/protocol-governed-computing-ri2/pgc-ri2-platforms/platforms/signed_federated
mkdir -p views
for c in ../../registry/platform-policy/PLATFORM_CONSTITUTION/*.md; do
  p=$(grep -m1 '^  restates:' $c | awk '{print $2}')
  [ $p = model ] && continue      # PPCN_MODEL_RULES holds RI-2's own rules, so no part of the standard matches it
  python3 -I $T/lanes/check_rows.py $c $SPEC/${p}_*.md --view views/$(basename $c)
done
```

**Reading views.** `draw_reading_views.py` writes a view of every artifact a proposal lists, from its
machine block alone. With `--compare` it reports each `.md` whose prose names an identity or a field
that its block does not hold. It reports drift and refuses nothing. The view of a shared policy
artifact, such as a kind definition or a constitution, is the whole artifact: the author's prose, with
the header rows and standard sections the block gives (D59). `--compare` also reports each of those
parts an author wrote out, which only repeats the block.

```sh
python3 -I $T/lanes/draw_reading_views.py views/blocks construction_proposals/GENESIS_SIGNED_FEDERATED.yaml --compare
cd ~/protocol-governed-computing-ri2/pgc-ri2-conformance/web_mail_client
python3 -I "$T/lanes/draw_reading_views.py" "$(mktemp -d)/views" construction_proposals/WEB_MAIL_CLIENT_*.yaml
```

## 6. Look inside a snapshot

**Only a reader with standing reads (SM-13, AI-18).** `signed_federated` gives the operator,
a client and a checker standing. It identifies the operator by a token that only the operator's account can read. The build
writes it once, into `data/platform/operator.token`. Every read names it and the evidence folder,
and leaves a read record there. A read without the token is refused, also on the same machine.

**Each domain on a platform that offers keyed hashing has its own secret (D47).** The build writes it
once, into `data/platform/secrets/<domain>.secret`: 64 hex characters that only its owner can read. Only the
platform's keyed-hash door uses it, through the host. No snapshot, ledger, request, record or
evidence holds it. Deleting it changes every hash the domain makes from then on.

**A computation that hashes with the secret is a side effect (D48).** Its ledger's C-2 says
`reads_only: its inputs and the domain's secret`, and M-1 binds it to the place `domain_secret`. Its
crate in `implementation/` imports `pgc.keyed_hash` and nothing else, and its `INPUT_SETS.json` states
the exact hashes under `STAND_IN_SECRET`, which Python's `hmac` gives.

**A record identified by a keyed address needs the domain's secret (D49).** Its ledger's C-1 says
`identity: the service assigns, as a keyed address`. The store assigns each identifier from its
counter and the secret, so the platform must offer the keyed-hash door. A field the store numbers
within a key says `numbered_within` (D50), and a created record's fixed values are O-1 `sets` (D51).

**Each subdomain's execution records form a chain (D52, D157).** Each names the one before it in
`previous`, and the platform keeps each head in `data/platform/heads/<domain>.<subdomain>.head`, and
the domain's own in `<domain>.head`. Walk one:
`python3 -I pgc-ri2-transformation/tools/evidence/check_chain.py data <domain>.<subdomain> evidence`.

**Read a store.** Each subdomain keeps its records in a file of its own, and the domain's own file
keeps the types, the roles and the domain's own trail (D157). C3-4 of the platform ledger declares the
format (D207):

| Format | The files in `data/<domain>/` | Open one with |
|---|---|---|
| `json`, the default | `<subdomain>.store.json` and `domain.store.json` | Any editor. `holds` lists the records first and the trail last |
| `sqlite` | `<subdomain>.db` and `domain.db` | `sqlite3`, read-only, or DB Browser for SQLite |

Read a store, and never change one: the runtime refuses a file whose content it did not write, and a
store that lacks the file of one of its subdomains. Print a
whole store of either format as one JSON text:
`python3 -I pgc-ri2-transformation/tools/evidence/show_store.py data/<domain>`. The views beside the
store, such as `data/web_contacts/contacts.json`, hold the records alone.

**Open the snapshot explorer**

```sh
W=~/protocol-governed-computing-ri2
"$W/pgc-ri2-snapshot/target/release/inspect" "$W/snapshots" --evidence "$W/evidence" --token "$W/data/platform/operator.token" --serve --open
```

On macOS, `--open` opens the authenticated page in your default browser.
Without `--open`, use the entire private URL printed by this process, including
`?token=…`. The token identifies the operator. The browser sends it on the
first request and then uses a cookie. Allow cookies and stay on `127.0.0.1`
in the same browser. A bookmark to the bare address needs a valid cookie. The
`--as` option only applies to actors identified by a declared name.

Choose **web → R1 → Family rules** for the federation and its
four pinned domain releases. **Manifest members** shows the exact seals
and permitted calls. A missing pin blocks the combined view. **Explorer**
returns to the store. Choose **Compare seals** to see which artifacts
changed between two seals, and which fragments of each one, such as `GS/command`.
Restart the inspector after rebuilding the store.

Each seal needs its own acceptance checks, token ownership and reader
standing. The initial `signed_federated.0:policy` seal lacks the operator
declaration. Choose its **binding** seal to inspect the platform policy.

A seal includes inherited parts. **Parts held by this seal** lists them.
The explorer reads these snapshots without activating stores or running
workflows. To run the four domains together, use `pgc-ri2-conformance/testdrive.sh`.

For Contacts alone, choose **web_contacts → R1 → binding → Rules**.
Search for `WC-3` to see the email check and its message. To restrict
the whole server to one seal, replace `"$W/snapshots"` in the command
with `"$W/snapshots/signed_federated.0/web_contacts/releases/1/binding"`.

For a comparison, choose **Clear all**, select **Domain requirements** and
search for `current_email.matches`. Apply the search and choose **Compare
patterns**. Open **Repeated checks** to compare WC-3 and WC-4. The same
expression applies to registration and a change of email. Open either card
to see the operation, refusal message and source declaration.

Add `--port 7879` after `--serve` when 7878 is taken. Add `?json` to any page's address to see the
answers the page used. On a domain's snapshot, the **Workflows** page shows each atomic workflow on one row, grouped
under the subdomain that owns it: its start paths, steps, bindings, changes, event and the record
types it reads, marking each read across a subdomain. A dash is an absence the ledger decided, and
under each heading are the ledger questions that decide it (D66).

**One question at a time:**

```sh
W=~/protocol-governed-computing-ri2
I=$W/pgc-ri2-snapshot/target/release/inspect
S=$W/snapshots/signed_federated.0/genesis/releases/0/binding
A="--evidence $W/evidence --token $W/data/platform/operator.token"   # who reads, and where each read is recorded
$I $S ${=A} --reads                                                      # the questions this snapshot declares
$I $S ${=A} platform::PBRO_ARTIFACTS_BY_KIND kind=platform_authority     # identities of one kind
$I $S ${=A} platform::PBRO_ARTIFACT_BY_IDENTITY identity=platform::PPAU_OWNER
$I $S ${=A} platform::PBRO_GOVERNANCE_OF identity=platform::PBPL_SIGNED_FEDERATED
$I $S ${=A} platform::PBRO_SNAPSHOT_SELF
$I $W/snapshots/signed_federated.0/web_wallet/releases/0/binding ${=A} platform::PBRO_OPERATIONS system=web_wallet   # each workflow whole, by subdomain
$I $S ${=A} platform::PBRO_DETERMINATIONS_ABOUT identity=platform::PPNP_SIGNED_FEDERATED
$I $S ${=A} --show platform::PPAU_OWNER                                  # one leaf, indented for people
$I $S ${=A} --view platform::PPAU_OWNER                                  # its reading view (D63)
```

**The fuel profile** (D74, D88). A run earns its fuel from the data it is handed: each binding
declares a `base`, a cost `per_record` the store hands back and a cost `per_byte` of the request and
of each store reply. The profile gives one row per workflow step: the workflow, the step, the
component, its three costs, and the runs, median, 95th percentile and maximum fuel that the
execution records under the snapshot show. `peak_percent` is the most any run used of the fuel it
earned. The **Profile** page of `--serve` shows the same rows. To see one binding's costs, show its
leaf:

```sh
B=$W/snapshots/signed_federated.0/web_mail_client/releases/0/binding
$I $B ${=A} platform::PBRO_PROFILE system=web_mail_client
$I $B ${=A} --show web_mail_client::DERB_LIST_INBOX
```

Pick the lines you need. Each answer prints in canonical JSON on one line, with exit status 0. A
refusal prints `refused:` and the reason, with exit status 1. A program calls the same command and
reads standard output.

## 7. Run a domain

Build the domain first (section 3). The runtime loads each component from the snapshot's component
leaf, and checks it against the digest its binding names (D25, RP1). It reads the snapshot's
execution plan, dispatches by integer address (D21), and checks the plan's structure before it runs
anything (D27). Every run writes an execution record, also a refusal and a run that stops with a
closure failure, such as a component that runs out of fuel.

### Run cases and record checks

Section 4 builds the releases. Use the matching case file for each seal.
The checked-in Contacts cases target R1. Section 8 shows how to run R0
from its own package. Section 4 shows a standalone registration.

```sh
W=~/protocol-governed-computing-ri2
C=$W/pgc-ri2-conformance
T=$W/pgc-ri2-transformation/tools
X=$W/pgc-ri2-execution/target/release
B=$W/snapshots/signed_federated.0/web_contacts/releases/1/binding
Q=$(mktemp -d)
"$X/run-cases" "$B" "$C/web_contacts/verification/RUN_CASES_WEB_CONTACTS.json" --evidence "$Q/evidence" --fuel 1000000 > "$Q/run.log"
tail -2 "$Q/run.log"
R=$(awk '/^record /{print $2}' "$Q/run.log")
```

**Check the records separately.** The tool holds each record to the evidence content rule (`PPEC`) and to
the record shape in `PPCN_EVIDENCE_ATTESTATION_PROVENANCE`. Give it a folder to check every record in
it, or `--executions-of` for the runs behind one record. It ends with `0 misses` when all agree.

```sh
python3 -I "$T/evidence/check_records.py" "$W/pgc-ri2-platforms/registry" "$Q/evidence"
python3 -I "$T/evidence/check_records.py" "$W/pgc-ri2-platforms/registry" --executions-of "$Q/evidence/$R.json"
```

### Run a scenario

The Contacts scenario exercises the cast at R0. The Shop scenario exercises orders and expiry at R0. Each starts with fresh data.
The scenarios use the releases in `snapshots/` after `conform.sh --clean`.

```sh
W=~/protocol-governed-computing-ri2
C=$W/pgc-ri2-conformance
X=$W/pgc-ri2-execution/target/release
S=$W/snapshots/signed_federated.0
Q=$(mktemp -d)
mkdir -p "$Q/data/platform/secrets"
cp "$W/data/platform/secrets/"web_{contacts,shop}.secret "$Q/data/platform/secrets/"
"$X/run-scenario" "$S/web_contacts/releases/0/binding" "$C/web_contacts/verification/SCENARIO_WEB_CONTACTS.json" --data "$Q/data" --evidence "$Q/evidence" --fuel 1000000
"$X/run-scenario" "$S/web_shop/releases/0/binding" "$C/web_shop/verification/SCENARIO_WEB_SHOP.json" --data "$Q/data" --evidence "$Q/evidence" --fuel 1000000
```

### Serve the federation

`web.1` pins Contacts R1, Mail Client R0, Wallet R0 and Shop R0.
The mail client uses a stand-in mailbox. The server activates no store
itself. The launcher calls `activate` for each member before
starting the server. Run it from the workspace root.

```sh
pgc-ri2-conformance/testdrive.sh
```

Use `--fresh` only to discard the previous drive. Stop with Ctrl-C.

**A deployment file says which node runs what** (D202). It names each node, its address, its roles, its members and its folders,
and it stays outside every snapshot. `web/deployment/ONE_NODE.json` is the default, and the launcher uses it.
`web/deployment/TWO_NODES.json` places the same members on two nodes. One command starts a node, after each of its members is
activated:

```sh
pgc-ri2-execution/target/release/serve --deployment pgc-ri2-conformance/web/deployment/ONE_NODE.json --node home
```

Members on different nodes talk over TLS 1.3, and each proves itself with a key pair of its own. The pages of a node carry no
encryption, so a node shows them on its own machine alone. No run has used two machines yet: the regression starts both
nodes on one.

**Take the walk.**
Register with Web wallet set to Yes, accept KYC as the contacts administrator,
then sign back in as that person to open their wallets. A shopkeeper creates
an item and a unit. The wallet holder can then join the shop and order it.
The warehouse picks the order. The drive uses test identities and moves no money.

**Inspect membership and permitted calls.** Choose **Members** on the
manifest in section 6, or ask its declared read directly.

```sh
W=~/protocol-governed-computing-ri2
M=$W/snapshots/federations/web/releases/1/manifest
"$W/pgc-ri2-snapshot/target/release/inspect" "$M" --evidence "$W/evidence" --token "$W/data/platform/operator.token" platform::PBRO_ARTIFACT_BY_IDENTITY identity=web::FPMF_WEB
```

**Rebuild and test the federation.** Section 4 builds every domain release
before running the following command against the same store. Use a store
with all predecessor seals. The suite also checks forged manifests,
recovery, deadlines and deliveries over the encrypted link, on one node and on two.

```sh
W=~/protocol-governed-computing-ri2
python3 -I "$W/pgc-ri2-transformation/tools/build.py" federation "$W/pgc-ri2-conformance/web" --workspace "$W" --into "$W"
```

## 8. Release a domain

**Build and verify Contacts R0 and R1.** Set `RUN` to the scratch folder
printed by a successful section 4 run. Its `contacts_release0/` holds a copy of the Contacts
dossier with `CR_0` alone. The repository's own dossier holds `CR_1` too. Work on copies of both, so the
repository keeps its files. Give the two packages one parent folder so
verification can follow the predecessor chain.

```sh
W=~/protocol-governed-computing-ri2
T=$W/pgc-ri2-transformation/tools
PL=$W/pgc-ri2-platforms/platforms/signed_federated
X=$W/pgc-ri2-execution/target/release
I=$W/pgc-ri2-snapshot/target/release/inspect
Q=$(mktemp -d)
mkdir "$Q/first" "$Q/second"
cp -R "$RUN/contacts_release0/web_contacts" "$Q/first/"
cp -R "$W/pgc-ri2-conformance/web_contacts" "$Q/second/"
D0=$Q/first/web_contacts
D1=$Q/second/web_contacts
mkdir "$Q/releases"
python3 -I "$T/build.py" domain "$D0" --platform "$PL" --workspace "$W" --into "$Q/into" --package "$Q/releases" --log "$Q/commands.jsonl" > "$Q/0.log"
R0=$Q/releases/$(awk '/^release /{print $2}' "$Q/0.log")
"$I" --release "$R0"
"$I" --release "$R0" --trace web_contacts::DBWF_REGISTER_CONTACT
"$I" --release "$R0" --view web_contacts::DBWF_REGISTER_CONTACT
"$X/run-cases" "$R0/snapshots/signed_federated.0/web_contacts/releases/0/binding" "$R0/verification/RUN_CASES_WEB_CONTACTS.json" --evidence "$Q/evidence" --fuel 1000000 --trust "$Q/into/data/keys/signed_federated.pub"
python3 -I "$T/tests/release_cases.py" "$I" "$X/run-cases" "$R0" --fuel 1000000 --trust "$Q/into/data/keys/signed_federated.pub"
python3 -I "$T/build.py" domain "$D1" --platform "$PL" --workspace "$W" --into "$Q/into" --package "$Q/releases" --change "$D1/dossier/CR_1_DIFF_WEB_CONTACTS.md" --predecessor "$R0" > "$Q/1.log"
R1=$Q/releases/$(awk '/^release /{print $2}' "$Q/1.log")
"$I" --release "$R1"
```

The package includes the seal chain, dossier, run cases, derivation and
records. A public copy withholds decision logs and keeps their digests.
Inspect it before sharing.

```sh
python3 -I "$T/release/package_to_public_copy.py" "$R0" --out "$Q/public"
"$I" --release "$Q/public/$(basename "$R0")"
```

**Each system has one head.** A snapshot in a domain's chain has one successor in the store, and
construction refuses a second: it reads the roots the names index lists, each naming its baseline. So while a change request is
still being drafted, build it into a scratch store such as `$Q/into`. A store that already holds an
earlier draft refuses the new one as a second head. Start that store again from empty.

**A platform change re-identifies every snapshot.** A change request drafted before it then names a
baseline that no longer exists, and the build refuses it. Point it at the rebuilt predecessor
release:

```sh
python3 -I $T/ledger/check_ledger.py rebase $D1/dossier/CR_1_DIFF_WEB_CONTACTS.md \
  $D1/dossier/CR_0_FULL_DOMAIN_LEDGER_WEB_CONTACTS.md $R0
```

**A change request may remove an artifact.** When the ledger no longer implies an artifact, such as
an event no operation announces, the build lists it under `removes` in the behavior proposal, and
deletes its registry file after the seal. Construction refuses a removal that something still names.

**Prepare a signed release tag.** The tool prints the command. The owner
checks the repository commit and package identity before signing.

```sh
python3 -I "$T/release/package_to_tag.py" "$R0" "$W/pgc-ri2-conformance"
```

## 9. Step by step

The sections below follow the pipeline. Each tool's folder names its stage, and its file name says
what it does: `<from>_to_<to>.py` transforms, `check_<what>.py` checks, and `draw_<what>.py` draws.

| Stage | Tools, in order | Section |
| --- | --- | --- |
| `change_request/` | `contract`, `package_to_ledger`, `draw_diagrams`, `check_cr`, `template_to_schema` | 9a |
| `ledger/` | `check_ledger`, `diff_to_ledger`, `ledger_to_seeds`, `check_capabilities` | 9b, 9e |
| `lanes/` | `seeds_to_platform_lanes`, `check_lane_map`; `ledger_to_models`, `ledger_to_policy`, `ledger_to_behavior`, `ledger_to_components`, `ledger_to_run_cases`; `check_lanes`, `check_models`, `check_rows`, `check_census`, `check_model_rules`, `check_proofs`, `check_premises`, `draw_reading_views` | 5, 9b, 9e |
| `proposal/` | `registry_to_proposal`, then `construct` seals it | 9c, 9d, 9f |
| `evidence/` | `registry_to_derivation`, `check_records`, `rejudge_records`, `check_chain`, `check_parity` | 9e |
| `release/` | `snapshot_to_package`, `package_to_public_copy`, `package_to_tag` | 8 |

`build.py` (section 3) runs every stage after the CR, in order. Run the tools by hand to see one
step at a time, or to find why a step refuses. Each tool takes its content as arguments and holds
none. The shared code they import is in `lib/`: `ledger`, `condition_language`, `model_view` and
`baseline`.

### 9a. Change requests

A domain's change `CR_<n>` is a set of contracts in `dossier/change_requests/cr_<n>/`: the parent
`CR_<n>_PARENT_<DOMAIN>.md`, one child contract per workflow, `CR_<n>_<WORKFLOW>.md`, and the
translation `CR_<n>_TRANSLATION_<DOMAIN>.yaml`, in the short form that
`pgc-ri2-transformation/catalogs/TRANSLATION_FORM.md` defines (D208). Every binding clause carries a permanent name, such
as `register_contact/rule.valid_names`. `pgc-ri2-transformation/catalogs/CR_AUTHORING_GUIDELINES.md`
states the rules, beside the parent and child templates. The tools in `tools/change_request/` read
the contracts, project them into the domain's ledger, draw the diagrams and check the result. Each
takes the parent. `package_to_ledger.py` writes the change's entry in the dossier's manifest, and
every later tool finds the change's files there (D62). Check a dossier with
`python3 -I pgc-ri2-transformation/tools/lib/manifest.py check <dossier>`. `build.py` starts from
the projected ledger, so it runs none of them.

| Tool | Makes |
| --- | --- |
| `contract.py` | Reads the parent and its children, and lists every clause by its permanent name |
| `translation_to_package.py` | Reads a short translation as the full package. `full` prints it, and `reach` lists what a shared entry of a later change replaces |
| `package_to_ledger.py` | The domain's full ledger and decision log in `dossier/`, its case requests in `verification/`, and for a later change its diff. With `--approve <owner>` it records the owner's approval of the package digest in the manifest |
| `draw_diagrams.py` | `diagrams/` beside the parent, committed: records, lifecycles, the workflow map, the rules and the run cases |
| `check_cr.py` | The check report in `carry/`: every clause feeds an element, the rules of form, the state-by-event check, every run case run, RI-2's ledger check on the projection, the committed projection and the diagrams. It ends with the digest the owner approves |
| `template_to_schema.py` | `catalogs/CR_SCHEMA.md`: each kind's fields and values, the rule language and the laws, drawn from RI-2 |

After a change to a contract or the translation, project it, redraw its diagrams, check it, and
record the owner's approval. Then build the domain (section 3).

```sh
W=~/protocol-governed-computing-ri2
C=$W/pgc-ri2-transformation/tools/change_request
P=$W/pgc-ri2-conformance/web_wallet/dossier/change_requests/cr_0/CR_0_PARENT_WEB_WALLET.md
python3 -I $C/contract.py $P
python3 -I $C/package_to_ledger.py $P $W/pgc-ri2-transformation
python3 -I $C/draw_diagrams.py $P $W/pgc-ri2-transformation
python3 -I $C/check_cr.py $P $W $(mktemp -d)/carry
python3 -I $C/package_to_ledger.py $P $W/pgc-ri2-transformation --approve "the web_wallet domain owner"
```

`check_cr.py` projects again into a temporary folder, and writes only its report into `carry/`. It
reports a problem when the committed ledger, decision log, case requests or diff differ from that
projection. `conform.sh` runs these checks for every change it builds.

**A later change holds only what it changes** (D57). A clause or element with a new name adds it,
one with an earlier name replaces it whole and keeps its place, and the value `removed` takes it
out. `package_to_ledger.py` composes `CR_0` to `CR_<n>`, and writes
`dossier/CR_<n>_DIFF_<DOMAIN>.md`, the questions whose answer changed. The diff builds on the head
of the `CR_<n-1>` release, which `--baseline` names the first time; later runs keep the committed
diff's baseline. It refuses unless `diff_to_ledger.py` applies the diff to the full ledger the
projection writes, byte for byte. For example, check web_contacts' wallet and shop paths
against their predecessor:

```sh
P=$W/pgc-ri2-conformance/web_contacts/dossier/change_requests/cr_1/CR_1_PARENT_WEB_CONTACTS.md
python3 -I "$C/check_cr.py" "$P" "$W" "$(mktemp -d)/carry"
```

The build then applies the diff on the `CR_<n-1>` release (section 8). It refuses a diff that
applies to anything but the projected ledger. It also builds the full ledger from scratch, and
refuses a change whose executable snapshot differs from that build beyond the chain.

**A published release's change requests never fold** (D150). Once an instance publishes a release,
every new requirement goes into a later change, so a store that ran the release upgrades along the
chain that built it.

After RI-2's template, kind definitions, ledger laws, condition language or decision log change, redraw the
schema:

```sh
python3 -I $C/template_to_schema.py $W $W/pgc-ri2-transformation/catalogs/CR_SCHEMA.md
```

### 9b. Platform ledgers and seeds

A platform designer answers one platform ledger per platform, copied from the platform template,
and a worker records each confirmed answer in the decision log beside it
(`pgc-ri2-transformation/doc/DOSSIER_PROCESS.md`). Every platform ledger asks the same questions
with the same options. A tool generates one seed per lane from the ledger. Nobody edits a seed.

```sh
T=~/protocol-governed-computing-ri2/pgc-ri2-transformation/tools
cd ~/protocol-governed-computing-ri2/pgc-ri2-platforms/platforms/signed_federated
P="$T/../catalogs/PLATFORM_LEDGER_TEMPLATE.md dossier/CR_0_FULL_PLATFORM_LEDGER_SIGNED_FEDERATED.md dossier/PLATFORM_DECISIONS_SIGNED_FEDERATED.md"
python3 -I $T/ledger/check_ledger.py check ${=P}
python3 -I $T/ledger/check_ledger.py next ${=P}
python3 -I $T/ledger/ledger_to_seeds.py ${=P} dossier/seeds
python3 -I $T/lanes/check_lane_map.py $T/../catalogs/PLATFORM_LEDGER_TEMPLATE.md $T/../catalogs/PLATFORM_LANE_MAP.md dossier/seeds/SEED_POLICY_SIGNED_FEDERATED.yaml dossier/seeds/SEED_BEHAVIOR_SIGNED_FEDERATED.yaml dossier/seeds/SEED_BINDING_SIGNED_FEDERATED.yaml ../../registry/platform-policy/*/*.md $(find registry -name '*.md' | sort)
python3 -I $T/ledger/check_capabilities.py dossier/CR_0_FULL_PLATFORM_LEDGER_SIGNED_FEDERATED.md $T/../catalogs/CAPABILITY_MAP.md construction_proposals/GENESIS_SIGNED_FEDERATED.yaml
```

The first line checks the ledger. The second tells a worker where the ledger stands. The third
regenerates the seeds, and writes them for an incomplete ledger too, because a seed is a draft. The
fourth proves that every artifact the lane map can write from these seeds, with one answer changed
at a time, fits its kind definition (D58). The fifth compares the read operations and capabilities the ledger implies with those the proposal
holds. `local_unsigned`, the example platform, takes the same commands under its own name. In bash,
write `$P` where zsh writes `${=P}`.

### 9c. Redraft and reseal the genesis

A platform policy change changes the genesis identity. Build and accept
the platform in a scratch store before updating dependent CRs. The log
records the commands for proposal generation, component checks and sealing.

```sh
W=~/protocol-governed-computing-ri2
T=$W/pgc-ri2-transformation/tools
B=$W/pgc-ri2-construction/target/release/construct
PL=$W/pgc-ri2-platforms/platforms/signed_federated
Q=$(mktemp -d)
python3 -I "$T/build.py" platform "$PL" --workspace "$W" --into "$Q" --log "$Q/commands.jsonl"
"$B" --accept "$Q/snapshots/signed_federated.0/genesis/releases/0/binding"
```

After a platform change, rebase every later change request onto the new genesis. The script rebuilds each
chain in a scratch store, and changes only the headers that name a predecessor. No approval moves.

```sh
cd ~/protocol-governed-computing-ri2
bash pgc-ri2-transformation/tools/release/rebase_on_genesis.sh
```

Then run the clean rebuild in section 4.

**To keep the stores in the other format,** change one line of the platform's ledger: the answer to
C3-4, from `JSON files` to `SQLite databases`, or back. Log the decision with the digest this command
prints:

```sh
python3 -I "$T/ledger/check_ledger.py" digest "$PL/dossier/CR_0_FULL_PLATFORM_LEDGER_SIGNED_FEDERATED.md" C3-4
```

Then reseal and rebase as above. No domain changes. The clean rebuild starts each data folder again,
because the runtime refuses a store in a format the platform no longer declares.

### 9d. Seal a change against the genesis

A change lists only the files it changes. Replace `<NAME>` and the file list. Add `--removes` and
the identities after the files to remove artifacts.

```sh
W=~/protocol-governed-computing-ri2
B=$W/pgc-ri2-construction/target/release/construct
T=$W/pgc-ri2-transformation/tools
cd $W/pgc-ri2-platforms/platforms/signed_federated
G=$(shasum -a 256 $W/snapshots/signed_federated.0/genesis/releases/0/binding/root.json | cut -c1-64)
python3 -I $T/proposal/registry_to_proposal.py registry <NAME> platform::PPNP_SIGNED_FEDERATED platform_architect construction_proposals/<NAME>.yaml \
  --name signed_federated.0 --baseline $G registry/<lane>/<KIND>/<FILE>.md
$B construction_proposals/<NAME>.yaml --snapshots ../../../snapshots --seal ../../../snapshots --evidence ../../../evidence --components ../../../component_cache
```

### 9e. Domain ledgers and lanes

Use `RUN` from section 8. The copy of R0 carries its own decision log.
The following commands check the full R0 ledger, read the operation digest,
and regenerate the policy, behavior and run cases on a copy through stage 4.

```sh
W=~/protocol-governed-computing-ri2
T=$W/pgc-ri2-transformation/tools
PL=$W/pgc-ri2-platforms/platforms/signed_federated
Q=$(mktemp -d)
cp -R "$RUN/contacts_release0/web_contacts" "$Q/"
D=$Q/web_contacts
L=$D/dossier/CR_0_FULL_DOMAIN_LEDGER_WEB_CONTACTS.md
python3 -I "$T/ledger/check_ledger.py" check "$T/../catalogs/DOMAIN_LEDGER_TEMPLATE.md" "$L" "$D/dossier/DOMAIN_DECISIONS_WEB_CONTACTS.md"
python3 -I "$T/ledger/check_ledger.py" digest "$L" O-1
python3 -I "$T/build.py" domain "$D" --platform "$PL" --workspace "$W" --into "$Q/into" --through 4 --log "$Q/commands.jsonl"
```

Read `$Q/commands.jsonl` to replay an individual command with its recorded
working directory and arguments. Each proposal lists the files its generator
produced. Stage 7 runs the cases and writes the derivation record. Section 8
runs the full chain and packages the result.

### 9f. Components and bindings

Contacts R0 uses platform state operations. Mail Client R0 exercises the
component path. Stage 5 builds and checks each WASM implementation against
the behavior seal. Stage 6 generates the bindings and seals them. Use a
fresh copy and keep the exact component commands in the build log.

```sh
W=~/protocol-governed-computing-ri2
T=$W/pgc-ri2-transformation/tools
PL=$W/pgc-ri2-platforms/platforms/signed_federated
Q=$(mktemp -d)
cp -R "$W/pgc-ri2-conformance/web_mail_client" "$Q/"
python3 -I "$T/build.py" domain "$Q/web_mail_client" --platform "$PL" --workspace "$W" --into "$Q/into" --through 6 --log "$Q/commands.jsonl"
grep 'check-component' "$Q/commands.jsonl"
"$W/pgc-ri2-construction/target/release/construct" --accept "$Q/into/snapshots/signed_federated.0/web_mail_client/releases/0/binding"
```

Stage 5 needs permission to start a stand-in mailbox on loopback.
The log captures the identities of the workflow and its side effect, module paths,
fuel limits, input sets and platform dependencies. Review the generated
bindings under `web_mail_client/registry/domain-binding/` in this copy.

## 10. Clean to ground zero

Use the clean rebuild in section 4. It moves the previous snapshots, evidence
and data into the scratch folder it reports. Keep that folder until you have
recovered any records you need. The component cache is reusable.

## 11. Cut an instance

An instance is one commit on `main` in each of the seven repositories, tagged `instance-<N>`. Its
tree equals the tip of `dev/<N>`, and its only parent is the commit of `instance-<N-1>`. The next
`dev/<N+1>` starts at the exact tip of `dev/<N>`, so the development history stays whole. **`main` starts at
instance 10**, whose commit has no parent. The earlier instances keep their tags. Keep the
detailed notes in [INSTANCES.md](../../.github/INSTANCES.md).

To cut instance `<N>`, commit every repository on `dev/<N>`. Run the clean rebuild in section 4,
and drive the federation once through its pages (section 7, *Serve the federation*). Compare the
identities `snapshots/names.json` holds with the table in INSTANCES.md. Then run the preflight with
all seven worktrees clean. Every step takes the instance number and the release message, the same
message each time.

```sh
bash pgc-ri2-transformation/tools/release/cut_instance.sh <N> check "<message>"
```

After the preflight passes, publish the release.

```sh
bash pgc-ri2-transformation/tools/release/cut_instance.sh <N> publish "<message>"
```

Publication repeats the preflight, and prepares one release commit on `instance-<N-1>` in each
repository. Each repository gets a single atomic push of `main`, the annotated `instance-<N>` tag and
`dev/<N+1>`. The script checks every remote commit and tag against the local release, confirms that
the trees match, and switches each repository to `dev/<N+1>`.

**To start `main` again,** add `--new-root` after the message in every step, as instance 10 did. The release commit then has no
parent, and the push replaces `main` on origin. It replaces only the `main` that the preflight saw.

If a push fails, fix the reported issue and rerun `publish` before starting new work. The script
recognizes matching commits, branches and tags. A push that succeeds in one repository stays
published if another repository fails.

### Retire dev/<N>

After verification, confirm that GitHub uses `main` as the default branch in all seven
repositories. Before starting new work on `dev/<N+1>`, run the retirement step. It checks every
remote default and release identity again, and deletes `dev/<N>` only when the remote tip matches the
one it inspected.

```sh
bash pgc-ri2-transformation/tools/release/cut_instance.sh <N> retire "<message>"
```

## Reference

### The workspace

RI-2 lives in one folder that is not itself a repository. Each repository inside it has its own
git, and nobody runs `git` at the workspace root.

| Folder | Holds |
|---|---|
| `.github/` | The architecture and the instance history |
| `pgc-ri2-transformation/` | The Python tools, the shared catalogs, and the documents about RI-2 in `doc/`, which the README lists. The tools hold no content |
| `pgc-ri2-platforms/` | One folder per platform, such as `platforms/signed_federated/`, in the five folders below, and the registry every platform shares |
| `pgc-ri2-conformance/` | Five web domains, the `web/` federation, shared cast, scenarios, defects, release checks and `conform.sh` |
| `pgc-ri2-construction/` | The Rust construction: admits, refuses, seals and accepts |
| `pgc-ri2-snapshot/` | The snapshot format, the inspector and the condition language, as three Rust crates |
| `pgc-ri2-execution/` | The WebAssembly host, the checks, the runtime, the web interface, the link between members and the mail client, as Rust crates |
| `component_cache/` | A build cache, not part of the produced set: each built component, named `<digest>.wasm`. The component checks run it, and construction copies it into a component leaf when it seals; the runtime never reads it. Deleting it costs only a rebuild |
| `data/` | What runs keep: the platform's effect journal and debug log, each domain's store and views (`web_contacts/`, `web_shop/` and `web_fun/`, from their own scenarios), the chain heads in `platform/heads/`, each domain's bound places, `federations/<federation>/`, what a federation's scenario writes across its members (`web/` holds the four members' stores), and `keys/`, the operator's public key, which each node trusts |
| `signer/` | The operator's private key, readable by its owner alone. The build makes it once and finds it after that. `conform.sh --clean` keeps it. No worker reads it, and nobody commits it |
| `snapshots/` | Sealed snapshots, each in the folder its name gives, such as `signed_federated.0/web_contacts/releases/0/binding/`, holding its root and projections, inside one folder per system that stores each version of each artifact and component once (D43, D61); `names.json`, which binds each name to its identity; and `signatures/`, a signed platform's signature over each identity |
| `evidence/` | Determination records, each named by its digest |
| `.venv/` | The one Python environment |

Every platform and every domain folder has the same five folders, grouped by who writes them:

| Folder | Holds | Who writes it |
|---|---|---|
| `dossier/` | The definition: its manifest, `MANIFEST_<SYSTEM>.yaml`, which lists every file below (D62); a platform or domain ledger, its decision log, its change requests, and a platform's seeds | The designer, through a worker. A tool writes the seeds and each full ledger after the first |
| `registry/` | The lane artifacts, one folder per lane and one per kind | The architect for a platform. The generators for a domain |
| `implementation/` | One folder per component, holding its Rust source | The generators for a mail side effect. A developer for the rest |
| `construction_proposals/` | What construction takes, one file per sealing | `registry_to_proposal.py` |
| `verification/` | The proof: a domain's case requests, run cases and derivation record, and `defects/`, the planted defects | The tools, from the dossier and registry. People write the case requests and the defects |

Construction writes `snapshots/` and `evidence/`. Nobody edits or commits them, and anyone can
rebuild them from the proposals. The standard lives outside the workspace, in its own
organization. RI-2 cites it by revision and never copies it.

### What each check proves

| Check | Proves |
|---|---|
| `check_lanes.py` | The Python reference checker admits the genesis proposal |
| `check_parity.py` | The Python checker and the Rust construction write the same report for the genesis and for every planted defect, and each defect is refused under the row it should name |
| `baseline_cases.py` | A change against a sealed snapshot is admitted or refused as the baseline rules say |
| `construction_cases.py` | What holds by construction's own code holds |
| `acceptance_cases.py` | Acceptance refuses each forged snapshot |
| `check_census.py` | Every requirement of the standard sits in exactly one constitution, or the profile leaves it out with a reason |
| `refusal_coverage.py` | Each condition has a planted defect it refuses, and a lookalike it admits |
| `ledger_cases.py` | The ledger checker finds each planted ledger defect, and admits each lookalike |
| `change_cases.py` | Construction refuses each planted defect in a domain's change against its sealed baseline, such as a step input that resolves to nothing (EX-7) |
| `check_records.py` | Every evidence record holds only the fields the evidence content rule lists, in the shape `PPCN_EVIDENCE_ATTESTATION_PROVENANCE` defines |
| `check_model_rules.py` | Every row and every law belongs to one rule of the model, and each rule names what proves it or what it waits for |
| `check_proofs.py` | Each test a constitution cites exists |
| `check_premises.py` | Each premise of a proof stands on a law or a test, and Lean checked the proof as it is |
| `rejudge_records.py` | Each recorded decision follows again from its record and the sealed snapshot |
| `check-component` | A component exports the core-module interface, imports only what it declares, replies within its fuel with the same bytes each time, and gives every run case that reaches it the outcome the case expects. Its measuring runs give the binding's costs |
| `run-cases` | Every run case ends, end to end through the runtime, in the outcome, result class, refusal, output and kept entry its case expects, and the runtime catches each planted component |
| `run-scenario` | A domain's story, told in requests, reaches each outcome it expects, starts the runs it names, and exercises every operation |
| `release_cases.py` | A release verifies, runs from an empty folder, and refuses each altered or missing member, down its chain |
| `head_cases.py` | Construction reseals the same successor, and refuses a second head |
| `measures.py` | The four measures: law coverage, defect detection, mutation detection and escapes |

### Git

- Development happens on `dev/<N>` in every repository. Nobody commits to `main` directly: `main`
  holds one commit per instance, tagged `instance-<N>` (section 11).
- A release tag, `release/<domain>/cr-<n>`, is signed by the owner (section 8).
- A commit message carries no co-author or tool line. Attribution lives once, in the README of
  `pgc-ri2-transformation`.

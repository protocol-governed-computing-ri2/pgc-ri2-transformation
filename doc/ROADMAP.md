# RI-2 roadmap

This document holds the work RI-2 has not done yet. The standard states the general
rules. `DECISIONS.md` records every decision already made, and
`.github/INSTANCES.md` what each instance holds.

## 1. Direction

1. **The standard leads.** Its `v2` states every general rule, and each slice builds toward it.
   RI-2 keeps no compatibility with earlier instances.
2. **The conformance suite is the regression.** `pgc-ri2-conformance` holds the members and the cases
   that prove them, and each slice adds the cases for what it builds. A case states its expected
   result before it runs, and a blocked case never counts as a pass.
3. **One shared platform, autonomous domains.** The eight state operations alone read and change
   records (D104). Domains declare, and add components only for computations and outside effects.
4. **Federation means independent authorities.** A true federation's members answer to two or more
   authorities, and each accepts it.
5. **The documents change in batches.** A slice notes its changes in its working plan, and folds them into
   the standard's draft or RI-2's own documents when it closes.

## 2. The slices

### Slice 1 — the eight state operations, proven by web_contacts

The platform gains its eight state operations, and every record operation goes through them. A new
domain, `web_contacts`, exercises each one, in the new repository `pgc-ri2-conformance`.

The slice is closed. `web_contacts` runs every operation through the state operations, with no
component. A commit checks the store's revision under its lock, a request identity makes a retry
safe, and a release readies, migrates or retires each record type. `conform.sh` is RI-2's regression
(D105 to D111). The instance 7 review hardened the slice (D112 to D121),
and one web interface now serves every domain release (D122).

### Slice 2 — contracts and the web federation

The slice is closed. Every member is specified by its change requests. Each start path of a
workflow has one grant (D206). Four members, `web_contacts`, `web_mail_client`, `web_wallet` and
`web_shop`, run under four authorities in the federation `web`. `web_fun` runs standalone. A published release's change requests
never fold (D150). See [Releases](RELEASES.md) for the numbering rules.

Slice 2 leaves two pieces of its scope open, and section 4 lists each:

- `web_fun` joins, upgrades and leaves the federation through a governed exit;
- the platform keeps each record type apart in the store, the inspector and the traces.

### Slice 3 — principals and roles, then stores per subdomain

Slice 3 is done, and instance 9 publishes it.

**Part A, principals and roles.** Every run names the person or system who acted, and the role
they acted in. A person signs in once, through a link sent to their email address, and acts in
every role they hold. A grant names roles, never people. Each domain keeps its role holdings as
governed records, and one page assigns and revokes them. `2e` §3.8
states the rules.

**Part B, stores per subdomain.** Each subdomain keeps its own store: its records, its trail, its
revision check and its chain of execution records. A run writes only its subdomain's store (D157).
The rest of runtime scaling, workers, leases, queued runs and measures, changes only the execution
engine, and the owner closed it as outside the research.

**Done when** every execution record names a principal and a role, each subdomain keeps its own
store and chain, and instance 9 is published.

### The rebaseline

The rebaseline is closed. RI-2 implements the model of `1b`, each domain holds one release and
web_contacts two, and the regression proves the result on the running system.

### The final baseline

The owner decided on 2026-12-27 that `signed_federated` is the platform of RI-2's final baseline. One snapshot runs on one
node or on many, and only the deployment file changes.

**The shape.**

- **Each domain runs in one worker, on one node.** A node may run several domains. One writer per domain keeps the
  records correct, as it does today.
- **A domain moves whole.** The operator stops it, moves its data, and changes its line in the deployment file.
- **`local_unsigned` stays as an example.** Nothing in the regression, the release or the test drive uses it. Its page says so.
- **Runtime scaling stays out.** Several workers for one domain need a use that asks for throughput.

**The platform promises things about roles, and one node or many can keep them.**

| Promise today | Reworded |
|---|---|
| No executing node holds the signing key | The worker role never reads the signing key. The signer role alone holds it, and it works only when construction seals |
| No executing node holds the evidence store | The worker role may add evidence. It may never change or remove it |
| Only the boundary node is reachable from outside | Only the boundary role accepts connections from outside |
| The coordinator, before each run | The promise goes. One worker per domain needs no coordinator |
| Network segmentation | Roles on different nodes talk only over the encrypted link |

A role is an account or a container, so one machine can keep roles apart. Each promise that stays gets a check when the
platform starts, and a planted breach that the check refuses. A promise that nothing can check goes.

**Part 1 is done** (D197 to D199), and RI-2 follows the standard's `v2` (D200).

1. `signed_federated` allows outside effects: eight ledger answers (B-6 and C6-1 to C6-7), the two doors, and their
   bindings and components. All five domains build on it with their dossiers unchanged.
2. The platform ledger takes the reworded promises.
3. The regression, the platform's planted defects, the federation `web`, the release tools and the test drive move to
   `signed_federated`.
4. The tools create the operator's key once and find it, so nobody types it.

**Part 2 is done** (D202 to D204).

1. A deployment file names each node, its address, and the members and roles it runs. It stays outside the snapshot. The
   default file, `web/deployment/ONE_NODE.json`, puts everything on one machine.
2. The link between members takes network addresses and is encrypted. Each member proves itself with its own key.
3. One command starts a node from the deployment file.
4. A closure failure's record names what was missing, and why (EN-8).

The four members of `web` run from one set of snapshots, on one node and on two, with only the deployment file changed. The
federation's story ends with the same records. The regression runs both nodes on one machine.

### Publication

1. The standard has settled. Every general rule sits in its `v2` text, and RI-2 keeps
   its own choices. RI-2 changes where the text asks for it.
2. The owner has declared `v2`. Instance 10 is the final baseline (runbook §11), and `main` starts at it.
3. A fresh clone built and passed, and the repositories are public.
4. Instance 11 adds the front page and the citation, and changes documents only. Zenodo archives it, as one record for all
   seven repositories.
5. Instance 12 adds the PyPI packages (`doc/PYPI_PACKAGES.md`). They are built from its tag, and the owner uploads them.
6. The site omnibachi.org then presents RI-2.
7. Instance 13 writes every domain as rules. It has no PyPI packages: the owner publishes them again from a later instance.
8. Instance 14 organizes the platform by seven concerns, and signs who approves each domain's rules. It has no PyPI packages.

**RI-2 follows `v2`** (D205). RI-2 made the changes its final text asks for, with one genesis seal and one clean regression.

### Domains that are cheap to grow

The owner opened this slice on 2026-12-28, because a domain was too hard to scale. A domain grows with every
operation, and the platform grows with new kinds and capabilities. So each keeps its own artifacts, its own
measures and its own releases.

1. **A workflow holds everything that belongs to it alone** (D206). Done: a new operation adds one artifact,
   where it added five.
2. **The platform declares the format of its stores,** JSON files by default (D207). Done.
3. **People write less for each operation.** Done: the next slice gave each rule one place (D214).
4. **The defects of the domains and the platform get their fixes.** The owner decides each change to what a
   domain does.
   - web_contacts: a person proves a new address before it counts (D209). Done.
   - The platform: whose record it is comes before the entries, a blank entry counts as left out, a new store
     takes its first requests side by side, and construction refuses a condition the engine cannot evaluate
     (D210). Done.
5. **Reserved codes lay out a workflow, and each component has one artifact** (D212). Done: a reader sees what
   every workflow holds by its codes, and an operation that reaches an outside system adds three artifacts,
   where it added four.

### Rules in the change request

The slice is closed (D214 to D216). An owner answers questions in plain words, and approves the rules below them. A generator builds
each of the five domains from its rules alone, and a player works out every test case beside the engine. `WRITING_A_DOMAIN.md` gives
the process, and `catalogs/RULE_CATEGORIES.md` the ten categories.

## 3. Open questions

Each question is answered when a slice reaches it.

| Question | Where it is stated | Reached by |
|---|---|---|
| Whether `registry` becomes a store class, for records that keep every revision apart from logs | Here | A member that needs one |
| What a caller receives for a run the platform queued and has not finished | Here | Queued runs |
| Whether a subdomain's terms replace the domain's terms or add to them | Here | A domain whose subdomains share a word |
| Where a system declares its subsystems and the capabilities expected of each | Here | The NHC-OS case |
| Synchronous queries, consent bounds, the owner registry, nested federations, contract mappings and members on different platforms | Here | The NHC-OS case |

## 4. What waits

| Work | Waits for |
|---|---|
| Consent: a consent domain, consent projections and the stale-consent policy | An event that must carry a person's name or address |
| Namespaces `<owner>.<domain>`, with an owner registry | Two members that share a domain name |
| Runtime scaling: workers, runs routed to a partition by their key, leases as hints, queued runs, measures and a proof under load. The check at commit alone decides correctness | A use of RI-2 that needs throughput; the research needs none |
| A store that notices an older copy of a file. The runtime refuses a store when something outside changed, emptied or removed one of its files (D211). An older copy, put in the file's place, still opens, because each file names only its own last commit | The next change of the store |
| Uniqueness that compares as each field states. The store ignores letter case and outer spaces on every unique field. web_wallet and web_shop keep a contact reference "compared exactly", so a reference that differs only in letter case counts as taken. web_contacts gives every reference in one form, so none differs that way today | The next change of the platform's policy, because the field must state how it compares |
| A check on the place that a component's binding names. When it names the wrong one, every case passes and the entries go to another file | The next change of the generator |
| A later change that takes a rule away | A domain that needs it |
| A mail that tells the old address about a changed email, and a time limit for an address that waits | web_contacts' owner asks for it |
| Several workers for one domain, and members on different platforms | Runtime scaling |
| `web_mail_server`: a mail server for omnibachi.org, such as a self-hosted Stalwart, which gives cast members such as gomer.adams@omnibachi.org working mailboxes, and later encrypted mail | A slice after slice 2 |
| The operator's stop of one workflow, with its record (R8, `3c` §7.2) | RI-2 is public |
| Following a protected value into logs, queues and kept answers (R4, `3e` §13) | RI-2 is public |
| The records each evidence obligation asks for (R35, `3e` §12) | RI-2 is public |
| A domain that narrows `signed_federated`, sealed on it (R36) | RI-2 is public |
| A member that uses a relation type (R37) | A domain that needs one |
| The authority gaps that the inspector's **Authority** and **Authorization** pages list. The platform keeps who holds the role that accepts for each authority, and the owner signs which key approves each domain's rules. Nothing yet compares that key's holder with the person whom the platform keeps, and the platform's and a federation's changes carry no signature (CA-14). Replacing the owner's key, withdrawing a key before its successor, and keys in hardware belong to a production system. Signing each sealed release waits until a second person holds a role. The owner replaces a domain's stakeholder by a recorded act, without the signatures that CA-18 asks for. No declared read returns who holds a role, who proposed and accepted an artifact, what a person may do, or who may change an artifact | The owner's decision to build them |
| Pages that people reach from another machine. They carry no encryption yet, so each node shows them on its own machine alone, and a person signs in on each node | The first use that needs it |
| What each check assumes (EN-16), and a review as a basis, by a role other than the author (EV-24) | The first binding that rests on a review |
| A member release judged against the duties it accepted, and a person's recorded decision where no check can tell (CO-13) | The first member whose own rule meets a duty |
| A condition that refuses a workflow which keeps an erasable value from a reply (CO-10) | The first reply that carries one |
| Four questions the platform ledger may need: the kinds a snapshot must use, the workflows it must hold, the values the environment supplies, and whether each required domain is an authority | The next review of the platform ledger's questions |
| A shorter life for one request, named by the caller (D178) | A caller that needs one |
| A governed exit: `web_fun` joins, upgrades and leaves the federation, and every call, delivery and replay after its exit is refused | Slice 3, or the first member that leaves |
| Confidentiality per record type: the store keeps each record type apart, the profile grants inspector standing per domain and record type, and a trace keeps an identifier's keyed digest in place of its plain value | A member that holds regulated identifiers beside others, as `web_wallet` does |
| A replay that repeats a list: a member asks for it in its own CR, as a declared retention rule construction checks | A member that needs one |
| Platform release 1: the builder selects a platform release, and the store refuses to replace a released name (D42) | The first published platform release |
| Large-object payloads, retention classes and resolvers | A member that needs them |
| Bounded pages: a query reads at most one page of a declared size | A member that needs a ceiling on one request's work |
| Fuel as a time slice | Profile data showing that parallel load needs it |
| More component languages, under the same rules | A member that needs one |
| Research into the smallest vocabulary, and into the checks and proofs that show every rule in every case. The order of events for one record is the next rule to prove | RI-2 is public |
| The independent conformance checker, built from the written formats alone (D10) | A stable design set. Its repository's name is open |

## 5. Rules that hold throughout

1. Each part has one parent, and each domain belongs to one subsystem.
2. A run changes only its subdomain's record types, and only through the state operations.
3. One atomic workflow owns each transition.
4. Every read is declared.
5. One event per successful run.
6. A run starts only through a grant, within its domain's policy.
7. A domain is admitted whole.
8. Authored artifacts hold no code, and code holds no rules.

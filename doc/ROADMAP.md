# RI-2 roadmap

This document holds the work RI-2 has not done yet. The design documents in `../design/` state the
target. `../design/DESIGN.md` records every decision already made, `SOTU.md` the current state, and
`.github/INSTANCES.md` what each instance holds.

## 1. Direction

1. **The design leads.** `../design/` states the target design, and each slice builds toward it.
   RI-2 keeps no compatibility with earlier instances.
2. **The conformance suite is the regression.** `pgc-ri2-conformance` holds the members and the cases
   that prove them, and each slice adds the cases for what it builds. A case states its expected
   result before it runs, and a blocked case never counts as a pass.
3. **One shared platform, autonomous domains.** The eight state operations alone read and change
   records (D104). Domains declare, and add components only for computations and outside effects.
4. **Federation means independent authorities.** A true federation's members answer to two or more
   authorities, and each accepts it.
5. **The design documents change in batches.** A slice notes its design changes in its working plan,
   and folds them into `../design/` when it closes.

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

The slice is closed. Every member is specified by contract CRs: a parent, one child contract per
workflow and a translation, with a permanent name on every binding clause. Each workflow has one
grant set (D149). Four members, `web_contacts`, `web_mail_client`, `web_wallet` and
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
governed records, and one page assigns and revokes them. [Design 2c §9](../design/2c_design_system_actors_framework.md)
states the design.

**Part B, stores per subdomain.** Each subdomain keeps its own SQLite database: its records, its
trail, its revision check and its chain of execution records. A run writes only its subdomain's
database (D157). The rest of runtime scaling, workers, leases, queued runs and measures, changes
only the execution engine, and the owner closed it as outside the research.

**Done when** every execution record names a principal and a role, each subdomain keeps its own
database and chain, and instance 9 is published.

### The rebaseline

The rebaseline is closed. RI-2 implements the model of design 1c, each domain holds one release and
web_contacts two, and the regression proves the result on the running system.

### Publication

1. The designs and the standard settle: general rules move into the standard's `v2` draft, and RI-2 keeps
   its own choices. [STANDARD_MAP.md](STANDARD_MAP.md) gives each section its place. RI-2 changes where the text asks for it.
2. The owner cuts instance 10 (runbook §11), then `v2`.
3. The repositories go public.

RI-2 changes only for this work. A rule that fails stops it until the owner decides. Any other idea waits
in section 4.

## 3. Open questions

Each question is answered when a slice reaches it.

| Question | Where it is stated | Reached by |
|---|---|---|
| Whether `registry` becomes a store class | Design 3b §15 | A member that needs one |
| Where a system declares its subsystems and the capabilities expected of each | Design 2b §8 | The NHC-OS case |
| Synchronous queries, consent bounds, the owner registry, nested federations, contract mappings and members on different platforms | Design 2a §13 | The NHC-OS case |

## 4. What waits

| Work | Waits for |
|---|---|
| Consent: a consent domain, consent projections and the stale-consent policy | An event that must carry a person's name or address |
| Namespaces `<owner>.<domain>`, with an owner registry | Two members that share a domain name |
| Runtime scaling: workers and partitions, leases, queued runs, measures and a proof under load | A use of RI-2 that needs throughput; the research needs none |
| A changed email waits until the new address confirms it, so the answer never says whether that address is registered | Many people use web_contacts, or its owner asks for it |
| `signed_federated` allows outside effects: eight ledger answers (B-6 and C6-1 to C6-7), the doors `PBCS_OBSERVE_EXTERNAL` and `PBCS_MUTATE_EXTERNAL`, and their bindings and components. In a scratch trial, web_mail_client and web_fun then built on it unchanged and passed every run case. The other three domains already pass on it. The federation `web` then needs a version on this platform | The change in which RI-2 follows `v2`, which reseals each genesis anyway |
| One snapshot on one node or many, with each domain on one node. The link between members takes network addresses and encryption. A deployment file says which node runs each member and each role, and stays outside the snapshot. `signed_federated` also promises things about its nodes that nothing checks, such as an evidence store that no executing node holds. Each promise gets a check at start, or a form that one node can meet too | A slice of its own, after `signed_federated` allows outside effects |
| Several workers for one domain, and members on different platforms | Runtime scaling |
| Signed releases: the package carries the operator's signatures, and the verifier checks them | A federation member on a signed platform |
| `web_mail_server`: a mail server for omnibachi.org, such as a self-hosted Stalwart, which gives cast members such as gomer.adams@omnibachi.org working mailboxes, and later encrypted mail | A slice after slice 2 |
| The operator's stop of one workflow, with its record (R8, design 3e §2) | RI-2 is public |
| Following a protected value into logs, queues and kept answers (R4, design 3e §5.2) | RI-2 is public |
| The records each evidence obligation asks for (R35, design 3e §4) | RI-2 is public |
| A domain that narrows `signed_federated`, sealed on it (R36) | RI-2 is public |
| A member that uses a link type (R37) | A domain that needs one |
| *Link type* becomes *relation type*: kind `relation_type`, code `DPRL`, in the vocabulary, the kind definitions, both platforms, ledger question C-4, the tools, the runtime and the design | The change in which RI-2 follows `v2`. It reseals the genesis anyway |
| The gaps that the inspector's **Authorization** page lists. No declaration says who may assign a role, which role accepts for each platform authority (CA-14), or who signs for a new domain owner (CA-18). No declared read returns who holds a role, who proposed and accepted an artifact, what a person may do, or who may change an artifact | The change in which RI-2 follows `v2` |
| The RI-2 [Field Guide](FIELD_GUIDE.md), a parked draft: who uses it, when, and where it belongs. Its terms, recipes and refusals are then checked against RI-2 again | The owner's decision, after RI-2 follows `v2` |
| Four questions the platform ledger may need, kept in [profile_authoring](profile_authoring/README.md): the kinds a snapshot must use, the workflows it must hold, the values the environment supplies, and whether each required domain is an authority | The next review of the platform ledger's questions |
| A shorter life for one request, named by the caller (D178) | A caller that needs one |
| A governed exit: `web_fun` joins, upgrades and leaves the federation, and every call, delivery and replay after its exit is refused | Slice 3, or the first member that leaves |
| Confidentiality per record type: the store keeps each record type apart, the profile grants inspector standing per domain and record type, and a trace keeps an identifier's keyed digest in place of its plain value | A member that holds regulated identifiers beside others, as `web_wallet` does |
| A replay that repeats a list: a member asks for it in its own CR, as a declared retention rule construction checks | A member that needs one |
| Platform release 1: the builder selects a platform release, and the store refuses to replace a released name (D42) | The first published platform release |
| Large-object payloads, retention classes and resolvers | A member that needs them |
| Bounded pages: a query reads at most one page of a declared size | A member that needs a ceiling on one request's work |
| Fuel as a time slice | Profile data showing that parallel load needs it |
| More component languages, under the same rules | A member that needs one |
| The independent conformance checker, built from the written formats alone (D10) | A stable design set. Its repository's name is open |
| Standard revision `v2`, from `PROPOSED_STANDARD_REVISION.md` | The rebaseline's proof as built, then the owner's cut |

## 5. Rules that hold throughout

1. Each part has one parent, and each domain belongs to one subsystem.
2. A run changes only its subdomain's record types, and only through the state operations.
3. One atomic workflow owns each transition.
4. Every read is declared.
5. One event per successful run.
6. A run starts only through a grant, within its domain's policy.
7. A domain is admitted whole.
8. Authored artifacts hold no code, and code holds no rules.

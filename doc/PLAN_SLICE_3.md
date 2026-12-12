# Slice 3 — federation

Slice 3 composes domains into a federation. RI-2 proves it on the domains it already has, so no
step invents data. The proving federation is `regression_suite`: today's six domains, under one
manifest, with a few real links between them. A cast of test users then tells one story across the
links, and that story exercises what NHC-OS needs.

## The proving federation

Each member keeps its own ledger, snapshot chain and owner. The manifest only points to them.

| Member | Its NHC-OS role | Links it takes part in |
|---|---|---|
| `web_wallet` | Person and identity: it registers and accepts people | Publishes `USER_ACCEPTED` |
| `address_book` | A personal record: each person's contacts | Publishes `CONTACT_ADDED` |
| `web_mail` | A notification service | Starts on events from address_book and web_shop |
| `web_shop` | A provider: it sells to accepted people | Keeps a projection of accepted users; publishes `ORDER_SHIPPED` |
| `book_library` | A member with no links | None |
| `collatz_conjecture` | A member with no links | None |

Members with no links stay in the manifest. They prove that a manifest allows only the interactions
it lists.

## What the federation owns

A federation owns one concern: which members compose, and which interactions it admits between
them. Each other concern stays with the party that owns it today.

| Concern | Owner | Where it lives |
|---|---|---|
| Which members compose, and which interactions are allowed | The federation | Its manifest, generated from its ledger |
| A service contract no single member owns | The federation | Its registry: the interface's shape only |
| A federation scenario and its cast | The federation | Its `verification/` |
| What a domain publishes, subscribes to and projects | The domain | Its own ledger and lanes |
| Who may start a run, and when | The domain | Its constitution's standing policy |
| What an event or contract means | The publishing domain | Its sealed snapshot |
| The manifest kind and its laws | The platform policy | The shared policy registry, beside every other kind contract |
| Admitting a manifest | Construction | Its code, which holds no rule |
| Carrying events between members | The platform | Its relay, in the runtime |

The federation holds no domain policy, no behavior lanes and no component code. It runs nothing. A
domain that leaves takes its own artifacts with it, and the manifest only stops pointing to it.

## The cast

`regression_suite/verification/CAST.json` names a handful of test users once: each one's name,
email address and role. Every federation scenario draws its requests from the cast, so no step makes
up a person. The mail goes to the stand-in mail server, so no message leaves the machine.

## Steps

Each step adds one capability, ends with the regression passing, and adds its planted defects.

### 3a — the skeleton

| Work | Detail |
|---|---|
| Federation dossier | `regression_suite/` in three folders, with a ledger copied from a new federation ledger template. Its questions name the federation and list the members |
| Manifest | A kind that names each member by its release and binding identity. The machine generates it from the ledger |
| Admission | Construction accepts each member's snapshot, and refuses an unknown or repeated member |
| Store | `snapshots/federations/regression_suite/<version>/`, outside every platform |
| Inspector | A Members page: each member, its release and its binding identity |

**Done when:** manifest version 0 lists the six members with no links, seals, and the inspector shows
it.

#### 3a in detail

**The lane.** The kind vocabulary gains a fifth lane, `federation_policy`, and two kinds. Their
contracts sit in the shared policy registry, beside every other kind contract, and seal in each
platform's genesis.

| Kind | Code | Category | Declares |
|---|---|---|---|
| `federation_profile` | `FPNP` | Normative | The federation's name, its steward, and the platform whose policy judges its manifest |
| `federation_manifest` | `FPMF` | Normative | Each member: its domain, its release name and its binding identity |

A new authority, `platform::PPAU_FEDERATIONS`, governs both kinds. Through it the platform gives a
federation steward standing to propose a manifest.

**The laws.** Two laws join the catalog, each with planted defects:

| Law | Rule | Stops at |
|---|---|---|
| F1 | Each member is a sealed domain binding that the store holds, that passes acceptance, and that sits on the federation's platform | Construction |
| F2 | Each domain appears once in a manifest version | Construction |

F1 reads other snapshots, so construction checks it through the store, as it checks a baseline. The
kind contract holds the rule's row, and construction's code names that row in a refusal.

**The name and the store.** A seal gains a fourth part, `manifest`. Construction seals
`regression_suite.0@local_unsigned.0:manifest`. The name says which platform's policy judged it,
and the part places it outside every platform folder:
`snapshots/federations/regression_suite/releases/0/manifest/`. The names index binds it as it
binds any seal.

**The dossier.** `pgc-ri2-federations/regression_suite/` holds three folders:

| Folder | Holds |
|---|---|
| `dossier/` | The manifest of files, the ledger copied from `catalogs/FEDERATION_LEDGER_TEMPLATE.md`, and the decision log |
| `registry/` | `federation-policy/FEDERATION_PROFILE/` and `FEDERATION_MANIFEST/`, which the machine generates |
| `construction_proposals/` | The manifest's proposal |

The federation ledger template asks two questions at first. Question F-1 asks for the name, the
steward and the platform. Question F-2 asks for each member, by its domain and release name. The
designer names releases. The machine looks up each release's binding identity in the store and
writes it into the manifest, so a person never copies a digest.

**The tools.**

| Tool | Does |
|---|---|
| `tools/lanes/ledger_to_federation.py` | Generates the profile and the manifest from the federation ledger and the store |
| `build.py federation <folder>` | Checks the ledger, generates, drafts the proposal, seals and accepts |
| `construct` | Admits the manifest under F1 and F2, and seals it in the federations folder |
| `inspect` | The **Members** page reads the manifest through the existing artifact reads, and lists each member with its release and binding identity |

**Standing.** Platform ledger question A-25 gains "a federation steward for federations", so the
profile's `proposers` lists `federation_steward`, and the standing rule recognizes a federation
proposal by its kinds. A-2 admits `FPNP` and `FPMF`.

**The ripple.** The genesis changes: a new lane, two kinds, an authority and the standing. The genesis
is resealed, and the rebase script rebuilds every chain on it.

**Proof.** `regression.sh` gains a federation section. It builds `regression_suite`, seals and accepts
its manifest, reads its members, and refuses planted defects: an unknown binding identity, a policy
seal named as a member, a repeated domain, and a member on another platform.

### 3b — the first event across domains

address_book publishes `CONTACT_ADDED`. web_mail starts `send_message` on it and mails the new
contact an introduction. The event carries the contact, with its email address.

| Work | Detail |
|---|---|
| Publishing | An event is private by default. A domain ledger answer publishes it |
| Subscription | web_mail's ingress gains an event path that names another member's event. The manifest lists the subscription |
| Relay | The platform copies each published event the manifest routes from the publisher's log to the subscriber's inbox. The subscriber's listener delivers it as today. No domain reads another's store |
| Authority | web_mail's standing policy authorizes the run. The manifest authorizes the interaction |

**Done when:** adding a contact puts one introduction in the stand-in inbox, and a repeat adds none.

### 3c — a projection

web_shop keeps a projection of web_wallet's accepted users, fed by `USER_ACCEPTED`. Only an accepted
user may place an order.

| Work | Detail |
|---|---|
| Projection kind | A record type fed only by another member's events. It names its source and a freshness bound |
| Freshness | A rule that reads the projection refuses when the projection is older than its bound |

**Done when:** a user web_wallet has not accepted cannot order, and an accepted one can.

### 3d — a notice from the shop

`ORDER_SHIPPED` carries the customer's projected record. web_mail mails the customer a shipping
notice.

**Done when:** a shipped order puts one notice in the customer's inbox.

### 3e — a service contract, a join and a leave

A `notification` service contract names the commands a notifier accepts. web_mail implements it,
and a second small notifier joins in a new manifest version. An assignment record chooses the
notifier, and routing follows it. A later version lets web_mail leave through a governed exit.

**Done when:** notices follow the assignment, and the leave loses no notice.

### 3f — the federation scenario

`SCENARIO_REGRESSION_SUITE.json` tells one story with the cast:

1. Ann registers in web_wallet, and the compliance officer accepts her.
2. Ann adds Bob to her address book, and Bob receives an introduction.
3. Ann buys a widget in web_shop. The shop ships it, and Ann receives the notice.
4. An unaccepted visitor tries to order, and the shop refuses.

`regression.sh` replays it and writes its report, one row per step, across every member.

## Decisions to make

| Question | Recommendation |
|---|---|
| Where does a federation live? | A new repository, `pgc-ri2-federations`, one folder per federation. Repositories follow the people who do the work (D17), and a federation's steward is neither a platform architect nor a domain designer. It holds only what the federation owns |
| Which lane holds the manifest? | A fifth lane, federation policy (`FP`), so the manifest kind reads `FPMF` |
| When do namespaces become `<owner>.<domain>`? | At step 3e, when a second notifier may share a domain name. Until then each member keeps its name |
| Where does consent live? | Its own step after 3f, once a link needs it, such as a person allowing shipping notices |

## Waits

- Members on different platforms, and the relay between them (paper 01, open question 6).
- Synchronous queries across domains.
- The NHC-OS newborn trace, which the roadmap first named as the proving case. `regression_suite`
  exercises the same mechanics on running domains.

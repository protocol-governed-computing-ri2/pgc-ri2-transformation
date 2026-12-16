# Design 1b — Terms

This document fixes one name for each thing in RI-2. Every design document, artifact, tool message and
conversation uses only these names. When a new thing needs a name, this document gains it
first.

Each entry gives the term, what it means, and how it relates to its neighbours. Section 9 lists
the names RI-2 has retired and what replaces each one.

## 1. The whole and its parts

Two views describe the same software. Stakeholders see a system, its subsystems and their
domains. Governance sees a flat set of domains, each under its own authority, which a federation
composes.

| Term | Meaning |
|---|---|
| **System** | The whole that stakeholders care about, such as a national health care system or an online services system. It states the outcomes the whole must provide |
| **Subsystem** | A stakeholder's grouping of domains that serve one major business purpose, such as finance or primary care. It exists for stakeholders only: governance reads the domains directly. Each domain belongs to exactly one subsystem. Two vendors may provide domains of the same subsystem |
| **Federation** | The governed composition of domains. A federation manifest names each member domain's sealed release and every permitted interaction between members. A domain may belong to several federations |
| **Platform** | The governed unit that runs domains. It defines the kinds, the state workflows and the execution guarantees every domain on it uses |
| **Domain** | The governed unit of business policy. It has one owner, one ledger, one policy and one snapshot chain. Construction admits a domain whole |
| **Subdomain** | A bounded part of a domain. It owns its record types, and its records change only through its own atomic workflows. It is the boundary of a transaction |
| **Governed unit** | A platform, a domain or a federation. Each has one dossier, one ledger and one snapshot chain, and answers to one authority |
| **Member** | A domain that a federation manifest lists |
| **Authority** | The party that decides changes to a governed unit's rules. A platform names its authorities (`PPAU`). A domain may be an authority of its own (`DPAU`) |
| **Concern** | A domain that answers to another authority instead of being one |

A federation whose members answer to one authority is a **composition**. A federation whose
members answer to two or more authorities, each of which accepts it, is a true federation.

## 2. Behavior

| Term | Meaning |
|---|---|
| **Business capability** | Something the system must be able to do, such as accepting a user. "Capability" alone always means a business capability |
| **Capability surface** | The set of business capabilities within a boundary |
| **Atomic workflow** | The one workflow that carries one business capability (`DBWF`). It decides whether the business allows an action and which record changes the action requires. Construction refuses two atomic workflows that carry the same capability |
| **State workflow** | One of eight platform workflows that alone read and change stored records and record types (`PBSW`). Section 3 lists them |
| **Workflow** | An atomic workflow or a state workflow. "Workflow" alone means either |
| **Operation** | The name by which a caller invokes an atomic workflow, such as `web_wallet.accept_user` |
| **Intent** | The input schema of an atomic workflow, declared once in its workflow artifact |
| **Step** | One unit of work in an atomic workflow: a component contract or a state workflow call |
| **Guard** | A condition on a step that ends the run with a declared outcome or lets it go on. It tests only a lifecycle state, a field comparison, existence or uniqueness |
| **Component** | One core WebAssembly module that realizes a step. The snapshot names it by the digest of its bytes |
| **Component contract** | What a component must accept and return (`CC`) |
| **Component transform** | A component that computes values from its inputs alone (`CT`) |
| **Component side effect** | A component that acts outside the run, such as sending mail (`CS`). Only state workflows change stored records |
| **Run** | One execution of an atomic workflow, from its trigger to its outcome |
| **Transaction** | The set of record changes the platform commits together or discards together. Each run has one transaction, inside one subdomain |
| **Outcome** | The declared result class a run ends in, such as `user_accepted` or `refused_not_awaiting_review` |
| **Actor** | A person or machine outside the workflow that may start a run when authorized (`AC`) |

## 3. State

| Term | Meaning |
|---|---|
| **Record type** | The declaration of one kind of record: its fields, identity rule, uniqueness rules and lifecycle. It is an object type (`DPOT`) or a link type (`DPLT`) |
| **Record** | One stored instance of a record type, such as the user `U17`. "Record" alone always means a business record |
| **Field** | One named value of a record |
| **Transition** | One lifecycle change of a record type. Exactly one atomic workflow owns each transition |
| **Declared read** | A record type outside its own subdomain that an atomic workflow reads, listed in its intent |
| **Projection** | A record type that copies another subdomain's or member's facts. The owning subdomain stays the authority for those facts |
| **Erasure** | A change that removes named fields of a record for good. Events carry only fields that stay for the record's whole life |
| **Trail** | The ordered list of events a domain keeps |
| **Revision** | The number of a record's committed change. Each commit gives the record a new revision |
| **Selection** | An authorized, bounded set of records that `READ_RECORD` returns |
| **Store class** | How a subdomain's records are kept: `mutable_record` keeps the current revision, and `append_only_log` keeps every revision |
| **Request identity** | The stable identity of one request, tied to its caller and input. A retry with it returns the committed outcome |
| **Effect journal** | The platform's log of what each component side effect asked the outside world to do, and the receipt it got |

The eight state workflows:

| | Record type, in a release | Record, in a run |
|---|---|---|
| Create | `CREATE_RECORD_TYPE` | `CREATE_RECORD` |
| Read | `READ_RECORD_TYPE` | `READ_RECORD` |
| Update | `UPDATE_RECORD_TYPE` | `UPDATE_RECORD` |
| Delete | `DELETE_RECORD_TYPE` | `DELETE_RECORD` |

The platform defines each one once, and every platform profile references the same eight. Many
runs may call the same state workflow at once.

"Atomic" as an adjective appears only in "atomic workflow". A transaction **commits together**. The
ACID property keeps its own name, **atomicity**.

## 4. Interaction

| Term | Meaning |
|---|---|
| **Trigger** | What starts a run: a command, an event or a deadline |
| **Command** | An actor's request to run an operation |
| **Event contract** | The declaration of the one event an atomic workflow announces: its name, meaning and carried values (`EV_`, `DBEV`) |
| **Event** | One immutable occurrence of an event contract. A run announces it only after its transaction commits. It reports a fact. Each receiver's own standing policy decides whether it may act |
| **Deadline** | A trigger the scheduler raises when a record has spent its declared time in a state |
| **Ingress** | How each trigger fills an atomic workflow's intent (`TI_`, `DBTI`). Each atomic workflow has one |
| **Egress** | What each outcome returns to the caller (`TE_`, `DBTE`). Each atomic workflow has one |
| **Actor rule** | The rule of a constitution that lets an actor issue a command |
| **Standing policy** | The rule of a constitution that lets an event or a deadline start a run |
| **Join** | A wait for several events before a run starts |
| **Listener** | The platform part that delivers each new event to the workflows that wait on it |
| **Scheduler** | The platform part that alone reads the clock and raises deadlines |
| **Subscription** | A manifest entry that lets one member receive one event another member publishes |
| **Relay** | The platform part that copies each subscribed event into the subscriber's trail |
| **Service request** | A request from one member that asks another member to act and reply |
| **Outside service** | A service beyond the platform that a component side effect reaches, such as a mail provider |

## 5. Governance and construction

| Term | Meaning |
|---|---|
| **Lane** | One of the four tracks of authored artifacts: platform policy (`PP`), platform behavior (`PB`), domain policy (`DP`) and domain behavior (`DB`). A federation adds federation policy (`FP`) |
| **Kind** | A type of artifact, such as workflow or object type. Each kind belongs to one lane |
| **Kind code** | Four letters that name a kind: the lane, then the kind, as in `DBWF` |
| **Dossier** | Everything that defines a governed unit's requirements: its dossier index, ledger, decision log and change requests |
| **Dossier index** | The file that lists every file of a dossier the tools read (`INDEX_<UNIT>.yaml`) |
| **Ledger** | The questions a governed unit answers, with each answer the designer confirmed |
| **Decision log** | The record of each decision behind a ledger answer |
| **Change request** | A signed change to a ledger, numbered `CR_<n>` |
| **Profile** | The artifact that says what a governed unit is and what it claims: platform (`PPNP`), domain (`DPNP`) or federation (`FPNP`) |
| **Constitution** | A policy artifact whose rows state the rules a governed unit enforces |
| **Condition** | A cross-artifact rule written in the condition language |
| **Law** | A rule that every ledger of a template must satisfy |
| **Proposal** | The list of artifacts a proposer hands to construction |
| **Construction** | The machine that admits or refuses a proposal, and seals what it admits |
| **Compiler** | A machine-side component. The word names machine-side components only |
| **Snapshot** | A sealed, content-addressed tree of artifacts and components. Its digest is its identity |
| **Release** | A domain's sealed snapshots for one change request |
| **Genesis** | A platform's first sealed snapshots |
| **Baseline** | The sealed snapshot a proposal builds on |
| **Manifest** | A federation's sealed list of member releases and permitted interactions (`FPMF`). "Manifest" alone always means this |
| **Binding** | An artifact that ties a declaration to something operational: the component that realizes a step, or the placement where runs execute |
| **Placement** | Where runs execute: one node, several processes, or several federated nodes |
| **Readiness** | The check that a deployment holds every sealed record type, binding and recovery facility before its first run |
| **Evidence** | What the machines write about each decision. Only machines write it |
| **Determination record** | One piece of evidence: what was decided, under which rules, about which input |
| **Run record** | The determination record of one run |
| **Delivery record** | The determination record of one delivery of an event |

## 6. People

| Term | Meaning |
|---|---|
| **Designer** | The person who decides a ledger's answers |
| **Worker** | The person or agent who asks the designer and records confirmed answers |
| **Owner** | The person who accepts a governed unit's changes |
| **Steward** | The person who maintains a federation's ledger |
| **Operator** | The person who holds a signed platform's key |

## 7. The three sets

| Term | Meaning |
|---|---|
| **Authored set** | What people write: ledgers, profiles, constitutions, workflows and the other lane artifacts |
| **Implementation** | The component source people write under the authored set's declarations |
| **Produced set** | What machines write: snapshots, projections and evidence |

## 8. Citing documents

RI-2's design documents live in `design/`, numbered by part and letter. A citation names a
design document with the word "design", as in "design 2a §7.4". A bare label, such as `6c` §7,
names a part of the PGC standard.

| Part | Design documents |
|---|---|
| 1 The model | design 1a, model and foundation; design 1b, terms |
| 2 Composition | design 2a, systems, subsystems and federations; design 2b, domains and subdomains |
| 3 Workflows | design 3a, atomic workflows; design 3b, state workflows and records; design 3c, events; design 3d, transports |
| 4 Process and formats | design 4a, dossier process; design 4b, change requests; design 4c, condition language; design 4d, release package |

## 9. Retired names

| Retired name | Use instead |
|---|---|
| Domain Atom, DA, Functional Atom | Atomic workflow |
| State Atom, SA, in the sense of one record | Record |
| State Atom, SA, in the sense of a platform workflow | State workflow |
| Platform Atom, PA | Placement |
| Atom, as a noun | Atomic workflow, state workflow or record, as meant |
| `CREATE_SCHEMA`, `READ_SCHEMA`, `UPDATE_SCHEMA`, `DELETE_SCHEMA` | `CREATE_RECORD_TYPE`, `READ_RECORD_TYPE`, `UPDATE_RECORD_TYPE`, `DELETE_RECORD_TYPE` |
| `CREATE_INSTANCE`, `READ_INSTANCE`, `UPDATE_INSTANCE`, `DELETE_INSTANCE` | `CREATE_RECORD`, `READ_RECORD`, `UPDATE_RECORD`, `DELETE_RECORD` |
| Schema, in the sense of a record's declaration | Record type |
| Logical record, instance | Record |
| Capability contract, capability transform, capability side effect | Component contract, component transform, component side effect |
| System, in the sense of a platform or a domain | Governed unit |
| Outside system | Outside service |
| Dossier manifest, `MANIFEST_<SYSTEM>.yaml` | Dossier index, `INDEX_<UNIT>.yaml` |
| Atomic commit | Commits together |
| Intents and receipts, the runtime's log of outside effects | Effect journal |
| R1a, R1b, R2a and the other R labels | design 1a, design 1b, design 2a and so on |

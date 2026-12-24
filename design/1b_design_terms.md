# Design 1b — Terms

This glossary fixes one name for each thing in RI-2. Every design document, artifact, tool message
and conversation uses only these names, and a new thing gains its name here first. A definition
describes what must remain true across implementations. Codes, file names and examples show how
RI-2 represents those concepts. Section 8 explains citations. Section 9 helps readers interpret
older material.

## 1. The whole and its parts

Two views describe the same software. Stakeholders see a system, its subsystems and their
domains. Governance sees a flat set of domains, each under its own authority, which a federation
composes.

| Term | Meaning |
|---|---|
| **System** | The whole that stakeholders care about, such as a national health care system or an online services system. It states the outcomes the whole must provide |
| **Subsystem** | A stakeholder's grouping of domains that serve one major business purpose, such as finance or primary care. It exists for stakeholders only: governance reads the domains directly. Within a given system view, each domain belongs to exactly one subsystem. Two vendors may provide domains of the same subsystem |
| **Federation** | A governed arrangement among domains that retain their own authority. A federation manifest names each member domain's sealed release and every permitted interaction between members. A domain may belong to several federations |
| **Platform** | The governed unit that runs domains. It defines the kinds, the state workflows and the execution guarantees every domain on it uses |
| **Domain** | The governed unit of business policy. It has one owner, one ledger, one policy and one snapshot chain. Construction admits a domain whole |
| **Subdomain** | A bounded part of a domain. It owns its record types, and its records change only through its own atomic workflows. It is the boundary of a transaction |
| **Governed unit** | A platform, a domain or a federation. Each has one dossier, one ledger and one snapshot chain, and answers to one authority |
| **Member** | A domain that a federation manifest lists |
| **Authority** | The party that decides changes to a governed unit's rules. A platform names its authorities (`PPAU`). A domain may be an authority of its own (`DPAU`) |
| **Concern** | A domain that answers to another authority instead of being one |

Every member must accept the federation. A **composition** has one authority across all members.
A **true federation** has two or more distinct member authorities. Count authorities, even when
one authority governs several member domains.

## 2. Behavior

| Term | Meaning |
|---|---|
| **Business capability** | A business decision or action, such as accepting a user. Its scope and meaning determine what counts as the same capability. A requirement makes it mandatory. A permission alone leaves it optional. "Capability" alone always means a business capability |
| **Capability surface** | The set of business capabilities within a boundary |
| **Policy** | The rules governing which capabilities and actions a scope allows, requires or excludes |
| **Specified behavior** | The capabilities a release undertakes to provide, with the conditions and outcomes of each action |
| **Coverage** | Each required stakeholder capability has a declared provider. Several domains may provide it |
| **Allocation** | The assignment of each specified capability within a domain to exactly one atomic workflow |
| **Atomic workflow** | The one workflow that carries one business capability (`DBWF`). It decides whether the business allows an action and which record changes the action requires. Within a domain, construction refuses duplicate assignments of the same declared capability |
| **State workflow** | One of eight privileged platform operations (`PBSW`). Four manage record types during releases. Four access records within the calling run’s transaction. Section 3 lists both groups |
| **Workflow** | An atomic workflow or a state workflow. "Workflow" alone means either |
| **Operation** | A named action a caller may request. A business operation invokes an atomic workflow. A record operation invokes a state workflow inside the current run |
| **Intent** | The atomic workflow’s declaration of its business operation, inputs, reads and permitted changes. The declaration identifies any required record key |
| **Step** | One unit of work in an atomic workflow: a component contract or a state workflow call |
| **Guard** | A condition on a step that ends the run with a declared outcome or lets it go on. It tests only a lifecycle state, a field comparison, existence or uniqueness |
| **Component** | An executable implementation of a component contract. A binding identifies the implementation by content digest. RI-2 represents it as a core WebAssembly module by default (D22) |
| **Component contract** | What a component must accept and return (`CC`) |
| **Component transform** | A component that computes values from its inputs alone (`CT`) |
| **Component side effect** | A component that acts outside the run, such as sending mail (`CS`). Only state workflows change stored records |
| **Run** | One execution of an atomic workflow, from its trigger to its outcome |
| **Transaction** | One run’s unit of commit within a subdomain. A successful run commits its outcome, event and any record changes together. A read-only run changes no business records |
| **Outcome** | The specific result of a run, such as `user_accepted` or `refused_not_awaiting_review` |
| **Result class** | The category that egress assigns to an outcome. For example, `refused_not_awaiting_review` belongs to the `refused` class |
| **Actor** | A person or machine outside the workflow that may start a run when authorized (`AC`) |

## 3. State

| Term | Meaning |
|---|---|
| **Record type** | The declaration of one kind of record: its fields, identity rule, uniqueness rules and lifecycle. It is an object type (`DPOT`) or a link type (`DPLT`) |
| **Record** | One stored instance of a record type, such as the user `U17`. "Record" alone always means a business record |
| **Field** | One named value of a record |
| **Transition** | One lifecycle change of a record type. Exactly one atomic workflow owns each transition |
| **Declared read** | A record type the atomic workflow declares it may read in its domain. `affects` covers types the workflow may change. `reads` lists additional types in the same or another subdomain |
| **Projection** | A local record type that holds selected facts from another scope. The source retains authority. The reader declares how current the copy must be |
| **Erasure** | Permanent removal of specified values within the declared retention boundary. A local commit proves only local removal. Completion requires evidence for every covered copy |
| **Trail** | The ordered list of events a domain keeps |
| **Revision** | The identifier of a committed version of one record. A commit advances the revision of each record it changes |
| **Selection** | An authorized, bounded set of records that `READ_RECORD` returns. Its step names the fields it shows and the most records it returns |
| **View** | A file the platform writes beside a domain's store after each commit, for people to read, such as `contacts.json`. It keys each record by the field its record type names as `key`, or by the record's identifier when the type names none. A person reads a view only through an operation that lists its records and finds no caller's account. The store stays the truth |
| **Reservation** | A set of fields of one record type that share their values: a value held in any of them is unavailable to every other record, in any of them |
| **Public response** | The outputs a run returns to its caller: those its egress names, taken from the step that ended the run |
| **Migration** | The change a new revision of a record type makes to every existing record. The platform's own migration gives each new optional field its empty value and drops each removed field |
| **Store class** | How a subdomain's records are kept: `mutable_record` keeps the current revision, and `append_only_log` keeps every revision |
| **Request identity** | An identifier bound to the caller, operation and original input. A retry recovers an existing committed outcome. Conflicting reuse fails. Pending work remains distinguishable from a completed request |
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
| **Event** | An immutable fact recorded with a successful run’s commit. Delivery follows commitment. A receiving workflow needs its own authority to act |
| **Deadline** | A trigger the scheduler raises when a record has spent its declared time in a state |
| **Ingress** | How each trigger fills an atomic workflow's intent (`TI_`, `DBTI`). Each atomic workflow has one |
| **Egress** | What each outcome returns to the caller (`TE_`, `DBTE`). Each atomic workflow has one |
| **Security binding** | The binding that holds every grant of one atomic workflow (`DESB`). Each workflow has one, outside its membership |
| **Grant** | One way a workflow may start, with the authority behind it: a command from the actors it names, or an event, request, reply or deadline. A run starts only through a grant |
| **Actor rule** | The condition of a command grant over the actor who issues the command |
| **Standing policy** | The constitution's row that states why an event or a deadline starts a run. The grant for that trigger admits the run |
| **Join** | A wait for several events before a run starts |
| **Listener** | The platform part that delivers each new event to the workflows that wait on it |
| **Scheduler** | The platform part that alone reads the clock and raises deadlines |
| **Subscription** | An admitted path for delivery of a declared event to a receiver. The domain admits a local path. Cross-domain delivery also requires a manifest entry |
| **Relay** | The platform part that copies each subscribed event into the subscriber's trail |
| **Delivery** | One attempt to convey an event to a particular receiver. It can settle without starting a run. Retries retain the event identity |
| **Causation** | The link from a run to the command, event or deadline that triggered it |
| **Correlation** | The association of requests, runs and events belonging to one business process |
| **Service contract** | The requests a provider accepts, the replies it returns and the facts it publishes. Several providers may implement the same contract |
| **Service request** | A request from one member that asks another member to act and reply |
| **Outside service** | A service beyond the platform that a component side effect reaches, such as a mail provider |

## 5. Governance and construction

| Term | Meaning |
|---|---|
| **Lane** | A grouping of declarations by responsibility. Platform and domain each have policy, behavior and binding lanes. Federation policy governs interactions between members |
| **Part** | A sealed group of one member's leaves in a snapshot, with its own digest: policy, behavior or binding, or a federation's manifest. Each lane's artifacts seal into the part its lane names, and a component's bytes seal into its member's binding part. Parts seal in order: policy, behavior, binding |
| **Kind** | A category of artifact, such as workflow, object type or binding. The category determines the applicable checks |
| **Kind code** | A stable identifier for an artifact category. RI-2 uses four letters: the lane, then the kind. For example, `DBWF` identifies an atomic workflow |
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
| **Construction** | The process that evaluates a proposal under declared rules, records its decision and seals what it admits |
| **Admission** | A decision that a proposal satisfies its applicable rules. A run still requires authorization |
| **Closure** | The condition in which all required decisions have a declared basis, references resolve and all applicable specification checks pass |
| **Compiler** | A tool that translates declarations into a target representation under specified rules. It is always a machine-side part: the human side has lanes |
| **Snapshot** | A sealed, content-addressed state of a governed unit. Its digest identifies exactly what the seal covers |
| **Release** | The complete set of sealed parts for one approved change to a governed unit. A domain release identifies the snapshot under which its workflows execute |
| **Genesis** | A platform's first sealed snapshots |
| **Baseline** | The sealed snapshot a proposal builds on |
| **Manifest** | A federation's sealed list of member releases and permitted interactions (`FPMF`). "Manifest" alone always means this |
| **Binding** | An artifact that ties a declaration to something operational: the component that realizes a step, the placement where runs execute, or the grants that let a workflow start |
| **Placement** | Where runs execute: one node, several processes, or several federated nodes |
| **Readiness** | The condition in which a deployment has verified its required record types, bindings, permissions and recovery facilities. It can be ready with zero business records |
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
| **Authored set** | Declarations for which a person or authority supplies and approves the meaning, including ledger decisions and policies |
| **Implementation** | The component source people write under the authored set's declarations |
| **Produced set** | Outputs derived from approved inputs under declared rules, including generated artifacts, snapshots and evidence. A derived output must remain traceable to its inputs |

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

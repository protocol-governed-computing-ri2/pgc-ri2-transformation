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
| **Federation** | A governed arrangement among domains that retain their own authority. Its manifest names each member's sealed release and every permitted crossing. Its constitution states the duties the members owe together. A domain may belong to several federations |
| **Platform** | The governed unit that runs domains. It defines the kinds, the state operations and the guarantees every domain on it relies on |
| **Domain** | The governed unit of business policy. It has one owner, one ledger, one policy and one snapshot chain. Construction admits a domain whole |
| **Subdomain** | A bounded part of a domain. It owns its record types, and its records change only through its own atomic workflows. It is the boundary of a transaction |
| **Governed unit** | A platform, a domain or a federation. Each has one dossier, one ledger and one snapshot chain, and answers to one authority |
| **Road** | Everything one kind of owner declares: the platform road, the domain road or the federation road |
| **Track** | The role a declaration plays on its road: policy says what must hold, behavior says what to do, and binding says who and what makes it real. The federation road has a policy track alone |
| **Lane** | One track of one road, such as the domain behavior lane. RI-2 has seven. Folders and tools carry the lane's name |
| **Level** | How far a thing stands from a running system. Level 3 is the language that defines kinds, level 2 the kinds, level 1 the declarations of one governed unit, and level 0 what runs produce |
| **Member** | A domain that a federation manifest lists |
| **Authority** | The party that decides changes to a governed unit's rules. A platform names its authorities (`PPAU`). A domain may be an authority of its own (`DPAU`) |
| **Concern** | A domain that answers to another authority instead of being one |

Every member must accept the federation. A **composition** has one authority across all members.
A **true federation** has two or more distinct member authorities. Count authorities, even when
one authority governs several member domains.

The model describes a system in five layers (design 1a §2). Business intent and requirements are their
inputs.

| Term | Meaning |
|---|---|
| **Business intent** | What a system is for: the purpose its stakeholders state. Always written in full, because "intent" alone names a workflow's declaration (Section 2) |
| **Requirement** | An obligation that follows from business intent, or from a rule of the standard |
| **Language** | Layer 1, what can be expressed. In full, the **specification language**: its vocabulary, relations, grammar, type system and semantics. It says what a term means, and binding says which real thing the term refers to |
| **Canonical vocabulary** | The concepts, kinds and categories of the language. The kind vocabulary (`PPKV`), the kind definitions (`PPKD`) and this glossary hold it together |
| **Rules** | Layer 2, what must hold. The language can express a constraint, and a rule imposes it |
| **Specification** | Layer 3, what one system declares: one finite set of declarations and their links |
| **Execution** | Layer 4, what may happen: the records, and the histories the specification allows. A run is one occurrence of execution |
| **Binding**, as a layer | Layer 5, who and what makes a specification real, and how that is verified. Section 5 defines a binding as a declaration |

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
| **State operation** | One of the eight operations of the platform (`PBSW`) that alone read and change records and record types. Four manage record types during releases. Four access records within the calling run's transaction. Section 3 lists both groups |
| **Workflow** | An atomic workflow |
| **Operation** | A named action a caller may request. An atomic workflow carries it out. "State operation" always keeps its first word |
| **Intent** | The atomic workflow’s declaration of its business operation, inputs, reads and permitted changes. The declaration identifies any required record key |
| **Step** | One unit of work in an atomic workflow. It takes one of three forms: a call of a component contract, a call of a state operation, or a service request to another member. Steps run forward only |
| **Guard** | A condition on a step or a start path that ends the run with a declared outcome or lets it go on. It tests who calls, a lifecycle state or a field of the record. A guard only tests. Every choice of a change sits in the workflow |
| **Component** | An executable implementation of a transform, a side effect or a door. A realization binding identifies it by content digest. RI-2 represents it as a core WebAssembly module (D22) |
| **Component contract** | One step's inputs, outputs and outcomes, and its form: a check, a transform or a side effect (`DBCC`) |
| **Check** | The form of component contract that the platform's condition evaluator realizes. It runs the rules of the constitution that name its operation |
| **Transform** | A pure computation that realizes a component contract (`DBCT`). Its result depends on its inputs alone |
| **Side effect** | An action outside the run that realizes a component contract, such as sending mail (`DBCS`). It says whether it observes or changes the outside system. Only state operations change stored records |
| **Door** | An operation the platform offers to components (`PBCS`). It is pure, or it observes or changes an outside system |
| **Outside system** | A system beyond the platform that holds state of its own, such as a mail server (`PPOS`). Its declaration says what its answers are trusted for |
| **Run** | One execution of an atomic workflow, from its trigger to its outcome |
| **Transaction** | One run’s unit of commit within a subdomain. A successful run commits its outcome, event and any record changes together. A read-only run changes no business records |
| **Outcome** | The specific result of a run, such as `user_accepted` or `refused_not_awaiting_review` |
| **Result class** | The category that egress assigns to an outcome. For example, `refused_not_awaiting_review` belongs to the `refused` class |
| **Actor** | A person, a role or a member that may start a run when a grant admits it (`DBAC`) |
| **Reader** | A person who may read the governance through a platform's read operations (`PBAC`) |

## 3. State

| Term | Meaning |
|---|---|
| **Record type** | The declaration of one kind of record: its fields, identity, uniqueness rules, lifecycle and owner (`DPRT`) |
| **Relation type** | The declaration of how records of two record types connect, and what happens to the link when one goes (`DPRL`). A subdomain owns each relation type and each record type |
| **Record** | One stored instance of a record type, such as the user `U17`. "Record" alone always means a business record |
| **Field** | One named value of a record |
| **Protected field** | A field that its record type marks with one or more classes, such as `contact_details`. Nobody learns it, or anything worked out from it, except through a disclosure |
| **Disclosure** | A row of a constitution that lets one actor learn one class of protected value, or one outcome that reveals it, about themselves or about others |
| **Transition** | One lifecycle change of a record type. Exactly one atomic workflow owns each transition |
| **Declared read** | A record type the atomic workflow declares it may read in its domain. `affects` covers types the workflow may change. `reads` lists additional types in the same or another subdomain |
| **Projection** | A local record type that holds selected facts from another member. The source retains authority. The record type declares how current the copy must be |
| **Erasure** | Permanent removal of specified values within the declared retention boundary. A local commit proves only local removal. Completion requires evidence for every covered copy |
| **Trail** | The ordered list of events a domain keeps |
| **Revision** | The identifier of a committed version of one record. A commit advances the revision of each record it changes |
| **Selection** | An authorized, bounded set of records that `READ_RECORD` returns. Its step names the fields it shows and the most records it returns |
| **View** | A file the platform writes beside a domain's store after each commit, for people to read, such as `contacts.json`. It keys each record by the field its record type names as `key`, or by the record's identifier when the type names none. A person reads a view only through an operation that lists its records and finds no caller's account. The store stays the truth |
| **Reservation** | A set of fields of one record type that share their values: a value held in any of them is unavailable to every other record, in any of them |
| **Public response** | The outputs a run returns to its caller: those its egress names, taken from the step that ended the run |
| **Migration** | The change a new revision of a record type makes to every existing record. The platform makes only safe changes: it adds a new type or an optional field with its empty value. Construction refuses any other change |
| **Store class** | How a subdomain's records are kept: `mutable_record` keeps the current revision, and `append_only_log` keeps every revision |
| **Request identity** | An identifier bound to the caller, operation and original input. A retry recovers an existing committed outcome. Conflicting reuse fails. Pending work remains distinguishable from a completed request |
| **Effect journal** | The platform's log of what each side effect asked the outside world to do, and the receipt it got |
| **Uncertain outcome** | The declared outcome of a run whose outside change nobody could confirm |

The eight state operations:

| | Record type, in a release | Record, in a run |
|---|---|---|
| Create | `CREATE_RECORD_TYPE` | `CREATE_RECORD` |
| Read | `READ_RECORD_TYPE` | `READ_RECORD` |
| Update | `UPDATE_RECORD_TYPE` | `UPDATE_RECORD` |
| Delete | `DELETE_RECORD_TYPE` | `DELETE_RECORD` |

The platform defines each one once, and every platform profile references the same eight. Many
runs may call the same state operation at once.

"Atomic" as an adjective appears only in "atomic workflow". A transaction **commits together**. The
ACID property keeps its own name, **atomicity**.

## 4. Interaction

| Term | Meaning |
|---|---|
| **Trigger** | What starts a run: a command, an event, a service request, a reply or a deadline |
| **Command** | An actor's request to run an operation |
| **Event** | The one fact a committed run announces (`DBEV`). Its declaration gives the name, the meaning and the carried values. Delivery follows the commit, and each receiver needs a grant of its own to act |
| **Deadline** | A trigger the scheduler raises when a record has spent its declared time in a state |
| **Ingress** | Each start path of an atomic workflow: its trigger, how it fills the inputs, and its guard (`DBTI`). Each atomic workflow has one |
| **Egress** | What each outcome returns to the caller (`DBTE`). Each atomic workflow has one |
| **Interaction** | A trigger, the start path that takes it, and the grant that permits it, taken together. A manifest also permits it when it crosses members |
| **Grant set** | Every grant of one atomic workflow, one per start path (`DEGS`). It stands outside the workflow's own members |
| **Grant** | The permission for one start path of a workflow, with the owner's reason. A command grant names the actors it admits and the facts the platform must have proved about them. A run starts only through a grant |
| **Identification** | How the platform establishes who an actor or a reader is: the method, the facts it proves, how long it lasts and what it takes on trust (`DEID`, `PEID`) |
| **Boundary** | The protocols that reach the platform, the methods by which it knows a caller, and who can reach it (`PEIB`) |
| **Join** | A start path that takes its trigger only while a record stands in a state the path names |
| **Listener** | The part of the runtime that carries out the delivery declaration (`PBDY`): it takes each new event, request and reply to the workflows that wait for it |
| **Scheduler** | The part of the runtime that alone reads the clock and raises deadlines |
| **Subscription** | An admitted path for delivery of a declared event to a receiver. The domain admits a local path. Cross-domain delivery also requires a manifest entry |
| **Relay** | The part of the runtime that copies each permitted event, request and reply into the receiving member's trail |
| **Delivery** | One attempt to convey an event, a request or a reply to one receiver. It can settle without starting a run. A retry keeps the identity of what it delivers |
| **Causation** | The link from a run to the trigger that started it |
| **Correlation** | The association of requests, runs and events belonging to one business process |
| **Service contract** | One request a domain serves for other members, and its replies (`DBSC`). Several members may serve the same contract |
| **Service request** | A request from one member that asks another member to act and reply |

## 5. Governance and construction

| Term | Meaning |
|---|---|
| **Part** | A sealed group of one member's leaves in a snapshot, with its own digest: policy, behavior or binding, or a federation's manifest. Each lane's artifacts seal into the part its lane names, and a component's bytes seal into its member's binding part. Parts seal in order: policy, behavior, binding |
| **Kind** | A category of declaration, such as atomic workflow, record type or grant set. Its kind definition states its fields, its relations and its rules (`PPKD`) |
| **Category** | What a kind may refer to, and what it may do. There are seven: definitional, normative, contractual, operational, participatory, binding and evidential. Each track admits only some of them |
| **Kind code** | A stable identifier for a kind. RI-2 uses four letters: two for the lane, then two for the kind. For example, `DBWF` identifies an atomic workflow. The kind vocabulary (`PPKV`) lists every code |
| **Dossier** | Everything that defines a governed unit's requirements: its dossier index, ledger, decision log and change requests |
| **Dossier index** | The file that lists every file of a dossier the tools read (`MANIFEST_<UNIT>.yaml`) |
| **Ledger** | The questions a governed unit answers, with each answer the designer confirmed |
| **Decision log** | The record of each decision behind a ledger answer |
| **Change request** | A signed change to a ledger, numbered `CR_<n>`. `CR_0` gives every answer, and a later one gives the answers that change |
| **Profile** | The artifact that says what a governed unit is and what it claims: platform (`PPNP`), domain (`DPNP`) or federation (`FPNP`) |
| **Constitution** | A policy artifact whose rows state the rules a governed unit enforces (`PPCN`, `DPCN`, `FPCN`). A domain's constitution also lists its capabilities, separations and disclosures. A federation's lists its duties |
| **Separation** | A row of a constitution that keeps acts apart: two roles nobody holds together, or an operation a role's holder may not take on their own record |
| **Duty** | What the members of a federation owe together: an action, its subject, a time, and who learns of the result |
| **Condition** | A rule written in the condition language. A row of a constitution names it, and it has one home |
| **Law** | A rule about how declarations fit together. The regression plants a defect for each law and expects a refusal |
| **Proposal** | The list of artifacts a proposer hands to construction |
| **Construction** | The process that evaluates a proposal under declared rules, records its decision and seals what it admits |
| **Admission** | A decision that a proposal satisfies its applicable rules. A run still requires authorization |
| **Closure** | The condition in which all required decisions have a declared basis, references resolve and all applicable specification checks pass |
| **Compiler** | A tool that translates declarations into a target representation under specified rules |
| **Snapshot** | A sealed, content-addressed state of a governed unit. Its digest identifies exactly what the seal covers |
| **Release** | The complete set of sealed parts for one approved change to a governed unit. A domain release identifies the snapshot under which its workflows execute |
| **Genesis** | A platform's first sealed snapshots |
| **Baseline** | The sealed snapshot a proposal builds on |
| **Manifest** | A federation's sealed list of member releases and permitted crossings (`FPMF`). "Manifest" alone always means this |
| **Binding** | A declaration that ties one name to one real thing, and says why anyone should believe it. RI-2 has four forms: identification, grant set, realization binding and evidence obligation. The platform's boundary stands beside them |
| **Realization binding** | Which component realizes a transform, a side effect or a door, what it costs, and the basis on which someone believes it fit: a check it passed, or a named person's decision to trust it (`DERB`, `PERB`) |
| **Evidence obligation** | A claim, and the observations that settle it (`DEEO`, `PEEO`) |
| **Placement** | Where work runs and where evidence lives (`PBPL`) |
| **Readiness** | The condition in which a deployment has verified its required record types, bindings, permissions and recovery facilities. It can be ready with zero business records |
| **Evidence** | What the machines write about each decision. Only machines write it, and no decision reads it |
| **Evidence content rule** | Which fields each kind of evidence record may hold, and the class of each (`PPEC`) |
| **Evidence store** | Where evidence lives, what protects it, and the envelope of every event (`PBED`) |
| **Disclosure view** | What a reader of the governance sees, what the view leaves out, and how it is worked out (`PPDV`) |
| **Determination record** | One piece of evidence: what was decided, under which rules, about which input |
| **Execution record** | The record of one run: what started it, who allowed it, what it did and how it ended |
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
| 1 The model | design 1a, model and foundation; design 1b, terms; design 1c, the model in five layers |
| 2 Composition | design 2a, systems, subsystems and federations; design 2b, domains and subdomains; design 2c, system actors framework |
| 3 Workflows | design 3a, atomic workflows; design 3b, state operations and records; design 3c, events; design 3d, transports; design 3e, evidence, privacy and trust |
| 4 Process and formats | design 4a, dossier process; design 4b, change requests; design 4c, condition language; design 4d, release package |

## 9. Retired names

| Retired name | Use instead |
|---|---|
| Domain Atom, DA, Functional Atom | Atomic workflow |
| State Atom, SA, in the sense of one record | Record |
| State Atom, SA, in the sense of a platform operation | State operation |
| State workflow | State operation |
| Platform Atom, PA | Placement |
| Atom, as a noun | Atomic workflow, state operation or record, as meant |
| `CREATE_SCHEMA`, `READ_SCHEMA`, `UPDATE_SCHEMA`, `DELETE_SCHEMA` | `CREATE_RECORD_TYPE`, `READ_RECORD_TYPE`, `UPDATE_RECORD_TYPE`, `DELETE_RECORD_TYPE` |
| `CREATE_INSTANCE`, `READ_INSTANCE`, `UPDATE_INSTANCE`, `DELETE_INSTANCE` | `CREATE_RECORD`, `READ_RECORD`, `UPDATE_RECORD`, `DELETE_RECORD` |
| Schema, in the sense of a record's declaration | Record type |
| Logical record, instance | Record |
| Capability contract | Component contract |
| Capability transform, component transform | Transform |
| Capability side effect, component side effect | Side effect |
| Platform capability transform, platform capability side effect | Door |
| Object type, `DPOT` | Record type, `DPRT` |
| Kind contract, `PPKC` | Kind definition, `PPKD` |
| Projection contract, `PPPJ` | Disclosure view, `PPDV` |
| Record field classification | Evidence content rule |
| Platform evidence, `PBEV` | Evidence store, `PBED` |
| `PBSC`, the old code of scheduling | `PBSH` |
| Listener as a kind, `PBLS` | Delivery, `PBDY` |
| `PBUP`, the old code of change and versioning | `PBCV` |
| Security binding, `DESB` | Grant set, `DEGS` |
| Runtime binding | Realization binding |
| Interaction binding | Boundary |
| Platform actor | Reader |
| Federation manifest | Manifest |
| Actor rule | Command grant |
| Standing policy | Grant for an event, a request, a reply or a deadline |
| Run record | Execution record |
| System, in the sense of a platform or a domain | Governed unit |
| Outside service | Outside system |
| Dossier manifest | Dossier index |
| Atomic commit | Commits together |
| Intents and receipts, the runtime's log of outside effects | Effect journal |
| Vocabulary, as the name of layer 1 | Language |
| Runs, as the name of layer 4 | Execution |
| R1a, R1b, R2a and the other R labels | design 1a, design 1b, design 2a and so on |

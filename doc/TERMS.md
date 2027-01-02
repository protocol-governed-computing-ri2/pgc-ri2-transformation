# Terms of RI-2

The standard defines the words both share, and `projections/` there lists them from A to Z. This glossary adds
the names of RI-2's own, and the code or form RI-2 gives a shared term. Every artifact, tool message and document uses only
these names, and a new thing gains its name here first.

**A bare label names the standard.** `6c` §7 is section 7 of the standard's document `6c`. A `D` with a number names a
decision in `DECISIONS.md`. That log and older records also cite designs 1a to 4d. RI-2 has retired those
documents. The tag `instance-9` keeps them, in `design/`, and the standard now states their general rules.

## The whole and its parts

| Term | Meaning |
|---|---|
| **System** | The whole that stakeholders care about, such as a national health care system or an online services system. It states the outcomes the whole must provide |
| **Federation** | A governed arrangement among domains that retain their own authority. Its manifest names each member's sealed release and every permitted crossing. Its constitution states the duties the members owe together. A domain may belong to several federations |
| **Governed unit** | A platform, a domain or a federation. Each has one dossier and one snapshot chain, and answers to one authority |
| **Lane** | One track of one road, such as the domain behavior lane. RI-2 has seven. Folders and tools carry the lane's name |
| **Level** | How far a thing stands from a running system. Level 3 is the language that defines kinds, level 2 the kinds, level 1 the declarations of one governed unit, and level 0 what runs produce |
| **Authority** | The party that decides changes to a governed unit's rules. A platform names its authorities (`PPAU`). A domain may be an authority of its own (`DPAU`) |
| **Concern** | A domain that answers to another authority instead of being one |
| **Platform concern** | One of the seven questions that organize a platform: trigger, execution, persistence, reach, evidence, audience and change. A frame of language, authority, promise and rules serves all seven. `catalogs/PLATFORM_CONCERNS.md` gives each platform kind one home. A platform concern grants nothing |
| **Canonical vocabulary** | The concepts, kinds and categories of the language. The kind vocabulary (`PPKV`), the kind definitions (`PPKD`) and this glossary hold it together |
| **Rules** | Layer 2, what must hold. The language can express a constraint, and a rule imposes it |

## Behavior

| Term | Meaning |
|---|---|
| **Specified behavior** | The capabilities a release undertakes to provide, with the conditions and outcomes of each action |
| **Allocation** | The assignment of each specified capability within a domain to exactly one atomic workflow |
| **Atomic workflow** | The one workflow that carries one business capability (`DBWF`). It decides whether the business allows an action and which record changes the action requires. Within a domain, construction refuses duplicate assignments of the same declared capability |
| **State operation** | One of the eight operations of the platform (`PBSW`) that alone read and change records and record types. Four manage record types during releases. Four access records within the calling run's transaction. A table under State lists both groups |
| **Operation** | A named action a caller may request. An atomic workflow carries it out. "State operation" always keeps its first word |
| **Intent** | The atomic workflow’s declaration of its business operation, inputs, reads and permitted changes. The declaration identifies any required record key |
| **Check** | The step that tests what the caller gives. It runs the workflow's own guards and the tests its domain shares, in the order the workflow's `GD` gives. The platform's condition evaluator realizes it |
| **Transform** | A pure computation that a workflow's step calls (`DBCT`). Its result depends on its inputs alone |
| **Side effect** | An action outside the run that a workflow's step calls, such as sending mail (`DBCS`). It says whether it observes or changes the outside system. Only state operations change stored records |
| **Component contract** | The interface of a transform or a side effect: its inputs, and each outcome with its outputs. The artifact holds it in `CC`, and what the component may do behind it in `BH`. A workflow's step rests on `CC` alone |
| **Door** | An operation the platform offers to components (`PBCS`). It is pure, or it observes or changes an outside system |
| **Outside system** | A system beyond the platform that holds state of its own, such as a mail server (`PPOS`). Its declaration says what its answers are trusted for |
| **Actor** | A person, a role or a member that may start a run when a grant admits it (`DBAC`) |
| **Reader** | A person who may read the governance through a platform's read operations (`PBAC`) |

## State

| Term | Meaning |
|---|---|
| **Record type** | The declaration of one kind of record: its fields, identity, uniqueness rules, lifecycle and owner (`DPRT`) |
| **Relation type** | The declaration of how records of two record types connect, and what happens to the link when one goes (`DPRL`). A subdomain owns each relation type and each record type |
| **Field** | One named value of a record |
| **Protected field** | A field that its record type marks with one or more classes, such as `contact_details`. Nobody learns it, or anything worked out from it, except through a disclosure |
| **Declared read** | A record type the atomic workflow declares it may read in its domain. `affects` covers types the workflow may change. `reads` lists additional types in the same or another subdomain |
| **Trail** | The ordered list of events a domain keeps |
| **Revision** | The identifier of a committed version of one record. A commit advances the revision of each record it changes |
| **Selection** | An authorized, bounded set of records that `READ_RECORD` returns. Its step names the fields it shows and the most records it returns |
| **View** | A file the platform writes beside a domain's store after each commit, for people to read, such as `contacts.json`. It keys each record by the field its record type names as `key`, or by the record's identifier when the type names none. A person reads a view only through an operation that lists its records and finds no caller's account. The store stays the truth |
| **Reservation** | A set of fields of one record type that share their values: a value held in any of them is unavailable to every other record, in any of them |
| **Public response** | The outputs a run returns to its caller: those its workflow's `returns` names, taken from the step that ended the run |
| **Migration** | The change a new revision of a record type makes to every existing record. The platform makes only safe changes: it adds a new type or an optional field with its empty value. Construction refuses any other change |
| **Store class** | How a subdomain's records are kept: `mutable_record` keeps the current revision, and `append_only_log` keeps every revision |
| **Effect journal** | The platform's log of what each side effect asked the outside world to do, and the receipt it got |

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

## Interaction

| Term | Meaning |
|---|---|
| **Command** | An actor's request to run an operation |
| **Event** | The one fact a committed run announces. The workflow's `EV` gives the name, the meaning and the carried values. Delivery follows the commit, and each receiver needs a grant of its own to act |
| **Start path** | One way an atomic workflow starts, listed in its `TI`: a name, one trigger and how it fills the inputs |
| **Grant** | Who or what may take a start path, and why: the actors or roles it admits, the facts it needs about them, and the owner's reason. The workflow's `GS` holds one for each start path, under the path's name |
| **Guard** | What a step tests before it acts on a record: the caller, a field of the record against the caller, or the record's state. The workflow's `GD` holds it under the step's name. A check step's entry in `GD` lists tests on what the caller gives |
| **Outcomes and returns** | What each outcome of an atomic workflow means, what the caller reads, and the outputs a run returns. The workflow's `TE` and `returns` hold them |
| **Fragment** | A part of one artifact that serves it alone, under a reserved code, such as `TI` or `EV`. An address names the artifact, the code and what stands in the fragment, such as `web_shop::DBWF_PAY_ORDER#EV/order_paid`. "The codes inside an artifact", below, lists the codes |
| **Identification** | How the platform establishes who an actor or a reader is: the method, the facts it proves, how long it lasts and what it takes on trust (`DEID`, `PEID`) |
| **Boundary** | The protocols that reach the platform, the methods by which it knows a caller, and who can reach it (`PEIB`) |
| **Listener** | The part of the runtime that carries out the `delivery` section of the operating model (`PBOM`): it takes each new event, request and reply to the workflows that wait for it |
| **Scheduler** | The part of the runtime that alone reads the clock and raises deadlines |
| **Subscription** | An admitted path for delivery of a declared event to a receiver. The domain admits a local path. Cross-domain delivery also requires a manifest entry |
| **Relay** | The part of the runtime that copies each permitted event, request and reply into the receiving member's trail |
| **Causation** | The link from a run to the trigger that started it |
| **Correlation** | The association of requests, runs and events belonging to one business process |
| **Service contract** | One request a domain serves for other members, and its replies (`DBSC`). Several members may serve the same contract |

## Governance and construction

| Term | Meaning |
|---|---|
| **Part** | A sealed group of one member's leaves in a snapshot, with its own digest: policy, behavior or binding, or a federation's manifest. Each lane's artifacts seal into the part its lane names, and a component's bytes seal into its member's binding part. Parts seal in order: policy, behavior, binding |
| **Kind** | A category of declaration, such as atomic workflow, record type or realization binding. Its kind definition states its fields, its relations and its rules (`PPKD`) |
| **Category** | What a kind may refer to, and what it may do. There are seven: definitional, normative, contractual, operational, participatory, binding and evidential. Each track admits only some of them |
| **Kind code** | A stable identifier for a kind. RI-2 uses four letters: two for the lane, then two for the kind. For example, `DBWF` identifies an atomic workflow. The kind vocabulary (`PPKV`) lists every code |
| **Dossier index** | The file that lists every file of a dossier the tools read (`MANIFEST_<UNIT>.yaml`) |
| **Ledger** | The questions a platform or a federation answers, with each answer the designer confirmed |
| **Decision log** | The record of each decision behind a ledger answer |
| **Change request** | One approved change to a governed unit, numbered `CR_<n>`. `CR_0` holds everything, and a later one holds only what changes. A domain's is a parent and one child for each workflow. A platform's or a federation's is its ledger, or a diff of it |
| **Rule** | The smallest decision about a domain that its owner can change by itself. It stands in a change request, in one of ten categories (`catalogs/RULE_CATEGORIES.md`) |
| **Bindings file** | What carries a domain's rules out on the platform, beside the change request (`CR_<n>_BINDINGS_<DOMAIN>.yaml`). It gives names and doors, and decides nothing that the owner decides |
| **Player** | The tool that works out each test case from the rules alone. The engine must reach the same result |
| **Profile** | The artifact that says what a governed unit is and what it claims: platform (`PPNP`), domain (`DPNP`) or federation (`FPNP`) |
| **Constitution** | A policy artifact whose rows state the rules a governed unit enforces (`PPCN`, `DPCN`, `FPCN`). A domain's constitution also lists its capabilities, separations and disclosures. A federation's lists its duties |
| **Separation** | A row of a constitution that keeps acts apart: two roles nobody holds together, or an operation a role's holder may not take on their own record |
| **Condition** | A rule written in the condition language. A row of a constitution names it, and it has one home |
| **Law** | A rule about how declarations fit together. The regression plants a defect for each law and expects a refusal |
| **Compiler** | A tool that translates declarations into a target representation under specified rules |
| **Release** | The complete set of sealed parts for one approved change to a governed unit. A domain release identifies the snapshot under which its workflows execute |
| **Manifest** | A federation's sealed list of member releases and permitted crossings (`FPMF`). "Manifest" alone always means this |
| **Realization binding** | Which component realizes a transform, a side effect or a door, what it costs, and the basis on which someone believes it fit: a check it passed, or a named person's decision to trust it (`DERB`, `PERB`) |
| **Evidence obligation** | A claim, and the observations that settle it (`DEEO`, `PEEO`) |
| **Operating model** | How one platform runs, in one artifact with a section for each subject: delivery, placement, scheduling, budget, external effects, evidence store and debug log (`PBOM`) |
| **Placement** | Which roles a platform runs, and what keeps executions apart. A section of the operating model |
| **Deployment file** | The operator's file, outside every snapshot, that names each node of a federation, its address, and the roles and members it runs (D202) |
| **Node** | One running copy of the server, with a data folder and an evidence folder of its own |
| **Member key** | The key pair with which a member proves itself over the link to another node |
| **Readiness** | The condition in which a deployment has verified its required record types, bindings, permissions and recovery facilities. It can be ready with zero business records |
| **Evidence content rule** | Which fields each kind of evidence record may hold, and the class of each (`PPEC`) |
| **Evidence store** | What protects evidence, and the envelope of every event. A section of the operating model |
| **Disclosure view** | What a reader of the governance sees, what the view leaves out, and how it is worked out (`PPDV`) |
| **Determination record** | One piece of evidence: what was decided, under which rules, about which input |
| **Execution record** | The record of one run: what started it, who allowed it, what it did and how it ended |
| **Delivery record** | The determination record of one delivery of an event |

## People

| Term | Meaning |
|---|---|
| **Designer** | The person who decides a ledger's answers |
| **Owner** | The root authority of a system. The owner constitutes every other authority, and accepts the profiles that judge the platform and each domain's own authority |
| **Stakeholder** | The role that accepts changes for one platform, one domain or one federation, and decides its rules. The standard calls a domain's stakeholder its owner (`2e` §3.7) |
| **System architect** | The role that answers for one federation, and proposes what its members compose. The standard calls this role the steward of a composition (`2g` §5) |
| **Appointment** | One person holds the role that accepts for one authority, from a recorded act until another ends it. The platform keeps it as state, outside every seal |
| **Approval key** | The public key whose holder approves a domain's rules. The owner signs which key it is, and the dossier's `MANIFEST_<DOMAIN>.yaml` names it. Nothing compares its holder with the person whom the platform appointed |
| **Platform architect** | The role that proposes the changes of one platform |
| **Business architect** | The role that proposes the rules of a domain |
| **Operator** | The person who holds a signed platform's key |

## The three sets

| Term | Meaning |
|---|---|
| **Authored set** | Declarations for which a person or authority supplies and approves the meaning, including a domain's rules, ledger decisions and policies |
| **Implementation** | The component source people write under the authored set's declarations |
| **Produced set** | Outputs derived from approved inputs under declared rules, including generated artifacts, snapshots and evidence. A derived output must remain traceable to its inputs |

## Kind codes

**A lane is one track of one road.** The road says who owns a declaration, and the track says what role it plays
(`2d` §3). RI-2 has seven lanes: policy, behavior and binding for the platform and for a domain, and policy
for a federation. The binding track has three facets: security, runtime and evidence.

### Concepts that several roads share

One concept has one definition, whatever road it appears on. Each road keeps a kind and a code of its
own, because each has its own owner.

| Concept | Platform | Domain | Federation |
|---|---|---|---|
| Profile | `PPNP` | `DPNP` | `FPNP` |
| Authority | `PPAU` | `DPAU` | |
| Constitution | `PPCN` | `DPCN` | `FPCN` |
| Identification | `PEID` | `DEID` | |
| Realization binding | `PERB` | `DERB` | |
| Evidence obligation | `PEEO` | `DEEO` | |

The three profiles, and a federation's constitution, keep definitions of their own, because they state
different things. The other concepts share one definition each.

### Every code

Every kind code has four letters: two for the lane, then two for the kind. The code starts the
artifact's name, as in `web_shop::DBWF_PLACE_ORDER`.

| Lane | Prefix | Codes |
|---|---|---|
| Platform policy | `PP` | `PPNP` platform profile · `PPEP` environment profile · `PPKV` kind vocabulary · `PPKD` kind definition · `PPEC` evidence content rule · `PPAD` admissibility table · `PPDV` disclosure view · `PPAU` authority · `PPCN` constitution · `PPOS` outside system |
| Platform behavior | `PB` | `PBOM` operating model · `PBSW` state operation · `PBST` storage · `PBCS` door · `PBRO` read operation · `PBAC` reader |
| Platform binding | `PE` | `PEIB` boundary · `PEID` identification · `PERB` realization binding · `PEEO` evidence obligation |
| Domain policy | `DP` | `DPNP` domain profile · `DPAU` authority · `DPCN` constitution · `DPSD` subdomain · `DPRT` record type · `DPRL` relation type |
| Domain behavior | `DB` | `DBAC` actor · `DBWF` atomic workflow · `DBCT` transform · `DBCS` side effect · `DBSC` service contract |
| Domain binding | `DE` | `DEID` identification · `DERB` realization binding · `DEEO` evidence obligation |
| Federation policy | `FP` | `FPNP` federation profile · `FPMF` manifest · `FPCN` constitution |

Runs produce seven more kinds, at level 0, with no code and no lane: records, event occurrences, and
execution, determination, read, role change and operator records.

### The codes inside an artifact

Three kinds lay their artifacts out in fragments, each under a reserved code of two capital letters. The code
heads the fragment in the file, and stands in the address of everything inside it. The kind definition lists
the codes, and construction refuses an artifact that breaks the list. An artifact holds each code at most once.

| Kind | Holds each of | May hold |
|---|---|---|
| Atomic workflow | `TI` start paths · `GS` grants · `ST` steps · `TE` outcomes · `EV` event | `GD` guards · `RQ` requests to other members |
| Transform, side effect | `CC` component contract · `BH` behavior | |

`TI`, `TE`, `EV`, `GS` and `CC` keep the last two letters of the kinds they were, as "Retired names" shows.

The platform codes are closed. **A concept earns its own kind only through a separate owner, a
separate rhythm of change, or reuse across artifacts.** The trust root and the read policy pass none
of the three: they share the profile's owner and gate, any change to either makes a new profile
anyway (`6a` §9), and each profile has its own. So they are sections of `PPNP`. The kind definition
passes on rhythm: each definition changes when its own kind changes. So `PPKD` is its own kind,
separate from the vocabulary (`2d` §3). The disclosure view passes on rhythm and reuse: it
changes when its projection's shape changes, and one contract serves every profile that selects
that projection. So `PPDV` is its own kind, and the profile only selects projections (`4b` §3.1). The authority
passes on owner: each authority is constituted by another authority's act, never by the platform
it governs (`2e` §3.1). So `PPAU` is its own kind. At genesis the owner is the one root authority.
It accepts the profiles and constitutes the platform authority, which governs everything else on
the platform side. That keeps the profile external to the platform that claims it. When a concept later gains its own rhythm, a governed
refactoring splits it out.

The product architect sees every lane, so a uniform code that names its lane serves the reader who
sees the most. A suffix that two lanes share, such as `DBCS` side effect and `PBCS` door, is a naming
habit. The concept in the vocabulary says whether two kinds mean the same.

**A machine block names its kind by its full name, never by its code** (KV-4). The kind vocabulary
pairs each full name, such as `atomic_workflow`, with its code, such as `DBWF`. The code is a naming
pattern that starts the identity. Construction may check that the two agree. It never reads a kind
from a code.

**The four letters name the kind, not its authority.** An identifier must not carry authority
alongside identity (ID-12, GO-11, MB-7). So `DBWF` names a kind. The kind vocabulary declares each
kind's level, road, track, facet, concept and category. Each artifact declares its authority in its own `authority` field. No
tool reads a lane or an authority from a code.

---

## Retired names

| Retired name | Use instead |
|---|---|
| Domain owner, as the role that accepts a domain's changes | Stakeholder |
| Federation steward | System architect |
| Domain-side party | Owner |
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
| Placement `PBPL`, scheduling `PBSH`, external effects `PBEF`, debug log `PBDL`, evidence store `PBED`, budget `PBBG` and delivery `PBDY`, as kinds | The section of the operating model, `PBOM`, with the same name |
| Platform evidence, `PBEV` | The `evidence_store` section of the operating model |
| `PBSC`, the old code of scheduling | The `scheduling` section of the operating model |
| Listener as a kind, `PBLS` | The `delivery` section of the operating model |
| Recovery `PBRC`, as a kind | The door `PBCS_RECORD_ATTEMPT`, which a platform holds when it records attempts |
| Change and versioning `PBCV`, and `PBUP`, its old code | `pgc-ri2-execution/ARCHITECTURE.md` §3 and §4, because every platform changes release the same way |
| Ingress, `DBTI` | Start paths, in `TI` of their `DBWF` |
| Egress, `DBTE` | Outcomes, in `TE` of their `DBWF`, and its `returns` |
| Event as a kind, `DBEV` | Event, in `EV` of its `DBWF` |
| Grant set, `DEGS`; security binding, `DESB` | Grants, in `GS` of their `DBWF` |
| Component contract as a kind, `DBCC` | Component contract, in `CC` of its `DBCT` or `DBCS` |
| Check contract, `DBCC_CHECK_<WORKFLOW>` | Check step |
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
| Link type, `DPLT` | Relation type, `DPRL` |
| Projection, as one member's copy of another's facts | Local copy |
| Closure, as every decision made | Complete. *Closure* keeps the standard's meaning |

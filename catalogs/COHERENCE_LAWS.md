# COHERENCE_LAWS

The coherence laws every design meets, as data. `../ARCHITECTURE.md` §5 groups them by subject. The regression measures the laws against this list (`tools/tests/measures.py`).

Each law names where it stops a defect: at the `generator`, at `construction` or at the `runtime`. A
law stops at the generator when no artifact can show the defect, so the generator refuses the rules that hold it.

Give a planted defect an explicit `law` field only when its expected refusal
demonstrates that catalog rule at the declared stage. A file of planted mistakes
starts the name of such a mistake with the law. The runner credits a law
only after observing that refusal. Controls, case titles and rule numbers from
individual kind definitions cannot establish coverage (D121).

## Machine block

```yaml
laws:
  - {law: S1, rule: "Each record type declares one identity, which no mutable field can alter", stops_at: construction}
  - {law: S2, rule: "Each field has a type from a closed list", stops_at: construction}
  - {law: S3, rule: "Each link joins two declared record types and states its cardinality", stops_at: construction}
  - {law: S4, rule: "Each state is reachable from an initial state, and each non-final state has a way out", stops_at: construction}
  - {law: S11, rule: "A record holds its unique value from its first state through every live state, and no transition takes a value back once a state frees it", stops_at: construction}
  - {law: S12, rule: "A step routes every outcome its operation gives, and no other", stops_at: construction}
  - {law: S13, rule: "A check that compares the caller with a field reads a field its record type says names a person. A guard may also read a name that awaits its proof, and that name decides nothing else", stops_at: construction}
  - {law: S10, rule: "A guard on a create tests only the caller, or a value the step stores, and it answers before the search for a value in use", stops_at: construction}
  - {law: P2, rule: "A field that names a person, that awaits their proof or that a workflow erases is protected by a class", stops_at: construction}
  - {law: P3, rule: "A workflow shows a protected field to an actor only when a disclosure lets that actor learn its classes, and moves its value only into a field those classes protect too", stops_at: construction}
  - {law: P4, rule: "A workflow tells an actor that a protected value is in use only when a disclosure names that outcome", stops_at: construction}
  - {law: P6, rule: "A change of a domain or a federation leaves every declaration of the platform as it was", stops_at: construction}
  - {law: S14, rule: "A release changes a record type only in ways that every record stored under the release before it already meets", stops_at: construction}
  - {law: P5, rule: "Each disclosure opens something a workflow shows to the actor it names", stops_at: construction}
  - {law: K1, rule: "An operation takes only fields of what it changes, or the records it names", stops_at: construction}
  - {law: K2, rule: "Each state change is a declared transition", stops_at: construction}
  - {law: K3, rule: "Every outcome has a result class", stops_at: construction}
  - {law: K4, rule: "An optional input states its value when empty", stops_at: construction}
  - {law: K5, rule: "Each transform and each side effect has a binding that carries it out", stops_at: construction}
  - {law: K6, rule: "An operation's changes commit as one whole", stops_at: runtime}
  - {law: K8, rule: "An operation never declares a refusal that another of its refusals always answers first", stops_at: generator}
  - {law: G1, rule: "Each operation names who may call it, and each record type names its owner field", stops_at: construction}
  - {law: G2, rule: "The role that accepts for a domain never proposes for the platform", stops_at: construction}
  - {law: G3, rule: "An operation on a record checks that the caller owns that record", stops_at: runtime}
  - {law: G4, rule: "An identification claims only the facts its method proves at the platform boundary", stops_at: construction}
  - {law: G5, rule: "A command grant needs the facts its constitution sets for the operation, and each actor it names has an identification that proves them", stops_at: construction}
  - {law: G6, rule: "A command starts a workflow only when the platform has proved every fact the grant needs about its caller", stops_at: runtime}
  - {law: G7, rule: "When a role may start a workflow that changes a record about a person, the constitution says whether its holder may act on their own record", stops_at: construction}
  - {law: G8, rule: "A role's holder never changes their own record through an operation the constitution keeps from it", stops_at: runtime}
  - {law: G9, rule: "No person holds two roles the constitution keeps apart", stops_at: runtime}
  - {law: G10, rule: "A workflow asks whether an existing record is the caller's before it checks their entries or calls anything else, so a stranger hears nothing about what they sent", stops_at: construction}
  - {law: S8, rule: "A reference field names the record type it refers to, and only a reference field names one", stops_at: construction}
  - {law: M1, rule: "Each record type, relation type and workflow names one subdomain of its own domain", stops_at: construction}
  - {law: M2, rule: "A workflow changes only its own subdomain's record types", stops_at: construction}
  - {law: M3, rule: "A link joins record types of its own subdomain", stops_at: construction}
  - {law: M5, rule: "A workflow declares every record type it reads, each of its own domain, and the runtime refuses any other read", stops_at: construction}
  - {law: M6, rule: "A term has one meaning in its subdomain", stops_at: construction}
  - {law: A1, rule: "Each transform and each side effect serves one workflow", stops_at: construction}
  - {law: N1, rule: "A name mirrors the reference it rests on: a realization binding carries the name of what it binds", stops_at: construction}
  - {law: E1, rule: "Each workflow announces exactly one event, and an event that carries nothing takes the name of one of its outcomes", stops_at: construction}
  - {law: K9, rule: "A check step runs at least one test, its own or one that its domain's constitution states", stops_at: construction}
  - {law: K10, rule: "A workflow that changes an existing record names it in key, through a reference input of that record's type. One that changes every record of one owner names the owner, and no event carries those records", stops_at: construction}
  - {law: K11, rule: "Each move a record type lists belongs to a workflow that claims it", stops_at: construction}
  - {law: K12, rule: "A domain specifies every capability its constitution requires, and no capability the constitution leaves out", stops_at: construction}
  - {law: K13, rule: "Each business capability belongs to one workflow", stops_at: construction}
  - {law: K14, rule: "The engine can evaluate each condition a domain states: it reads, and it names only the entries of its workflow, the value, or the event", stops_at: construction}
  - {law: K15, rule: "A workflow that takes an entry whose word its domain tests runs that test on it, and runs it on no other entry", stops_at: construction}
  - {law: I1, rule: "An input that holds a reference names the record type it refers to", stops_at: construction}
  - {law: V1, rule: "An event that carries a record names one of its carried records as its subject", stops_at: construction}
  - {law: V2, rule: "An event carries only references to record types its workflow changes", stops_at: construction}
  - {law: V3, rule: "A carried field belongs to its record type", stops_at: construction}
  - {law: V4, rule: "An event carries no field that an operation erases, so no trail and no other member holds an erasable value", stops_at: construction}
  - {law: T1, rule: "Each start path of a workflow has a name and one trigger, no two share either, at most one is a command, and each path fills its workflow's intent", stops_at: construction}
  - {law: T2, rule: "An event path takes only the records and fields its event carries", stops_at: construction}
  - {law: T3, rule: "A grant fits its start path: a command's names the people and roles it admits and the facts it needs about them, a service request's names the one member that may ask, and any other names nobody", stops_at: construction}
  - {law: T4, rule: "An operation a caller names leads to one workflow", stops_at: construction}
  - {law: U2, rule: "A command grant names only people and roles its domain declares, and a member starts a workflow by a service request, a reply or an event", stops_at: construction}
  - {law: U3, rule: "A grant's condition is one its own domain's constitution states over the event, for the workflow's operation", stops_at: construction}
  - {law: C1, rule: "An event path into a workflow with a key fills the key from a carried record of the key's type", stops_at: construction}
  - {law: W1, rule: "A join waits on a record its event carries, in states of that record's lifecycle, of a type the workflow reads or changes", stops_at: construction}
  - {law: W2, rule: "Each event or reply a path waits for has an answer in every state it can find its record in: a path takes it, a later path starts the workflow, or the domain says why it no longer matters", stops_at: construction}
  - {law: W3, rule: "No workflow starts itself again through events, requests and replies alone: every circle passes through a deadline or a person", stops_at: construction}
  - {law: X1, rule: "A change to an outside system that is unsafe to repeat names the outcome for the case that nobody can confirm it", stops_at: construction}
  - {law: X2, rule: "A workflow that changes an outside system rests on no record, so a second attempt never decides otherwise", stops_at: construction}
  - {law: D1, rule: "A deadline waits in a state its record can leave, for a positive time, and its key takes the record", stops_at: construction}
  - {law: B1, rule: "A binding gives its component the fuel a run earns: a positive base, and costs per record and per request byte of at least zero", stops_at: construction}
  - {law: F1, rule: "Each member of a manifest is a sealed domain release the store holds under its name, that passes acceptance, on the manifest's platform", stops_at: construction}
  - {law: F2, rule: "Each domain appears once in a manifest version", stops_at: construction}
  - {law: F3, rule: "Each subscription joins an event its publisher's sealed release publishes to an event path of its subscriber that takes it, and each field that path takes is one the event carries", stops_at: construction}
  - {law: F4, rule: "Each path of a member that takes another member's event is listed as a subscription in the manifest", stops_at: construction}
  - {law: F5, rule: "Each manifest version seals on the version before it, and version 0 on its platform's genesis", stops_at: construction}
  - {law: F6, rule: "Each member's sealed profile accepts the federation its manifest composes", stops_at: construction}
  - {law: F7, rule: "Each request a manifest permits joins a member that makes it to a member that serves it, and the caller routes every reply. The request gives each field its contract requires and no other, and the caller waits only for replies the contract gives. A sign-in through a member proves only what that member proves about its own people", stops_at: construction}
  - {law: F8, rule: "Each request a member makes of another is one the manifest permits", stops_at: construction}
  - {law: F9, rule: "Each member can do its part of each duty in the federation's constitution: the starting member announces the event, asks each bound member, takes the answer owed and sets a deadline within the duty's time, and each bound member's service gives that answer", stops_at: construction}
  - {law: F10, rule: "No two duties order one member to do opposite things to the same thing, unless one names the other as an exception", stops_at: construction}
  - {law: P1, rule: "A field an operation erases is an attribute that no record requires, of the record the operation changes", stops_at: construction}
  - {law: O1, rule: "Each field of a kind definition has a position, numbered 1 to n among its siblings", stops_at: construction}
  - {law: O2, rule: "What stands beside what in one artifact is counted, by name: a workflow holds one grant for each start path, and no guard without its step", stops_at: construction}
```

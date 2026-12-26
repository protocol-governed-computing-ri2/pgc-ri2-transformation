# Design 2a — Systems, Subsystems and Federations

This document describes how PGC composes many independently governed domains into one system. Its
test case is a national health care system (NHC-OS): care from before birth to after death,
delivered by competing providers that join and leave over the years.

## 1. Scope

NHC-OS stresses every part of the architecture:

- many domains, under many authorities;
- providers that join and leave;
- records that outlive every provider;
- consent on almost every action.

An architecture that holds for this case also holds for smaller systems, which use fewer of its
parts. This document covers composition, authority and communication. Brokers, databases, clouds,
consensus and partitioning belong to the platform's bindings, and other design documents treat them.

## 2. Two views, one set of domains

Stakeholders see a **system** made of **subsystems**, each grouping the domains that serve one
business purpose. Governance sees a flat set of **domains**, each under its own authority, which a
**federation** composes as peers. Both views describe the same domains.

| Level | View | Unit of | Owns | Sealed by |
|---|---|---|---|---|
| System | Stakeholder | Purpose | The outcomes stakeholders expect | Nothing: it is a description |
| Subsystem | Stakeholder | Grouping | The capabilities stakeholders expect of its domains | Nothing: it is a view |
| Federation | Governance | Composition | A manifest that references member domains | Its own manifest versions |
| Domain | Governance | Policy and release | Its subdomains, ledger and policy | Its own snapshots |
| Subdomain | Governance | State and consistency | Its record types | Its domain's snapshot |
| Atomic workflow | Governance | Behavior | One business capability | Its domain's snapshot |

The platform owns the eight state operations that alone read and change records. Every atomic
workflow calls them, and none owns them.

**Each part has one parent in its own view.** Each atomic workflow belongs to one subdomain, each
subdomain to one domain, and each domain to one subsystem. A domain may belong to many federations.
A federation references its members, and contains none of them.

### 2.1 Subsystem

A subsystem groups domains that serve one major business purpose, such as care delivery or
financing. Each domain belongs to exactly one subsystem. Several vendors may provide the domains of
one subsystem: the care delivery subsystem of NHC-OS holds a domain for each provider.

A subsystem carries no authority. It gives stakeholders a place to state the capabilities they
expect, and the checker confirms that the subsystem's domains together carry each of them.

### 2.2 Domain

A domain has one owner, one ledger, one policy and one snapshot chain. Construction admits a domain
whole, with every subdomain and atomic workflow in it.

A subdomain becomes a domain when it needs its own owner, release cycle, regulator or placement.
The state boundary already exists, so promotion takes little change: declared reads become
projections, and events between the subdomains become events between federation members.

### 2.3 Federation

A federation's manifest names each member's sealed release and every interaction the members may
have. Each member keeps its identity, authority, records, placement and release cycle. A federation
may itself be a member of a larger one.

The members' authorities decide what a federation is.

- Members that all answer to one authority make a **composition**.
- Members that answer to two or more authorities, each of which accepts the federation, make a
  **true federation**.

NHC-OS is a true federation: a national registry, a national insurer, a regulator and each
provider govern their own domains.

## 3. Boundaries

| Boundary | Set by | Question |
|---|---|---|
| Behavior | Atomic workflow | What does this capability do? |
| Interaction | Atomic workflow (its ingress, egress and event) | What may cross, in which shape, by which path? |
| State | Subdomain | Which atomic workflow requests each change? What commits together? |
| Storage | Platform (state operations) | Which workflow applies a change to a stored record? |
| Governance | Domain snapshot, manifest | What is admitted, under whose authority? |
| Transport and trust | Platform (boundary, envelope, delivery guarantees) | How do bytes travel, and who is authenticated? |
| Placement | Bindings | Which component realizes a step? Where does a run execute? |

**Each boundary answers one question.** A domain is a governance boundary. Each atomic workflow owns
its own interface, so it can be exposed, hidden, versioned or listened to on its own. A change of
protocol touches only the platform's boundary.

**A read across subdomains stays inside the domain.** The reader declares the dependency in
`reads`, and reads through `READ_RECORD`. Ingress, egress and events alone cross the interaction
boundary.

**Four rules keep many small interfaces readable:**

1. **Private by default.** The domain's ledger names which atomic workflows are public. The
   domain's surface is its public atomic workflows. Internal ones react to events inside the
   domain.
2. **Generated from the ledger.** The machine generates every ingress and egress from the ledger,
   in one shape the kind definition defines. Only the payload varies, so a new atomic workflow adds
   no interface design.
3. **Read by subdomain.** The machine generates one catalog per domain, grouped by subdomain, and
   the inspector shows it. A reader learns one subdomain's surface at a time.
4. **Shared by contract.** Another domain binds to a service contract (section 7.4). Coupling
   between domains counts contracts.

**Cross-cutting rules live once.** Authorization, rate limits and version policy sit in domain or
platform policy. The platform owns the envelope, so every
interface looks the same on the wire.

**Placement keeps every boundary where it is.** The runtime may serialize writes per record key to
scale. That choice is placement, and ownership stays with the subdomain.

## 4. Identity

- An artifact's identity is `<namespace>::<CODE>_<NAME>`.
- The namespace is `<owner>.<domain>`, such as `nhc.identity` or `riverside_clinic.primary_care`.
- An owner registry keeps owner names unique. Authority comes from elsewhere: the registry only
  names.
- A record's identity joins its record type's identity and its own identifying value:
  `nhc.identity::DPRT_PERSON/8f21c0…`. It stays the same wherever the record is stored, and across
  every revision.
- A subdomain is a field of an artifact, so moving an atomic workflow between subdomains keeps its
  identity.
- Promoting a subdomain to a domain changes identities. The new domain's genesis maps each old
  identity to its new one.

## 5. Communication

| Across | Reads | Changes | Consistency |
|---|---|---|---|
| Inside a subdomain | Declared reads | Within the run's transaction | Immediate |
| Between subdomains | Declared reads | Events | Eventual |
| Between domains | The reader's own projections | Published events and service requests the manifest lists | Eventual |

**Transports carry data, and state operations store it.** Ingress defines the data an atomic
workflow accepts. Egress defines the data it returns. An egress value may be transient, or may name
a record the run created, changed or read. A run stores data only through the state operations, on
its own subdomain's record types.

**A domain reads another domain's facts through its own projections.** A projection is a record
type in the reader's domain, built from the owner's published events. It names its source and its
freshness bound. The owning domain stays the authority for those facts.

**A service request asks and expects a reply.** It names a service contract, and reaches the
receiving domain's public atomic workflow through that contract. The receiving domain authorizes the
action itself, under its own policy.

### 5.1 Events, joins and time

The same machinery delivers events inside a domain and between members.

- **The listener.** Each domain's listener delivers each new event to the workflows that wait on
  it. Each delivery leaves an execution record or a delivery record. A delivery key drops a repeat. A
  delivery whose run stops parks, and the operator releases it.
- **The grant.** The receiving workflow's grant set holds one grant for each path, and a run starts only
  through it.
- **The join.** An event path may wait on a record the event carries. The listener reads the
  record's state at delivery, and starts the run only in a listed state. Any other state settles the
  delivery without a run, and the domain says why (design 3d §3.3).
- **The deadline.** A deadline path names a record type, a state and a number of seconds. The
  platform's scheduler alone reads the clock, and raises each deadline once, for the time the record
  entered the state.
- **The key.** An event that advances an existing record carries that record. The run's key comes
  from the carried record's identity.

Between members, the manifest adds one check: it lists the subscription. The receiving workflow's
grant still authorizes the run. A join reads only its own domain's records, so it waits
only on a record its own domain owns.

## 6. Authority

Four questions decide whether an action may happen. Each has one place that answers it.

| Authorization | Question | Decided by |
|---|---|---|
| Actor | May this actor ask, and has the platform proved enough about them? | The workflow's command grant, within its constitution |
| Interaction | May this domain receive this event or this request? | The manifest |
| Action | May this workflow act now? | The receiving workflow's grant |
| Consent | Did the subject allow this use? | The subject's consent record |

**Authority comes only from these four places.** An event reports a fact. A subscription allows a
delivery. A record's address locates it. A projection copies facts. The receiver's own policy
decides what each of them allows.

- **A consent domain owns all consents.** Other domains keep consent projections. Each
  consent-dependent action declares its freshness bound and what it does with a stale projection.
  Within the bound, it acts on the projection. Past the bound, it refuses or waits until consent is
  known.
- **An emergency or statutory exception** carries its own authorization basis and evidence.
- **Each consequential action records its authorization basis and decision.** The evidence names
  the initiating actor when one exists, the grant, and the consent decision when consent applies.
- **Each run records what started it.** A run an event started names that event as its cause.

## 7. Federation mechanics

### 7.1 The manifest

Each manifest version lists:

- each member domain and the `seal` of its release: the identity of its binding, or of its behavior when the release binds no component;
- each published event and each service contract, by the snapshot that seals it;
- each subscription and each permitted service request;
- each service contract's implementers;
- the compatibility rules between members' releases.

The manifest references snapshots by identity, and copies none of them. Construction admits each
manifest version on its own, and seals it outside every platform, because members may run on
different platforms.

**Each manifest version seals on the version before it.** The federation's change `n` seals manifest
version `n` on version `n-1`, so each version names the one it replaces. Version 0 seals on the
genesis of the federation's platform. Construction refuses any other baseline.

### 7.2 Member acceptance

**Each member's authority accepts the federation.** A domain names, in its own sealed profile, each
federation that may compose it. Construction admits a manifest only when every member it lists names
that federation. A domain therefore seals its acceptance before any manifest lists it.

Construction counts the distinct authorities the members answer to, and reports the result: one
authority makes a composition, and two or more make a true federation.

### 7.3 Events across members

**An event crosses only along a subscription the manifest lists.** The publishing domain marks the
event published. The subscribing domain declares an event path that names the publisher, and its
own grant authorizes the run. Construction checks both sides in the members' sealed
releases: the publisher publishes the event, the subscriber's path takes it, and every field the
path takes is one the event carries. Construction admits an event path from another member only
when the manifest lists its subscription.

The platform's relay copies each subscribed event into the subscriber's trail. The subscriber's
listener then delivers it like one of its own events, under its own grant.

### 7.4 Service contracts and service requests

- A **service contract** is an interface many domains may implement, such as pediatric primary
  care. It names the requests a provider accepts, the replies it gives and the events it announces.
- Each competing provider is a domain that implements the contract. The manifest lists the
  implementers.
- Choosing a provider is a business record, such as an assignment in the coverage domain. Routing
  follows that record.
- A **service request** carries a request identity. A retry with the same identity returns the
  original reply, so the receiver acts once.
- **Each contract declares its delivery class.** A queued request commits with the caller's run.
  The relay carries it to the provider, and carries the reply back to the caller's reply path, which
  starts a run of its own.
- **An interactive request is a step of the caller's run.** The step names the contract in `ask`.
  The platform runs the provider's service path at once, under the manifest's permit and the
  provider's own grant, and hands the reply's fields to the steps after the ask. When no
  reply arrives within the contract's `reply_within`, the step ends in `no_reply`, which the
  workflow routes like any outcome. A member that no grant of the provider names gets no reply.
- **The provider's grant names the service contract, and the member that may ask,** in `from`.
- **An interactive reply stays in the run that asked.** No trail, relay envelope, request binding,
  public response, event, log or evidence record keeps its fields. The provider's run keeps only
  its outcome and decisions. A member therefore reads another member's personal field, such as an
  address, at the moment it acts on it, and keeps nothing.
- **The manifest's `requests` list each permitted request** as a `caller` and a service `contract`.
  Construction checks both ends. The request gives exactly
  the fields the contract requires, and the caller waits only for replies the contract gives. F7 joins each permitted request to a caller whose workflow
  requests or asks the contract, and to a provider that holds the contract and an ingress service
  path for it. F8 refuses a member whose workflow requests or asks a contract the manifest does not
  permit it. The runtime builds its asker from the sealed manifest: `run`, `deliver` and `serve`
  take it as `--federation`, refuse a caller release the manifest does not pin, and open each
  provider by its seal.

### 7.5 Erasure across members

**Events carry only fields that stay for the record's whole life.** Each change declares the fields
it erases, and the record type protects each one. The trail keeps every event, and the relay copies
events into other members' trails. So every erasable value stays in its own record, under its own
domain's retention rules. Forgetting crosses between members as an event that carries the record's
identifier, and each receiver applies its own rules.

**A federation states its duties in a constitution of its own** (`FPCN`). Each duty names what it
concerns, the action, the event that starts it, the members it binds, the reply each one owes, the time
allowed and who answers for a missing reply. The starting member's own workflows carry it out: they ask
each bound member, join the answers and watch the time. Construction refuses a duty that the members'
seals cannot do, and two duties that order one member to do opposite things. The `web` federation has
one duty: forgetting a person reaches every member that keeps a record about them. Each member answers
"settled", whether or not it knew the person.

### 7.6 Can the duties all hold?

A machine compares duties only when people write them in a form it can compare. Each duty states
seven things.

| Part | Example |
|---|---|
| **Subject** | A class of data, a kind of record or an operation: a patient's contact details |
| **Action** | One from the closed list below |
| **Recipient** | Who learns something, when the action tells anyone anything: the patient's new provider |
| **Bound members** | The members that owe it |
| **Start** | The condition that begins it: the patient asks to be forgotten |
| **Time** | From when, and until when or by when |
| **Exceptions** | The other duties that come before this one |

**Each action has an opposite.**

| Action | Opposite | The two concern |
|---|---|---|
| Keep | Erase | The same data |
| Disclose, or notify | Withhold | The same data and the same recipient |
| Perform | Refrain | The same operation |

**Members agree on the classes of data.** The federation's constitution names each class its duties use.
Each member's constitution says which of its own fields fall under it. A field may fall under several
classes: a visit's notes can hold a phone number beside a health fact. A duty on any of them covers the
field.

**Two duties conflict when four things are true:** they cover a common subject, they bind a common
member, their times overlap, and their actions are opposites. A conflict stands unless one duty names
the other as an exception.

**A member of two federations owes the duties of both.** Neither federation sees the other. The member's
own construction sees both, because its profile accepts each one at a pinned version. It compares their
duties over the member's own fields, and it refuses the release while two conflict. A federation's new
duty binds a member only after the member accepts it in a release of its own, so this comparison
always runs first.

**The machine answers in three ways.** It reports no conflict, a conflict, or that it cannot tell. It
cannot tell when a subject or a time has no comparable form. A person then decides, and the
manifest records the decision and its reason. Unknown never passes by itself.

RI-2's `web` federation has one duty. Construction checks the actions, the members and the exceptions
(F10), and it leaves the times to a person.

### 7.7 Join, leave and replace

**Join.** The domain accepts the federation in its own policy and seals. A new manifest version then
pins it. Construction judges the whole composition again.

**Leave.** A member leaves in three stages, so no duty is dropped.

| Stage | Manifest | What happens |
|---|---|---|
| **Announce** | Marks the member as leaving, with a date | The member starts no new work. The manifest names a successor or an end for each duty it holds |
| **Hand over** | Still pins the member | Open requests finish or move. Each successor accepts what it takes over |
| **Close** | Drops the member | Every later crossing to it is refused |

**The closing manifest version records five answers.**

| What the member held | What the manifest answers |
|---|---|
| **Authority** over decisions others rely on | Who decides now, by a declared act |
| **Records** others need | Who keeps them, and who may read them |
| **Duties** still open | Who completes each one, or why it ends |
| **Proof** of past runs | Where it stays readable, for how long and for whom |
| **Identifiers** others stored | Who answers for them, or that nobody does |

Construction refuses the closing version while any of the five has no answer.

**Leaving one federation ends only the duties owed there.** A member of two federations keeps every duty
it owes the other.

**Replace.** One manifest version records one member's close and another's join.

**A member that disappears leaves the same five questions open.** The federation's steward answers them
in a new manifest version. The record says that the member itself accepted nothing.

**The owner of a domain can change without a new release.** The domain's authority names the owner's
office. Which person holds the office is state, like any role. Two parties sign that change: the new
owner, and the steward of a federation the domain belongs to. For a domain in no federation, the
authority that constituted the domain signs instead of a steward.

RI-2 has let no member leave yet, so the three stages wait for the first one.

### 7.8 Versions

- A contract changes in a new snapshot and keeps its identity. The snapshot says which definition
  applies.
- The manifest names which members' snapshots work together.
- Construction judges each listener against the contract in the snapshot it composes with. It
  admits an added optional carried value, and refuses every other change a listener depends on.
- Old and new releases coexist during a migration.
- A domain's new release enters the federation only through a new manifest version.

## 8. The longitudinal record

This section is a decision for NHC-OS. Other systems may choose differently. One logical authority
may still use regional partitions and replicas.

- One record domain owns each person's health record, from before birth to after death.
- Providers own only operational records: encounters, schedules and claims.
- Providers publish clinical facts as events, and the record domain files them.
- A provider's departure keeps every fact. A new provider reads what consent allows.
- Each fact keeps the snapshot it arrived under, in its envelope. Readers translate on read, and
  every old fact stays as it was filed.

## 9. NHC-OS domains

| Subsystem | Domain | Owner | Subdomains |
|---|---|---|---|
| Civil registration | Person and identity | National registry | vital events, identity, relationships |
| Civil registration | Consent | National registry | consents, delegations |
| Financing | Coverage | National insurer | plans, eligibility, enrollment, provider assignment |
| Financing | Claims and payment | National insurer | claims, adjudication, payment |
| Regulation | Provider registry | Regulator | providers, credentials, offerings |
| Clinical record | Longitudinal record | National record service | clinical facts, documents, access log |
| Public health | Public health | Health authority | immunizations, surveillance, screening |
| Care delivery | Preventive care | Each provider | visits, schedules, programs |
| Care delivery | Therapeutic care | Each provider | admissions, treatments, orders |
| Care delivery | Geriatric care | Each provider | care plans, residential care, visits |
| Care delivery | Pharmacy | Each pharmacy | prescriptions, dispensing |

The first seven domains are core and stable. The last four come and go: each row stands for many
domains, one per provider, all implementing one service contract. The care delivery subsystem
groups every one of them. Governance treats each as a peer of the core domains, under its own
provider's authority.

## 10. Trace: newborn enrollment

| # | Trigger | Domain · subdomain | Atomic workflow | Authority | Announces |
|---|---|---|---|---|---|
| 1 | Midwife's command | `riverside_clinic.therapeutic_care` · admissions | `RECORD_BIRTH` | Command grant | `BIRTH_RECORDED` |
| 2 | `BIRTH_RECORDED` | `nhc.identity` · vital events | `REGISTER_BIRTH` | Statutory duty | `BIRTH_REGISTERED` |
| 3 | `BIRTH_REGISTERED` | `nhc.identity` · identity | `ISSUE_PERSON_ID` | Event grant | `PERSON_IDENTIFIED` |
| 4 | `PERSON_IDENTIFIED` | `nhc.identity` · relationships | `ESTABLISH_GUARDIANSHIP` | The mother is guardian at birth | `GUARDIANSHIP_ESTABLISHED` |
| 5 | `PERSON_IDENTIFIED` | `nhc.record` · clinical facts | `OPEN_RECORD` | Event grant | `RECORD_OPENED` |
| 6 | `GUARDIANSHIP_ESTABLISHED` | `nhc.coverage` · enrollment | `ENROLL_DEPENDENT` | The guardian's plan covers dependents | `DEPENDENT_ENROLLED` |
| 7 | `DEPENDENT_ENROLLED` | `nhc.coverage` · provider assignment | `ASSIGN_PRIMARY_CARE` | Policy and the guardian's consent | `PRIMARY_CARE_ASSIGNED` |
| 8 | `PRIMARY_CARE_ASSIGNED` | `oak_pediatrics.preventive_care` · visits | `ACCEPT_PATIENT` | Service contract and manifest | `PATIENT_ACCEPTED` |
| 9 | `PATIENT_ACCEPTED` | `nhc.public_health` · immunizations | `SCHEDULE_IMMUNIZATIONS` | Event grant | `IMMUNIZATIONS_SCHEDULED` |

What the trace shows:

- Steps 3 to 5 commit separately, in separate subdomains. Events join them.
- Step 6 uses only data the coverage domain owns.
- Step 7 picks among competing providers, and the pick is a coverage record.
- Step 8 is a service request across domains, which the manifest permits.
- When Oak Pediatrics leaves, step 7 runs again, and the record domain keeps every fact.

## 11. The store

The produced set keeps one folder per governed unit. Subdomains are fields, and add no folders.

```
<store>/
  <platform>.<n>/genesis/                the platform's sealed snapshots
  <platform>.<n>/<owner>.<domain>/       one folder per domain
    artifacts/<namespace>/<KIND>/<NAME>/<m>.json   each version, by the release that first sealed it
    components/…
    releases/<m>/<part>/                 root.json and projections
  federations/<federation>/              one folder per federation
    releases/<m>/manifest/               each manifest version: root.json and projections
  names.json
```

Federations sit outside every platform, because their members may run on different platforms.

## 12. Decisions

| Question | Decision |
|---|---|
| Who owns state? | The subdomain owns its record types. One atomic workflow owns each transition. Only state operations apply changes |
| What is admitted together? | A domain as one snapshot. A federation as one manifest version, sealed on the version before it |
| What is a subsystem? | A stakeholder's grouping of domains, one per domain, outside governance |
| When is a federation true? | When its members answer to two or more authorities, and each accepts it |
| How are domains named? | `<owner>.<domain>`, unique through an owner registry |
| How do competing providers fit? | As domains implementing a shared service contract |
| How does a domain join or leave? | Through manifest versions and a governed exit |
| Who owns the health record? | One record domain, for NHC-OS. Its physical distribution stays open |
| How does consent cross domains? | Through one consent domain, and projections with a freshness bound |
| How does one subdomain change another? | Through an event its domain's listener delivers, under a grant |
| How does time start work? | Through a deadline path. The platform's scheduler alone reads the clock |
| How does an event cross domains? | Along a subscription the manifest lists. The relay copies it into the subscriber's trail |
| How does an erasable value cross domains? | It stays in its record. Forgetting crosses as an event that carries the identifier |
| How is the store laid out? | One folder per domain. Federations outside platforms |

## 13. Open questions

1. Does any case need a synchronous query across domains, such as an emergency allergy lookup?
2. Is one consent freshness bound enough, or does each data class need its own?
3. Does the owner registry belong to one federation, or stand above all federations?
4. Does a regional provider federation nest inside the national one, and who admits it?
5. Who writes and admits the mappings between a contract in an old snapshot and in a new one?
6. When members run on different platforms, which platform carries an event between them, and
   whose operator releases a delivery that parks?

## 14. Invariants

1. Each atomic workflow has one parent subdomain, each subdomain one parent domain, and each domain
   one subsystem.
2. A subdomain's atomic workflows alone request changes to its record types, and state operations
   alone apply them. Each transition has one owning atomic workflow.
3. Each set of changes that commits together stays inside one subdomain.
4. Construction admits a domain as one snapshot, and a federation as one manifest version sealed on
   the version before it.
5. A domain reads another domain's facts only through its own projections.
6. Commands cross domains only as service requests the manifest permits.
7. Authority comes only from grants within policy, the manifest and consent.
8. Each consequential action records its authorization basis and decision.
9. A domain leaves only through a governed exit, and each person's history stays in the record
   domain.
10. Placement keeps every boundary where it is.
11. A consent-dependent action acts on a consent projection only within its freshness bound.
12. Transports carry data, and only state operations store it.
13. Every run starts through a grant.
14. A join waits only on a record its own domain owns.
15. Construction admits a manifest only when every member it lists accepts the federation.
16. Events carry only fields that stay for the record's whole life.

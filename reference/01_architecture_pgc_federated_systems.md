# PGC Federated Systems Architecture

This paper describes the architecture from the top down in four levels. NHC-OS is the test case:
national health care from birth to death, provided by competing providers that join and leave.

## Contents

1. Scope
2. The four levels
3. Boundaries
4. Identity
5. Communication
6. Authority
7. Federation mechanics
8. The longitudinal record
9. NHC-OS domains
10. Trace: newborn enrollment
11. The store
12. RI-2 gaps
13. Decisions
14. Open questions
15. Invariants

---

## 1. Scope

NHC-OS stresses every level:

- many domains;
- providers that join and leave;
- records that outlive every provider;
- consent on almost every action.

If the architecture holds in this case, it also holds for smaller systems, which use fewer levels.

Out of scope: brokers, databases, clouds, consensus and partitioning.

## 2. The four levels

| Level | Unit of | Owns | Sealed by |
|---|---|---|---|
| Atom | Behavior | One workflow and its members | Its domain's snapshot |
| Subdomain | State and consistency | Its record types | Its domain's snapshot |
| Domain | Governance | Its subdomains, ledger and policy | Its own snapshot |
| Federation | Composition | A manifest that references domains | Its own manifest |

Composition runs from the bottom up. Atoms compose a subdomain's behavior. Subdomains compose a
domain. Domains compose a federation. Reuse means copying an atom into another subdomain.

Each atom has one parent subdomain and each subdomain has one parent domain. A domain may join many federations. A federation references a domain.
It never contains one.

### 2.1 Atom

- One workflow defines one atom. Its identity is the atom's identity.
- The workflow names its ingress, egress, contracts and event.
- The ingress holds the paths that start the atom: a command, an event, or a deadline.
- An atom's contracts serve that atom alone.
- An atom defines one EV_ contract. Each successful run emits exactly one instance of it (D-77).
  The event reports a fact. It grants no authority.
- An atom owns the capability chain its workflow steps through: its checks, transforms and side
  effects. It owns no persistent state.
- An atom changes only record types in its subdomain, under the subdomain's rules.
- One subdomain owns each record type. One atom owns each lifecycle transition.

### 2.2 Subdomain

A subdomain owns record types. No other subdomain writes them.

Rules:

1. Each atom belongs to one subdomain.
2. Each record type belongs to one subdomain.
3. Each change that needs an atomic commit stays inside one subdomain. The subdomain is the boundary of
   ownership and atomic consistency. A process that changes several subdomains coordinates them
   through events. It never assumes a distributed transaction. This criterion places the boundaries.
4. Atoms read across subdomains only through declared reads. They affect other subdomains only
   through events.
5. A subdomain has one vocabulary.

A small domain has one subdomain. In RI-2, `web_wallet` has two: identity and wallet. Its
`create_wallet` atom reads a user across the subdomain boundary through a declared read and changes
only wallet records. An acceptance event from the identity subdomain starts the atom.

### 2.2.1 State Atoms

- A subdomain owns logical record types, not storage. It may use many databases, stores and replicas.
- Each persistent record is a State Atom. Its identity is independent of where it is stored.
- Each State Atom carries an envelope and a trail. The trail keeps each authorized transition that
  changed it.
- A State Atom may be a row, a document, an object, an event record, or several of these.
- The subdomain sets ownership, consistency and lifecycle rules. Its atoms make authorized transitions.
- Streams, replicas, indexes and projections never transfer ownership.
- Because ownership is logical, promoting a subdomain to a domain keeps its state model.

### 2.3 Domain

A domain has one ledger, one policy, one snapshot chain and one owner. Construction admits a domain
whole. It never admits an atom or a subdomain alone.

A subdomain becomes a domain when it needs its own owner, release cycle, regulator, or placement.
The state boundary already exists, so promotion requires little change. In-domain changes then
become events across the federation.

### 2.4 Federation

A manifest lists the member domains, their contracts, the allowed subscriptions and the
implementers of each service contract. Each domain keeps its identity, authority, state, placement
and release cycle. A federation may be a member of a larger one.

## 3. Boundaries

| Boundary | Set by | Question |
|---|---|---|
| Behavior | Atom | What does this capability do? |
| Interaction | Atom (`TI_`, `TE_`) | What may cross, in which shape, by which path: a command, an event or a deadline? |
| State | Subdomain | Who writes this record? What commits together? |
| Governance | Domain snapshot, federation manifest | What is admitted, under whose authority? |
| Transport and trust | Platform (interaction binding, envelope, delivery guarantees) | How do bytes travel, and who is authenticated? |
| Placement | Bindings | Which component code runs a capability? Where does a run execute? |

**Each boundary answers one question.** A domain is a governance boundary, not an interface. Each
atom owns its own interface, so it can be exposed, hidden, versioned or listened to on its own. A
change of protocol touches only the platform's binding.

**A read across subdomains stays inside the domain.** The reader declares the dependency in `reads`. Only `TI_`, `TE_`, and events cross the interaction boundary.

**Four rules keep many small interfaces readable:**

1. **Private by default.** An atom's interface is internal unless B-6 makes it public. The domain's
   surface is its public atoms only. Internal atoms react to events inside the domain.
2. **Generated, never written.** The machine generates every `TI_` and `TE_` from the ledger in
   one kind-contract-defined shape. Only the payload varies. A new atom adds no design work.
3. **Read by subdomain.** The machine generates one catalog per domain, grouped by subdomain, and
   the inspector shows it. A reader learns one subdomain's surface at a time.
4. **Shared by contract.** Another domain binds to a service contract (section 7.2), not to an
   atom. Cross-domain coupling counts contracts, not atoms.

**Cross-cutting rules live once.** Authorization, rate limits and version policy sit in domain or
platform policy. A `TI_` names the rule it uses and never restates it. The platform owns the
envelope, so every interface looks the same on the wire.

Placement never moves another boundary. The runtime may serialize writes per record key to scale.
That is placement, not ownership.

## 4. Identity

- An identity is `<namespace>::<CODE>_<NAME>`, as in RI-2.
- The namespace is `<owner>.<domain>`, such as `nhc.identity` or `riverside_clinic.primary_care`.
- An owner registry keeps owner names unique. It grants no authority.
- A subdomain is a field, not part of the identity. Moving an atom between subdomains changes no identity.
- Promoting a subdomain to a domain changes identities. The new domain's genesis maps old to new.

## 5. Communication

| Across | Reads | Changes | Consistency |
|---|---|---|---|
| Inside a subdomain | Declared reads | Within the run | Immediate |
| Between subdomains | Declared reads | Events only | Eventual |
| Between domains | Never into another store | Published events and admitted service-contract calls | Eventual |

**Transports carry data. They never persist it.**

- TI_ defines the data that an atom accepts. TE_ defines the data that it emits.
- A TE_ output may be transient, may name a State Atom that the run created or changed, or may reference
  an existing one.
- Egress implies no persistence. An atom persists only through an authorized transition on its
  subdomain's record types.

A domain keeps projections of other domains' data, built from their events. A projection names its
source and freshness. It never owns the source.

A service-contract call is an explicit interaction. It never reaches another domain's internal
workflow or store. The receiving domain authorizes the action itself.

### 5.1 Inside a domain: events, joins and time

RI-2 runs event activation inside one domain. Federation extends the same machinery across domains.

- **The listener.** Each domain's listener delivers each new event to the workflows that wait on it.
  Each delivery leaves a run record or a delivery record. A delivery key drops a repeat. A delivery
  whose run stops parks, and the operator releases it.
- **The standing policy.** A row of the domain's constitution authorizes each run an event or a
  deadline starts. The event itself grants nothing.
- **The join.** An event path may wait on a record the event carries. The listener reads the
  record's state at delivery, and starts the run only in a listed state. Any other state settles the
  delivery as not taken.
- **The deadline.** A deadline path names a record type, a state and a number of seconds. The
  platform's scheduler alone reads the clock. It raises each time event once, for the time the
  record entered the state.
- **The key.** An event that advances an existing record names it among the records it carries. The
  run's key comes from that record, never from a field.

Across domains, the manifest adds one check: it must list the subscription. The receiving domain's
standing policy still authorizes the run. A join reads only its own store, so it waits only on a
record its own domain owns.

## 6. Authority

| Authorization | Question | Decided by |
|---|---|---|
| Actor | May this actor ask? | The ingress's actor rule |
| Interaction | May this domain receive or call this? | The federation manifest |
| Action | May this atom act now? | The domain's standing policy |
| Consent | Did the subject allow this use? | The subject's consent record |

- A consent domain owns all consents.
- Other domains keep consent projections. The policy sets a freshness bound, so a withdrawal applies
  everywhere within that bound.
- Each consent-dependent action declares its freshness bound and its stale-consent policy.
- A projection older than the bound is never treated as current. The default is to refuse or defer
  until consent is known.
- An emergency or statutory exception needs its own authorization basis and evidence.
- Events, subscriptions, State Atom addresses and projections never grant authority.
- Each consequential action records its authorization basis and decision. The evidence names the
  initiating actor when one exists, the standing policy or delegation, and the consent decision
  when consent is required.
- Each run records what started it: a command, an event or a deadline. A run an event started names
  that event as its cause.

## 7. Federation mechanics

### 7.1 Manifest

Each manifest version lists:

- each member domain and its snapshot identity;
- each published event and service contract, by the snapshot that seals it;
- each allowed subscription and contract call;
- each service contract's implementers;
- compatibility rules.

The manifest references snapshots. It never copies them. Each version passes admission.

**An event crosses only along a subscription the manifest lists.** The publisher marks the event
published. The subscriber declares a member event path from the publisher, and its own constitution
authorizes the run. Construction checks the pair in both sealed bindings (F3). It refuses a member
event path the manifest does not list (F4). The platform's relay copies each subscribed event into
the subscriber's trail. The subscriber's listener then delivers it like one of its own events.

**Each member's authority accepts the federation.** A domain's profile names each federation that
may compose it (B-8). Construction refuses a manifest that lists a member whose sealed profile does
not name the federation (F6). Members under one authority make a composition. Members under two or
more, each of which accepts, make a federation.

**An erasable value never crosses.** A change names the fields it erases, and no event may carry
one (V4). The trail keeps every event, and the relay copies events between members. So a value that
can be erased stays in its record, and forgetting crosses only as an event that carries an
identifier.

### 7.2 Service contracts

- A service contract is an interface many domains implement. Example: pediatric primary care.
- It names the commands a provider accepts and the events it announces.
- Each competing provider is a domain that implements it.
- Choosing a provider is a business record, such as an assignment in the coverage domain. Routing
  follows that record.

### 7.3 Join and leave

**Join:** a new manifest version admits the domain. Admission checks the contracts it claims.

**Leave:**

1. The manifest marks the domain leaving, with a date.
2. Each assignment moves to another implementer, as a recorded decision.
3. Open processes finish or hand over, under the contract's exit rules.
4. The person loses nothing. Clinical facts already sit in the record domain.
5. A later manifest version drops the domain. Its evidence stays for the retention period.

**Replace:** one leave plus one join, in one manifest version.

### 7.4 Versions

- No contract carries a version. A contract changes in a new snapshot, and keeps its identity (D36).
- The manifest names which members' snapshots meet.
- Construction judges each listener against the contract in the snapshot it composes with. It
  admits an added optional carried value, and refuses any other change a listener depends on.
- Old and new releases coexist during a migration.
- A domain release never updates the manifest silently.
- The federation's change `n` seals manifest version `n`. Version `n` seals on version `n-1`, so
  each version names the one it replaces (F5). Version 0 seals on the platform's genesis.

## 8. The longitudinal record

This is an NHC-OS decision, not a universal PGC rule. Its physical distribution stays open: one
logical authority may use regional partitions and replicas.

- One record domain owns each person's health record, from before birth to after death.
- Providers own only operational records: encounters, schedules, claims.
- Providers publish clinical facts as events. The record domain files them.
- Provider churn loses nothing. A new provider reads what consent allows.
- Each fact keeps the snapshot it arrived under, in its envelope. Readers translate on read. Old facts are never rewritten.

## 9. NHC-OS domains

| Domain | Owner | Subdomains |
|---|---|---|
| Person and identity | National registry | vital events, identity, relationships |
| Consent | National registry | consents, delegations |
| Coverage | National insurer | plans, eligibility, enrollment, provider assignment |
| Provider registry | Regulator | providers, credentials, offerings |
| Longitudinal record | National record service | clinical facts, documents, access log |
| Claims and payment | National insurer | claims, adjudication, payment |
| Public health | Health authority | immunizations, surveillance, screening |
| Preventive care | Each provider | visits, schedules, programs |
| Therapeutic care | Each provider | admissions, treatments, orders |
| Geriatric care | Each provider | care plans, residential care, visits |
| Pharmacy | Each pharmacy | prescriptions, dispensing |

The first seven domains are core and stable. The last four come and go. Each stands for many
domains, one per provider, all implementing one service contract.

## 10. Trace: newborn enrollment

| # | Trigger | Domain · subdomain | Atom | Authority | Announces |
|---|---|---|---|---|---|
| 1 | Midwife's command | `riverside_clinic.therapeutic_care` · admissions | `RECORD_BIRTH` | Actor rule | `BIRTH_RECORDED` |
| 2 | `BIRTH_RECORDED` | `nhc.identity` · vital events | `REGISTER_BIRTH` | Statutory duty | `BIRTH_REGISTERED` |
| 3 | `BIRTH_REGISTERED` | `nhc.identity` · identity | `ISSUE_PERSON_ID` | Standing policy | `PERSON_IDENTIFIED` |
| 4 | `PERSON_IDENTIFIED` | `nhc.identity` · relationships | `ESTABLISH_GUARDIANSHIP` | Mother is guardian at birth | `GUARDIANSHIP_ESTABLISHED` |
| 5 | `PERSON_IDENTIFIED` | `nhc.record` · clinical facts | `OPEN_RECORD` | Standing policy | `RECORD_OPENED` |
| 6 | `GUARDIANSHIP_ESTABLISHED` | `nhc.coverage` · enrollment | `ENROLL_DEPENDENT` | Guardian's plan covers dependents | `DEPENDENT_ENROLLED` |
| 7 | `DEPENDENT_ENROLLED` | `nhc.coverage` · provider assignment | `ASSIGN_PRIMARY_CARE` | Policy and guardian's consent | `PRIMARY_CARE_ASSIGNED` |
| 8 | `PRIMARY_CARE_ASSIGNED` | `oak_pediatrics.preventive_care` · visits | `ACCEPT_PATIENT` | Service contract and manifest | `PATIENT_ACCEPTED` |
| 9 | `PATIENT_ACCEPTED` | `nhc.public_health` · immunizations | `SCHEDULE_IMMUNIZATIONS` | Standing policy | `IMMUNIZATIONS_SCHEDULED` |

What the trace shows:

- Steps 3 to 5 are separate atomic changes in separate subdomains. Events join them.
- Step 6 uses data the coverage domain owns. No cross-domain read.
- Step 7 picks among competing providers. The pick is a coverage record.
- Step 8 is a cross-domain command. The manifest allows it.
- If Oak Pediatrics leaves, step 7 runs again. The record domain keeps every fact.

## 11. The store

Subdomains are fields. They add no folders.

```
<store>/
  <platform>.<n>/genesis/                platform seals, as today
  <platform>.<n>/<owner>.<domain>/       one folder per domain
    artifacts/<namespace>/<KIND>/<NAME>/<m>.json   each version, by the release that first sealed it
    components/…
    releases/<m>/<part>/                 root.json and projections
  federations/<federation>/              one folder per federation
    releases/<m>/manifest/               each manifest version: root.json and projections
  names.json
```

Federations sit outside platforms, because their members may run on different platforms.

## 12. RI-2 gaps

| Concept | RI-2 today | Gap |
|---|---|---|
| Atom | The workflow names its members. Each announces one event (E1). A rule refuses a contract two workflows share | None |
| Subdomain | `DPSD`, the `subdomain` field and laws M1 to M6. `web_wallet` has two subdomains | None |
| Domain | Ledger, policy, snapshot chain | None |
| Federation | The `FP` lane: a profile and manifest versions with their subscriptions, admitted under F1 to F6, in `federations/`. A member joins or leaves through a version, each version sealed on the one before it | Service contracts; the governed exit's assignments and hand-over |
| Identity | `<domain>::<CODE>_<NAME>` | Owner prefix; format crate grammar |
| Event activation | Event, member event and deadline paths, the listener, standing policies, joins, time events, and the relay between members under the manifest | None |
| Service contracts | None | A contract kind many domains implement |
| Projections | None | A projection kind with source and freshness |
| Consent | None | Consent domain and consent authorization |
| Store | `<platform>.<n>/<domain>/` | The owner prefix |

## 13. Decisions

| Question | Decision |
|---|---|
| Who owns state? | The subdomain. Each transition has one owning atom |
| What is admitted together? | A domain as one snapshot. A federation as one manifest version |
| How are domains named? | `<owner>.<domain>`, unique through an owner registry |
| How do competing providers fit? | Domains implementing a shared service contract |
| How does a domain join or leave? | Manifest versions and a governed exit |
| Who owns the health record? | One record domain, for NHC-OS. Physical distribution stays open |
| How does consent cross domains? | One consent domain; projections with a freshness bound |
| How is the store laid out? | One folder per domain; federations outside platforms |
| How does one subdomain change another? | Through an event the domain's listener delivers, under a standing policy |
| How does time start work? | Through a deadline path. The platform's scheduler alone reads the clock |
| How does an event cross domains? | Along a subscription the manifest lists. The relay copies it into the subscriber's trail |

## 14. Open questions

1. Does any case need a synchronous cross-domain query, such as an emergency allergy lookup?
2. Is one consent freshness bound enough, or one per data class?
3. Is the owner registry part of a federation, or above all federations?
4. Does a regional provider federation nest inside the national one? Who admits it?
5. Who writes and admits the mappings between a contract in an old snapshot and in a new one?
6. Which platform carries an event between members on different platforms, and whose operator
   releases a delivery that parks?

## 15. Invariants

1. Each atom has one parent subdomain and each subdomain has one parent domain.
2. Only a subdomain's atoms write its record types. Each transition has one owning atom.
3. Each all-or-nothing change stays inside one subdomain.
4. A domain is admitted as one snapshot. A federation as one manifest version.
5. A domain never reads another domain's store.
6. Commands cross domains only through listed service contracts.
7. No event, subscription, State Atom address or projection grants authority.
8. Each consequential action records its authorization basis and decision.
9. A domain leaves only through a governed exit. No person's history leaves with it.
10. Placement never moves a boundary.
11. A stale consent projection is never treated as current.
12. Egress never implies persistence.
13. An event or a deadline starts a run only under a standing policy.
14. A join waits only on a record its own domain owns.

# Design 2c — System actors and their responsibilities

A midwife records a birth at a clinic. The national registry registers the
birth and establishes guardianship. The national insurer enrolls the newborn
if the guardian's plan covers dependents.

[Design 2a](2a_design_systems_subsystems_and_federations.md) traces these
steps through NHC-OS, a national health care system. Who decides when clinics
can offer newborn enrollment? Who plans the work? Who sets the rules for
coverage?

The **system and subsystem owners** prepare the business plan and steer the
investment throughout the system's life. The **system and subsystem architects**
develop the technical plan and take responsibility for the design.
**Business, software and platform architects** carry out the plan
across their assigned domains. Each **domain owner** sets policy for one
domain and decides what it releases. People and systems then **use and
operate** what the domains release.

| Scope | Business responsibility | Technical responsibility |
| --- | --- | --- |
| System | The system owner sets priorities across subsystems and seeks funding. | The system architect decides how the subsystems will work together. |
| Subsystem | The subsystem owner plans and manages the work needed for one business purpose. | The subsystem architect coordinates the design across its domains. |
| Domain | The domain owner decides the domain's policy and confirms each change to it. | The forward-deployed architects design each change the domain owner confirms. |
| Platform | The system owner funds the platforms the domains run on. | The platform architect stewards the platform. The platform operator runs it. |
| Federation | The domain owners accept the federations that compose their domains. | The federation steward decides which domains compose and how they interact. |
| Assigned domains | The business architect works with users to define what successful delivery means. | The software and delivery platform architects design, deliver and support the capabilities. |

## 1. Three kinds of role

PGC groups roles by what they do and records each kind in a different place.

| Kind | What the role does | Where PGC records it |
| --- | --- | --- |
| Governance | Holds an authority over an artifact and proposes or accepts it. | An artifact's `proposed_by` and `accepted_by`, and the domain's authority (ledger B-1, B-2) |
| Delivery | Answers questions in a change request. Estimates and plans the work. | The decision log names who confirmed each answer. Delivery roles accept no artifact |
| Runtime | Calls a domain's operations when the release runs. | One `DBAC_` actor per role in each domain that serves it (the change request's actors) |

**A role is a responsibility, not a headcount.** One person can hold several roles.
On a small system, one person might serve as the owner, all three architects
and the platform operator. On NHC-OS, a team fills each role.

A person can also switch roles. A domain owner acts as a runtime actor when
calling the domain's operations. Each role keeps one name so readers can tell
which responsibility the person has at each step.

**Each artifact names a role by its role word.** The role words sit in
`proposed_by` and `accepted_by`. These fields name roles regardless of who fills
them.

| Role | Role word in an artifact |
| --- | --- |
| Platform architect | `platform_architect` |
| Federation steward | `federation_steward` |
| Forward-deployed business architect | `forward_deployed_business_architect`. The forward-deployed business architect proposes every generated domain artifact |
| Domain owner | `<domain>_domain_owner`, such as `web_contacts_domain_owner`. The generators always write this role word, even when ledger B-1 names the owner differently |

## 2. Who owns the business plan?

### System owner — `AC_SYSTEM_OWNER`

The system owner answers to the CEO and Board of Directors for the investment
and its results. For NHC-OS, the system owner explains which national outcomes
justify the cost and when people can expect them.

The system owner combines the subsystem proposals into one business plan and
seeks budget approval. The system owner sets the overall schedule and chooses
the outcomes for each phase.

During delivery, the system owner reports costs, risks and results to the CEO
and Board. The system owner seeks further approval as needed.

### Subsystem owner — `AC_SUBSYSTEM_OWNER`

The subsystem owner leads one part of the business, such as financing or care
delivery. The subsystem owner works with the people who will deliver and run
the service. Together they estimate the work, staffing and costs. They identify
milestones and dependencies and estimate the benefits.

The subsystem owner uses these estimates to prepare a proposal for the
business plan. During delivery, the subsystem owner tracks costs and progress
and sets local priorities. The subsystem owner brings any change that affects
another subsystem, the overall budget or the schedule to the system owner.

### How the owners steer the system over its life

| Stage | What the owners decide together |
| --- | --- |
| Planning | Which outcomes justify the investment, what each will cost to build and run, and what comes first. |
| Design and delivery | Whether the proposed design and progress still support the business plan, and which commitments need to change. |
| Rollout | Whether users, participating organizations and support teams are ready for the next phase. |
| Operations and retirement | Whether the benefits justify ongoing costs and when to expand, replace or retire a capability. |

The system and subsystem owners steer the project. Only the domain owner
can accept the domain's artifacts (section 4).

## 3. Who owns the technical plan?

### System architect — `AC_SYSTEM_ARCHITECT`

The system architect leads the technical work across the system. The system
architect develops the technical plan with the subsystem architects. Together
they identify dependencies between subsystems and decide when each shared
capability must be ready.

The system architect resolves technical conflicts between subsystems and
explains to the system owner how each decision affects cost, risk and schedule.

### Subsystem architect — `AC_SUBSYSTEM_ARCHITECT`

The subsystem architect leads the technical work for one subsystem. The
subsystem architect and the domain teams decide what each domain will provide
and how the domains will work together. They also agree on how to show that
the subsystem is ready.

The subsystem architect resolves design conflicts among business, software
and platform architects. The subsystem architect takes issues that
affect other subsystems to the system architect.

### Who answers to whom

The architects form one line of technical accountability, with the system
architect at its top.

| Role | Answers to |
| --- | --- |
| System architect | The system owner, for cost, risk and schedule |
| Subsystem architect | The system architect |
| Platform architect | The system architect, for every platform and its QoS class |
| Forward-deployed business, software and delivery platform architects | Their subsystem architect, and through that architect the system architect |

The architects follow this chain of accountability to resolve technical
conflicts. Each domain owner keeps authority over the domain's policy
(section 8).

Owners set the goals and funding limits for the technical plan. Architects
check whether they can meet those goals and offer alternatives. When a
technical choice affects a business commitment, the owners decide which
trade-off to accept. The architects then update the technical plan.

## 4. Who governs domains, platforms and federations?

Each of these roles holds an authority to accept artifacts. Construction admits
a proposal only from a role the platform profile names in `proposers` (rule
SM-13). Each domain artifact names its acceptor in `accepted_by`, and construction
admits it only when that acceptor is `<domain>_domain_owner` (rule CA-13).

| Role | Responsibility |
| --- | --- |
| Domain owner (`AC_DOMAIN_OWNER`) | Sets policy for one domain. Decides who may do what, what the domain keeps and what it promises. Answers ledger B-1 as the domain's owner and claims the domain's authority in B-2. Confirms each change request and approves its package. Accepts the domain's artifacts and each federation that may compose the domain (B-8). |
| Platform architect (`AC_PLATFORM_ARCHITECT`) | Stewards one platform. Maintains its ledger, its policy and the templates every domain answers. Proposes and accepts the platform's artifacts. Decides what the platform offers all domains, including access to outside systems and rules for retention and confidentiality. |
| Federation steward (`AC_FEDERATION_STEWARD`) | Decides which domain releases compose one federation and which events cross domain boundaries. Specifies which services one domain may ask of another. Proposes and accepts each manifest version. Each member keeps authority over its own policy. |

Only the domain owner approves a change request. Other roles help answer
the questions.

### Platforms and their QoS classes

A national registry needs stronger service guarantees than a newsletter.
The system runs one platform for each quality of service (QoS) class.
Each platform has its own ledger and its own genesis snapshot.

- **The system architect guides the platforms.** The system architect chooses
  the QoS classes the system needs and assigns each domain to a platform.
  The system architect accepts no platform artifacts.
- **The platform architect signs off on one platform.** The platform architect
  designs the genesis snapshot and accepts each platform artifact. Each
  platform has its own platform architect. One person may fill that role for
  several platforms.
- **The delivery platform architect checks each domain's needs.** The delivery
  platform architect gathers requirements for response times, volumes,
  availability and recovery. The delivery platform
  architect checks whether the domain's platform meets those requirements.
  If no platform does, the platform architect changes an existing platform or
  proposes a new one under the system architect's guidance.
- **The platform operator signs each snapshot.** On a signed platform, the
  platform operator uses the operator's key to sign every snapshot identity
  (D39). The signature attests to the bytes. The platform architect
  accepts the policy through sign-off. The two stay separate.

## 5. Who delivers the work across domains?

Three forward-deployed architects work directly with the people responsible
for an assigned group of domains. The architects share a delivery goal.
They use what they learn to estimate and plan later phases.

| Role | Responsibility |
| --- | --- |
| Business architect (`AC_FORWARD_DEPLOYED_BUSINESS_ARCHITECT`) | Works with users and business leaders to understand how they work today. Together they design the new process and agree on how to judge its success. Owns the workflows, rules and messages. Specifies when two things count as the same and defines the records and their stages. Provides examples that prove each rule. |
| Software architect (`AC_FORWARD_DEPLOYED_SOFTWARE_ARCHITECT`) | Owns the design for meeting functional requirements across the assigned domains. Specifies events, requests between domains and connections to outside systems. Defines the activity trail and the components developers write. Coordinates integration and testing with other teams. |
| Delivery platform architect (`AC_FORWARD_DEPLOYED_PLATFORM_ARCHITECT`) | Owns how the domains run. Specifies where each capability runs and keeps its data. Specifies performance, scale, availability and recovery needs. Sets out time limits and retention needs. Coordinates deployment and recovery with the platform operator. Brings any needs the platform cannot meet to the platform architect. |

The delivery platform architect serves assigned domains. The platform architect
in section 4 stewards the platform for every domain. One person may hold both
roles on a small system, and each role keeps its own name.

### Who does the change request's paperwork?

| Role | Responsibility |
| --- | --- |
| Change request worker (`AC_CR_WORKER`) | Drafts the contracts with the owner, and proposes each clause's permanent name. Records each answer only after the responsible role confirms it. Writes the translation of the approved clauses and runs the checks ([Design 4b](4b_design_change_requests.md)). Leaves all decisions to the responsible roles. A person or an AI agent may act as the worker. |

### Who protects personal data?

| Role | Responsibility |
| --- | --- |
| Privacy officer (`AC_PRIVACY_OFFICER`) | Reviews what each domain keeps about people, who may see it, how long the domain keeps it and how the domain forgets a person. Advises the domain owner, who decides. A system that holds no personal data needs no privacy officer. |

## 6. Who uses and operates the system?

Each runtime role has one or more `DBAC_` actors in each domain that serves it.
The change request names the actors and explains how the domain
recognizes each one. Each workflow's grant set names the actors who may
start it.

| Role | Responsibility | Example actors |
| --- | --- | --- |
| End user (`AC_END_USER`) | Performs the work the system supports. Explains what happens in practice, tries the proposed service and identifies gaps. | a person who registers; a mailbox owner |
| Software administrator (`AC_SOFTWARE_ADMINISTRATOR`) | Supports the live application and its users, manages operational changes and reports recurring service problems. | a contacts administrator who retries a failed notice |
| Platform operator (`AC_PLATFORM_OPERATOR`) | Runs the shared platform and holds the operator token and signing key. Activates releases on their stores. Monitors capacity and availability. Restores service after disruptions. | the operator who activates a release |
| Calling system (`AC_CALLING_SYSTEM`) | Calls the domain's operations or answers its requests. Another domain or an outside system can fill this role. The platform identifies a peer domain by its member name. People cannot sign in with that name. | web_mail_client asking web_contacts for an address |

## 7. How a decision moves through NHC-OS

The system owner proposes newborn enrollment for the first phase of NHC-OS.
Can every clinic start on the same day?

1. **The owners estimate the cost.** The care delivery owner estimates what
   clinics will spend to prepare. The civil registration and financing owners
   estimate the work for the national registry and the national insurer.
   The system owner combines their proposals into a funding request and
   drafts a schedule.
2. **The architects test the schedule.** Business architects walk through
   enrollment with midwives. Software architects trace the handoffs from
   clinic to registry to insurer. Delivery platform architects estimate how
   many clinics the platform team can bring online and support at once.
3. **The architects compare rollout options.** Clinics want one launch date,
   but the platform team can support only a few new clinics at a time.
   The care delivery architect first looks for a solution within care
   delivery. When that proves impractical, the system architect and the
   subsystem architects compare the cost and timing of two options. The
   platform team could add capacity for a national launch, or clinics could
   join one region at a time.
4. **The owners choose a regional rollout.** The system owner weighs cost and
   timing with the subsystem owners and seeks any extra funding they need.
   The owners revise the schedule. The architects update the technical plan.
   Before each region joins, users and administrators help the teams check
   that the clinics are ready.
5. **The architects record each change.** The architects write a change
   request for each affected domain. The federation steward permits requests
   between the clinic, registry and insurer domains. Each domain owner
   confirms the change to that domain.

## 8. Where project responsibility ends

The system and subsystem owners set the rollout schedule for newborn enrollment.
The national insurer still decides which plans cover dependents. As the
owner of the Coverage domain, the insurer keeps authority over that domain's
policy and releases. Each organization in NHC-OS governs its own domains.

Each domain team records the changes in a
[change request](../catalogs/CR_AUTHORING_GUIDELINES.md). The lead for each part consults
the roles in the table below. The domain owner confirms the whole request.
[Design 4b](4b_design_change_requests.md) explains how the team turns the
request into a specification.

| Change request part | Leads | Consulted | Confirms |
| --- | --- | --- | --- |
| The domain, its purpose and its scope | Domain owner | Subsystem architect, federation steward | Domain owner |
| Who takes part, the workflows, sameness, names and examples | Business architect | End users, software administrator | Domain owner |
| Records and stages | Business architect | Software architect | Domain owner |
| Privacy, disclosures, retention and the activity trail | Software architect | Privacy officer, delivery platform architect, software administrator | Domain owner |
| Events, requests between domains, time and outside systems | Software architect | Federation steward, the other domain's software architect | Domain owner |
| Operating limits and where capabilities run | Delivery platform architect | Platform architect, platform operator | Domain owner |
| What waits and what is undecided | Domain owner | Every lead | Domain owner |

## 9. Principals and roles at run time

Every run answers one question: who authorized it? The platform answers with a principal, one
person or one system, who acted in one role (D153, D154).

### 9.1 Three terms

| Term | Meaning |
|---|---|
| **Principal** | Who acts: one person, or one system. Each principal has its own identity, and nobody shares one |
| **Role** | What a principal may do in one domain. A grant names roles. A role is never a principal, and nobody signs in as one |
| **Role holding** | A record that a principal holds a role in a domain, from a given commit, assigned by a given principal |

A system principal is a federation member. The manifest names each member, and its link key proves
it. A member that acts for a person, through `signs_in_through`, passes the reference the person's
own domain gives.

### 9.2 Sign-in by link

A person signs in as themselves. The web interface takes a person's email address alone, and mails
a one-time link to it. Only opening the link starts a session, and the browser holds only the
session's random identifier. A link works once, within fifteen minutes. A session lasts until the
person signs out or the server stops. On a test drive, a stand-in mail server carries the links, and
the server shows its sent letters at `/outbox`.

### 9.3 Admission by role

1. **Each actor declares a kind,** in domain ledger B-4:
   - `person`: any signed-in principal, acting as themselves. Nobody assigns it.
   - `role`: a principal acts in it only while they hold it.
   - `member`: a federation member, which the manifest and its link key prove. A member never calls by
     command.
2. **Each actor has an identification** (`DEID`). It names the method, the facts the method proves, how
   long the proof lasts and what anyone takes on trust. A mailed link proves that a person controls an
   address. A name a caller only states proves nothing.
3. **The platform admits a command in a fixed order.** It checks the facts the grant needs, then the
   role, the inputs, the caller's account, the record's owner, the separations, the rules and the guard.
4. **The constitution keeps acts apart,** in domain ledger B-9. It names roles that one principal never
   holds together. It also says whether a role's holder may act on their own record.
5. **The platform refuses** an unproved fact, an unheld or revoked role, a holding that breaks a
   separation, and an act a holder may not take on their own record.

A person acts in each role they hold. The page offers each operation the person may call as
themselves or in one of those roles, and says which role acted.

### 9.4 Holdings and the domain owner

Who holds which role is authority, not business data, so no domain writes or declares it. The
platform keeps each domain's holdings in the `roles` part of its store, keyed by the domain's own
reference for the principal. Two platform operations change them, `roles assign` and `roles revoke`,
and only the domain owner runs them. Each writes a `role_change` record into the evidence: who,
which role, by whom, and the commit it took effect at. A holding lasts until revoked. A domain trusts
only its own holdings: `web_shop` never takes a role from `web_contacts`.

The domain's authority names its owner. The owner holds `domain owner` with no record, and assigns
every other role by a run. A CR changes policy. An owner is replaced by a run that the federation
steward co-signs, which RI-2 does not offer yet.

### 9.5 The People and roles page

The web interface gives each person who owns a domain one page: a row per person, a column per role
of each domain they own, and a switch in each cell. Each switch runs `roles assign` or `roles revoke`
in the domain that owns the role, so one page covers the federation while each domain keeps its own
holdings and evidence.

### 9.6 The execution record

Each execution record keeps the principal and the role the grant matched. It keeps the principal as
the domain's own reference, a keyed hash of the name under the domain's secret, so no email address
appears in evidence. It names `run`, the run's identity, which `PPCN_EVIDENCE_ATTESTATION_PROVENANCE`
defines.

### 9.7 The cast

`CAST.json` lists every person the suite and the drive use, each with a first name and a last name.
A person who needs no working mailbox gets an `@omnibachi.org` address. Each conformance scenario
starts by assigning the cast's roles, so the tests drive the same path people use. One person owns
every conformance domain and holds every role but one of each pair kept apart. RI-2 keeps no root
account: each of the owner's runs records the owner and the role, and every separation applies to
the owner too.

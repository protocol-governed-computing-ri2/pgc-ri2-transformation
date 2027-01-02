# System actors and their responsibilities

A midwife records a birth at a clinic. The national registry registers the
birth and establishes guardianship. The national insurer enrolls the newborn
if the guardian's plan covers dependents.

[The health care example](HEALTH_CARE_EXAMPLE.md) traces these
steps through NHC-OS, a national health care system. Who decides when clinics
can offer newborn enrollment? Who plans the work? Who sets the rules for
coverage?

The **system and subsystem owners** prepare the business plan and steer the
investment throughout the system's life. The **system and subsystem architects**
develop the technical plan and take responsibility for the design.
**Business, software and platform architects** carry out the plan
across their assigned domains. Each **domain stakeholder** sets policy for one
domain and decides what it releases. People and systems then **use and
operate** what the domains release.

| Scope | Business responsibility | Technical responsibility |
| --- | --- | --- |
| System | The system owner sets priorities across subsystems and seeks funding. | The system architect decides how the subsystems will work together. |
| Subsystem | The subsystem owner plans and manages the work needed for one business purpose. | The subsystem architect coordinates the design across its domains. |
| Domain | The domain's stakeholder decides the domain's policy and confirms each change to it. | The forward-deployed architects design each change the stakeholder confirms. |
| Platform | The system owner funds the platforms the domains run on. The platform's stakeholder accepts each change to it. | The platform architect designs the platform and proposes each change. The platform operator runs it. |
| Federation | The federation's stakeholder accepts each version. Each domain's stakeholder accepts the federations that may compose the domain. | The system architect proposes which domains compose and how they interact. |
| Assigned domains | The business architect works with users to define what successful delivery means. | The software and delivery platform architects design, deliver and support the capabilities. |

## 1. Three kinds of role

PGC groups roles by what they do and records each kind in a different place.

| Kind | What the role does | Where PGC records it |
| --- | --- | --- |
| Governance | Holds an authority over an artifact and proposes or accepts it. | An artifact's `proposed_by` and `accepted_by`, and the domain's authority (`DPAU`) |
| Delivery | Answers questions in a change request. Estimates and plans the work. | A change request's problem table names who answered and who confirmed. Delivery roles accept no artifact |
| Runtime | Calls a domain's operations when the release runs. | One `DBAC_` actor per role in each domain that serves it (the change request's actors) |

**A role is a responsibility, not a headcount.** One person can hold several roles.
On a small system, one person might serve as the owner, all three architects
and the platform operator. On NHC-OS, a team fills each role.

A person can also switch roles. A domain stakeholder acts as a runtime actor when
calling the domain's operations. Each role keeps one name so readers can tell
which responsibility the person has at each step.

**Each artifact names a role by its role word.** The role words sit in
`proposed_by` and `accepted_by`. These fields name roles regardless of who fills
them.

| Role | Role word in an artifact |
| --- | --- |
| Platform architect | `platform_architect` |
| System architect | `system_architect`. The system architect proposes every federation artifact |
| Forward-deployed business architect | `forward_deployed_business_architect`. The forward-deployed business architect proposes every generated domain artifact |
| Owner | `owner`. The owner accepts the platform's profiles and every authority |
| Stakeholder | `stakeholder`. The artifact's authority says of what: the platform, one domain or one federation |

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

The system and subsystem owners steer the project. Only the domain stakeholder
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
conflicts. Each domain stakeholder keeps authority over the domain's policy
(section 8).

Owners set the goals and funding limits for the technical plan. Architects
check whether they can meet those goals and offer alternatives. When a
technical choice affects a business commitment, the owners decide which
trade-off to accept. The architects then update the technical plan.

## 4. Who governs domains, platforms and federations?

**One role proposes, and another accepts.** Construction admits a proposal only from a role the platform
profile names in `proposers` (rule SM-13). Each authority names the role that accepts for it in
`accepts_by`, and construction refuses an artifact that names any other acceptor (rule CA-14).

**The owner appoints each stakeholder,** and the platform keeps who holds the role outside every seal. The operator names
the first owner. A new stakeholder changes no release.

| Role | Responsibility |
| --- | --- |
| Owner (`AC_OWNER`) | Holds the root authority. Constitutes every other authority. Accepts each domain's own authority, and, together with the platform architect, each profile that judges the platform. First holds the platform's stakeholder role, and may appoint somebody else. |
| Domain stakeholder (`AC_DOMAIN_STAKEHOLDER`) | Sets policy for one domain. Decides who may do what, what the domain keeps and what it promises. Confirms each change request and approves its rules. Accepts the domain's artifacts and each federation that may compose the domain. |
| Platform architect (`AC_PLATFORM_ARCHITECT`) | Answers for one platform. Maintains its ledger, its policy and the templates of every change request. Proposes the platform's artifacts, and the platform's stakeholder accepts them. Decides what the platform offers all domains, including access to outside systems and rules for retention and confidentiality. |
| System architect (`AC_SYSTEM_ARCHITECT`) | Answers for one federation, and works it out with the platform architect and the business architects of its members. Proposes which domain releases compose it, which events cross domain boundaries and which services one domain may ask of another. The federation's stakeholder accepts each manifest version. Each member keeps authority over its own policy. |

Only the domain stakeholder approves a change request. Other roles help answer
the questions. **The approval is a signature.** The owner signs which key approves
a domain's rules, and the holder of that key signs the rules of each change
([Writing a domain](WRITING_A_DOMAIN.md)).

### Platforms and their QoS classes

A national registry needs stronger service guarantees than a newsletter.
The system runs one platform for each quality of service (QoS) class.
Each platform has its own ledger and its own genesis snapshot.

- **The system architect guides the platforms.** The system architect chooses
  the QoS classes the system needs and assigns each domain to a platform.
  The system architect accepts no platform artifacts.
- **The platform architect answers for one platform.** The platform architect
  designs the genesis snapshot and proposes each platform artifact. The
  platform's stakeholder accepts it. Each platform has its own platform architect. One person may fill that role for
  several platforms.
- **The delivery platform architect checks each domain's needs.** The delivery
  platform architect gathers requirements for response times, volumes,
  availability and recovery. The delivery platform
  architect checks whether the domain's platform meets those requirements.
  If no platform does, the platform architect changes an existing platform or
  proposes a new one under the system architect's guidance.
- **The platform operator signs each snapshot.** On a signed platform, the
  platform operator uses the operator's key to sign every snapshot identity
  (D39). The signature attests to the bytes. The platform's
  stakeholder accepts the policy. The two stay separate.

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
in section 4 answers for the platform for every domain. One person may hold both
roles on a small system, and each role keeps its own name.

### Who does the change request's paperwork?

| Role | Responsibility |
| --- | --- |
| Change request worker (`AC_CR_WORKER`) | Asks the questions of the change request, and records each answer only after the responsible role confirms it. Drafts the rules, the test cases and the bindings, and runs the checks ([Writing a domain](WRITING_A_DOMAIN.md)). Leaves all decisions to the responsible roles. A person or an AI agent may act as the worker. |

### Who protects personal data?

| Role | Responsibility |
| --- | --- |
| Privacy officer (`AC_PRIVACY_OFFICER`) | Reviews what each domain keeps about people, who may see it, how long the domain keeps it and how the domain forgets a person. Advises the domain stakeholder, who decides. A system that holds no personal data needs no privacy officer. |

## 6. Who uses and operates the system?

Each runtime role has one or more `DBAC_` actors in each domain that serves it.
The change request names the actors and explains how the domain
recognizes each one. Each workflow names the actors who may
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
   request for each affected domain. The system architect proposes the requests
   between the clinic, registry and insurer domains, and the federation's
   stakeholder accepts them. Each domain stakeholder
   confirms the change to that domain.

## 8. Where project responsibility ends

The system and subsystem owners set the rollout schedule for newborn enrollment.
The national insurer still decides which plans cover dependents. As the
stakeholder of the Coverage domain, the insurer keeps authority over that domain's
policy and releases. Each organization in NHC-OS governs its own domains.

Each domain team records the changes in a
[change request](WRITING_A_DOMAIN.md). The lead for each part consults
the roles in the table below. The domain stakeholder confirms the whole request,
and approves its rules.

| Change request part | Leads | Consulted | Confirms |
| --- | --- | --- | --- |
| The domain, its purpose and its scope | Domain stakeholder | Subsystem architect, system architect | Domain stakeholder |
| Who takes part, the workflows, sameness, names and examples | Business architect | End users, software administrator | Domain stakeholder |
| Records and stages | Business architect | Software architect | Domain stakeholder |
| Privacy, disclosures, retention and the activity trail | Software architect | Privacy officer, delivery platform architect, software administrator | Domain stakeholder |
| Events, requests between domains, time and outside systems | Software architect | System architect, the other domain's software architect | Domain stakeholder |
| Operating limits and where capabilities run | Delivery platform architect | Platform architect, platform operator | Domain stakeholder |
| What waits and what is undecided | Domain stakeholder | Every lead | Domain stakeholder |

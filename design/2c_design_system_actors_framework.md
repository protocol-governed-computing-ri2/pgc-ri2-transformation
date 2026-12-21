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
| Delivery | Answers questions in a change request. Estimates and plans the work. | The change request's role table. Delivery roles accept no artifact |
| Runtime | Calls a domain's operations when the release runs. | One `DBAC_` actor per role in each domain that serves it (change request Q3) |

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
  availability and recovery (change request Q11). The delivery platform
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
| Change request worker (`AC_CR_WORKER`) | Numbers each line of the change request. Uses `Clarify` tables to ask about unclear lines. Records each answer only after the responsible role confirms it. Writes the package beneath the confirmed answers and runs the checks ([Design 4b](4b_design_change_requests.md)). Leaves all decisions to the responsible roles. A person or an AI agent may act as the worker. |

### Who protects personal data?

| Role | Responsibility |
| --- | --- |
| Privacy officer (`AC_PRIVACY_OFFICER`) | Reviews what each domain keeps about people, who may see it, how long the domain keeps it and how the domain forgets a person. Advises the domain owner, who decides. A system that holds no personal data needs no privacy officer. |

## 6. Who uses and operates the system?

Each runtime role has one or more `DBAC_` actors in each domain that serves it.
The change request names the actors in Q3 and explains how the domain
recognizes each one. The domain's constitution grants each actor only
the operations that the rows for that actor authorize.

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
[change request](../catalogs/CR_TEMPLATE.md). The lead for each part consults
the roles in the table below. The domain owner confirms the whole request.
[Design 4b](4b_design_change_requests.md) explains how the team turns the
request into a specification.

| Change request part | Leads | Consulted | Confirms |
| --- | --- | --- | --- |
| Q1, Q2: the domain and its purpose | Domain owner | Subsystem architect, federation steward | Domain owner |
| Q3, Q4, Q5, Q8, Q10: who takes part, the workflows, sameness, names and examples | Business architect | End users, software administrator | Domain owner |
| Q6: records and stages | Business architect | Software architect | Domain owner |
| Q6: privacy, retention and the activity trail | Software architect | Privacy officer, delivery platform architect, software administrator | Domain owner |
| Q7: events, requests between domains, time and outside systems | Software architect | Federation steward, the other domain's software architect | Domain owner |
| Q11: operating limits and where capabilities run | Delivery platform architect | Platform architect, platform operator | Domain owner |
| Q9: what waits and what is undecided | Domain owner | Every lead | Domain owner |

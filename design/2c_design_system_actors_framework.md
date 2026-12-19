# Design 2c — System actors and their responsibilities

Who decides what a large system should achieve, what it will cost, and how to
deliver it? Consider NHC-OS, the national health care system described in
[Design 2a](2a_design_systems_subsystems_and_federations.md). A single outcome,
such as enrolling a newborn, can require work by clinics, the national registry
and the national insurer.

The **owners** prepare the business plan and steer the investment throughout
the system's life. The **system and subsystem architects** develop the technical
plan and take responsibility for the design. **Business, software and platform
architects** work together across assigned groups of domains to deliver the plan.
Each **domain owner** decides the policy and releases of one domain. People and
systems then **use and operate** what the domains release.

| Scope | Business responsibility | Technical responsibility |
| --- | --- | --- |
| System | The system owner sets priorities across subsystems and seeks funding. | The system architect decides how the subsystems will work together. |
| Subsystem | The subsystem owner plans and manages the work needed for one business purpose. | The subsystem architect coordinates the design across its domains. |
| Domain | The domain owner decides the domain's policy and confirms each change to it. | The forward-deployed architects design each change the domain owner confirms. |
| Platform | The system owner funds the platform every domain runs on. | The platform architect stewards the platform, and the platform operator runs it. |
| Federation | The domain owners accept the federations that compose their domains. | The federation steward decides which domains compose and how they interact. |
| Assigned domains | The business architect works with users to define what successful delivery means. | The software and delivery platform architects design, deliver and support the capabilities. |

## 1. Three kinds of role

Each role in this design is one of three kinds. PGC records each kind in a
different place.

| Kind | What the role does | Where PGC records it |
| --- | --- | --- |
| Governance | Proposes or accepts an artifact, and holds an authority over it. | An artifact's `proposed_by` and `accepted_by`, and the domain's authority (ledger B-1, B-2) |
| Delivery | Answers a change request's questions, and estimates and plans the work. | The change request's role table. Delivery roles accept no artifact |
| Runtime | Calls a domain's operations once a release runs. | One `DBAC_` actor per role in each domain that serves it (change request Q3) |

**A role is a responsibility, not a headcount.** One person may hold many
roles. On a small system, one person can be the owner, all three architects
and the platform operator. On NHC-OS, each role is a team. The artifacts name
roles and never people, so the same artifacts serve both. A domain owner who
calls the domain's operations also acts as a runtime actor. Each role keeps one
name, so a reader always knows which hat a person wears.

**Each artifact names a role by its role word.** Construction reads the role
word in an artifact's `proposed_by` and `accepted_by`.

| Role | Role word in an artifact |
| --- | --- |
| Platform architect | `platform_architect` |
| Federation steward | `federation_steward` |
| Forward-deployed business architect | `forward_deployed_business_architect`, the proposer of every generated domain artifact |
| Domain owner | `<domain>_domain_owner`, such as `web_contacts_domain_owner`. The generators write this word whatever words ledger B-1 uses for the owner |

## 2. Who owns the business plan?

### System owner — `AC_SYSTEM_OWNER`

The system owner is the business leader accountable to the CEO and Board of
Directors for the investment and its results. For NHC-OS, that means explaining
which national outcomes justify the cost and when people can expect to see them.

The system owner combines the subsystem proposals into one business plan,
seeks budget approval, sets the high-level schedule and decides which outcomes
to deliver in each phase. As work progresses, the owner reports costs, risks
and results to the CEO and Board and seeks further approval when needed.

### Subsystem owner — `AC_SUBSYSTEM_OWNER`

The subsystem owner is the business leader responsible for an assigned part of
the system, such as financing or care delivery. This owner works with the people
who will deliver and run the service to estimate the work, staffing, costs,
milestones, dependencies and expected benefits.

These estimates form the subsystem's contribution to the business plan. During
delivery, the subsystem owner tracks actual costs and progress, manages local
priorities and brings changes that affect other subsystems or the overall
budget and schedule to the system owner.

### How the owners steer the system over its life

| Stage | What the owners decide together |
| --- | --- |
| Planning | Which outcomes justify the investment, what each will cost to build and run, and what comes first. |
| Design and delivery | Whether the proposed design and progress still support the business plan, and which commitments need to change. |
| Rollout | Whether users, participating organizations and support teams are ready for the next phase. |
| Operations and retirement | Whether the benefits justify ongoing costs and when to expand, replace or retire a capability. |

The system and subsystem owners steer the project. They accept no domain's
artifacts: each domain owner keeps that authority (section 4).

## 3. Who owns the technical plan?

### System architect — `AC_SYSTEM_ARCHITECT`

The system architect is the technical lead for the whole system. Working with
subsystem architects, this person develops the technical plan, identifies
dependencies across subsystems and sets the order in which shared capabilities
must be ready. The system architect resolves technical conflicts that span
subsystems and explains the cost, risk and schedule implications to the system
owner.

### Subsystem architect — `AC_SUBSYSTEM_ARCHITECT`

The subsystem architect is the technical lead for one subsystem. This person
works with the domain teams to identify the capabilities each domain will
provide, how they will work together and how the teams will demonstrate that
the subsystem is ready. The subsystem architect resolves design conflicts
among business, software and platform architects and takes cross-subsystem
issues to the system architect.

### Who answers to whom

The architects form one line of technical accountability, with the system
architect at its top.

| Role | Answers to |
| --- | --- |
| System architect | The system owner, for cost, risk and schedule |
| Subsystem architect | The system architect |
| Platform architect | The system architect, for every platform and its QoS class |
| Forward-deployed business, software and delivery platform architects | Their subsystem architect, and through that architect the system architect |

Accountability decides who resolves a technical conflict. It grants no
authority over a domain's policy: the domain owner keeps that (section 8).

The two plans inform each other. Owners state the desired outcomes and funding
limits. Architects test feasibility and offer alternatives. If a technical
choice would change a business commitment, the owners decide which trade-off
to accept and the architects update the technical plan.

## 4. Who governs domains, platforms and federations?

These roles hold an authority. Each accepts artifacts, and construction checks
that the right role accepted each one.

| Role | Responsibility |
| --- | --- |
| Domain owner (`AC_DOMAIN_OWNER`) | Decides one domain's policy: who may do what, what the domain keeps and what it promises. Answers ledger B-1 as the domain's owner, and claims the domain's authority in B-2. Confirms each change request and approves its package. Accepts the domain's artifacts, and accepts each federation that may compose the domain (B-8). |
| Platform architect (`AC_PLATFORM_ARCHITECT`) | Stewards one platform: its ledger, its policy and the templates every domain answers. Proposes and accepts the platform's artifacts. Decides what the platform offers every domain alike, such as its doors to outside systems and its retention and confidentiality rules. |
| Federation steward (`AC_FEDERATION_STEWARD`) | Stewards one federation: which domain releases compose, which events cross and which services one domain may ask of another. Proposes and accepts each manifest version. Holds no authority over any member's policy. |

The domain owner is the one approver of a change request. The other roles
inform the answers, and the domain owner decides.

### Platforms and their QoS classes

A genesis snapshot belongs to a platform, not to a domain. Domains need
different qualities of service: a registry needs strong guarantees, and a
newsletter does not. So a system runs several platforms, one per QoS class,
each with its own ledger and its own genesis snapshot.

- **The system architect guides the platforms.** It decides which QoS classes
  the system needs, and which platform each domain runs on. It accepts no
  platform artifact.
- **The platform architect signs off one platform.** It designs the platform's
  genesis snapshot, and accepts each of its artifacts. Each platform has its
  own platform architect, and one person may steward several platforms.
- **The delivery platform architect brings each domain's needs.** It gathers a
  domain's response times, volumes, availability and recovery needs (change
  request Q11), and checks them against the domain's platform. When no
  platform meets them, the platform architect changes a platform or proposes a
  new one, under the system architect's guidance.
- **The platform operator signs each snapshot.** On a signed platform, the
  operator's key signs every snapshot identity (D39). That signature attests to
  the bytes. The platform architect's acceptance decides the policy. The two
  stay separate.

## 5. Who delivers the work across domains?

A forward-deployed architect works directly with the people responsible for
an assigned group of domains. The three architects share the same delivery
goal and bring different expertise to it. Their findings also inform the
estimates and plans for later phases.

| Role | Responsibility |
| --- | --- |
| Business architect (`AC_FORWARD_DEPLOYED_BUSINESS_ARCHITECT`) | Works with users and business leaders to understand current practice, define the future process and agree how to judge whether it works. Owns what the domain does: the workflows, the rules and messages, what makes two things the same, the records and their stages, and the examples that prove each rule. |
| Software architect (`AC_FORWARD_DEPLOYED_SOFTWARE_ARCHITECT`) | Owns how the domain meets its functional requirements across the assigned domains: the events, the requests one domain makes of another, the outside systems it reaches, the activity trail and the components developers write. Coordinates integration and testing with the other teams. |
| Delivery platform architect (`AC_FORWARD_DEPLOYED_PLATFORM_ARCHITECT`) | Owns how the domains run: performance, scale, availability, recovery, time limits, retention and where each capability runs or keeps its data. Coordinates deployment and recovery with the platform operator. Raises each need the platform does not meet with the platform architect. |

The delivery platform architect serves assigned domains. The platform architect
in section 4 stewards the platform for every domain. One person may hold both
roles on a small system, and each role keeps its own name.

### Who does the change request's paperwork?

| Role | Responsibility |
| --- | --- |
| Change request worker (`AC_CR_WORKER`) | Numbers the change request's lines, asks about unclear lines in `Clarify` tables, writes the package beneath the confirmed answers and runs the checks ([Design 4b](4b_design_change_requests.md)). Records only answers the role responsible for them confirms. Decides nothing. A person or an AI agent may act as the worker. |

### Who protects personal data?

| Role | Responsibility |
| --- | --- |
| Privacy officer (`AC_PRIVACY_OFFICER`) | Reviews what each domain keeps about people, who may see it, how long it stays and how a person is forgotten. Advises the domain owner, who decides. A system that holds no personal data needs no privacy officer. |

## 6. Who uses and operates the system?

Each runtime role becomes one or more `DBAC_` actors in the domains that serve
it. A change request names them in Q3, with how the domain recognizes each one.
The constitution of each domain grants each actor exactly the operations its
rows authorize.

| Role | Responsibility | Example actors |
| --- | --- | --- |
| End user (`AC_END_USER`) | Performs the work the system supports. Explains what happens in practice, tries the proposed service and identifies gaps. | a person who registers; a mailbox owner |
| Software administrator (`AC_SOFTWARE_ADMINISTRATOR`) | Supports the live application and its users, manages operational changes and reports recurring service problems. | a contacts administrator who retries a failed notice |
| Platform operator (`AC_PLATFORM_OPERATOR`) | Operates the shared platform: holds the operator token and signing key, activates releases on their stores, monitors capacity and availability, and restores service after disruptions. | the operator who activates a release |
| Calling system (`AC_CALLING_SYSTEM`) | Another domain, or an outside system, that calls the domain's operations or answers its requests. The platform names a peer domain by its member name, and no person may sign in with that name. | web_mail_client asking web_contacts for an address |

## 7. How a decision moves through NHC-OS

Suppose the system owner proposes newborn enrollment for the first phase.
The question is whether every clinic can participate at launch.

1. **Build the business case.** The care delivery owner estimates the cost of
   preparing clinics. The civil registration and financing owners estimate
   the work needed at the national registry and insurer. The system owner
   combines the proposals into a funding request and a preliminary schedule.
2. **Test the plan.** Business architects walk through enrollment with midwives.
   Software architects work through the handoffs between clinics, registry
   and insurer. Delivery platform architects estimate how many clinics can be
   brought online and supported at once.
3. **Resolve a conflict.** Suppose clinics need one rollout date but the
   platform team can support only a few clinics at a time. The care delivery
   architect first looks for a local solution. The system architect works
   with the other subsystem architects to compare two feasible options,
   adding capacity for a national launch or rolling out by region.
4. **Decide and follow through.** The system owner weighs cost and timing with
   the subsystem owners and seeks any additional funding required. If they
   choose a regional rollout, the owners revise the phasing plan. Architects
   revise the technical plan. Users and administrators help the teams judge
   readiness before the next region joins.
5. **Record each domain's change.** The architects write a change request for
   each affected domain. The federation steward permits the requests between
   the clinic, registry and insurer domains. Each domain owner confirms their
   own domain's change.

## 8. Where project responsibility ends

NHC-OS brings together independently governed organizations. The system and
subsystem owners steer the project. Each domain owner keeps authority over
its own policy and releases. For example, funding newborn enrollment gives
the project a delivery goal. The national insurer still decides the policy
for its Coverage domain.

The domain teams record agreed changes in the [change request](../catalogs/CR_TEMPLATE.md)
for each affected domain. The table below says which role leads each part.
The domain owner confirms the request.
[Design 4b](4b_design_change_requests.md) describes how it becomes a specification.

| Change request part | Leads | Consulted | Confirms |
| --- | --- | --- | --- |
| Q1, Q2: the domain and its purpose | Domain owner | Subsystem architect, federation steward | Domain owner |
| Q3, Q4, Q5, Q8, Q10: who takes part, the workflows, sameness, names and examples | Business architect | End users, software administrator | Domain owner |
| Q6: records and stages | Business architect | Software architect | Domain owner |
| Q6: privacy, retention and the activity trail | Software architect | Privacy officer, delivery platform architect, software administrator | Domain owner |
| Q7: events, requests between domains, time and outside systems | Software architect | Federation steward, the other domain's software architect | Domain owner |
| Q11: operating limits and where capabilities run | Delivery platform architect | Platform architect, platform operator | Domain owner |
| Q9: what waits and what is undecided | Domain owner | Every lead | Domain owner |

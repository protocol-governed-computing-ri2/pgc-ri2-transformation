# Origins of the Atom Model

This paper traces the atom model from the owner's proposal through three views of that proposal.
Papers 01 through 05 describe the current design. Sections 1 and 2 below trace earlier proposals, including single-writer ownership. The decision in brief reflects the current rules.

## The decision in brief

- **GO.** RI-2 implements atoms in slices (the roadmap (`../doc/ROADMAP.md`, §5)).
- **Four levels:** atoms own behavior, subdomains own state, domains own governance, federations compose.
- **The crux is answered.** An atom owns no state. Its subdomain owns the record types. One atom owns
  each transition, and every read is declared.
- **Atoms are never sealed alone.** A domain is admitted whole.
- **The Platform Atom is dropped.** Bindings and federation cover placement.

---

## 1. The idea

### 1.1 Where it comes from

The genesis workflow showed that workflows make natural units of change. RI-2 already builds a
domain one workflow at a time: each change request adds one workflow (MR-21), and each type-1
workflow has one trigger, one all-or-nothing change, and exactly one event (D-4, D-77). The owner
asked what happens when the workflow also becomes the unit of all other concerns.

### 1.2 The owner's proposal

1. **An atom is a set of singletons** built around one workflow that any number of actors may invoke.
2. **Atoms compose** subdomains, domains and families of domains, up to major business software such as
   national health care (the NHC-OS project).
3. **Atoms communicate only through events.**
4. **Each atom is a closed unit of design, change and execution.** It needs only the events or
   commands that wake it, and the events it announces. Atoms generate events, and actors generate
   commands.
5. **A snapshot draws the boundaries that people read,** such as subdomains and domains. The machine deals with
   globally addressable atoms.

The owner's later view widened the idea to three kinds of atom, a security model and a view of
boundaries.

### 1.3 Three kinds of atom

| Atom | Unit of change | What it is |
|---|---|---|
| **Domain Atom (DA)**, first called the Functional Atom | One workflow | The behavior: one workflow and the kinds it needs |
| **State Atom (SA)** | One name-value pair | The state: a named value that Domain Atoms read and write |
| **Platform Atom (PA)** | To be defined | Where atoms run: a placement, such as one node or a federation |

**The Domain Atom's members.** The owner wrote the tuple as `<WF, IN, EV | CC, CT, CC, RB | TI, TE>`.
The repeated CC most likely means CS, the capability side effect, and RB means RI-2's execution runtime
binding, `DERB`. The reconciled tuple is:

| Group | Members |
|---|---|
| The workflow and what triggers it | `WF` workflow, `IN` intent, `EV` event |
| What it runs | `CC` capability contract, `CT` capability transform, `CS` capability side effect, `ERB` execution runtime binding |
| How data crosses its edge | `TI` transport ingress, `TE` transport egress |

Actors (`AC`) stand outside the atom. Any number of them may invoke it. In RI-2, each code carries
its lane in front, as in `DBWF`.

**What "singleton" means.** The system declares each member once and gives it one global identity.
"Singleton" does not limit executions. One atom may run many times at once, and each run may have
its own context. Two members are not singletons: actors are many by design, and a binding depends
on where the workflow runs. One workflow may therefore have several bindings, one per placement.
RI-2 already keeps bindings separate from the lanes in their own part (D41).

### 1.4 The State Atom

- **A name** is globally unique, and extends the artifact namespace.
- **A value** is a scalar, a vector (a row) or a matrix (a table), and never a tensor.
- **Access** extends the workflow authorization model to read, write and delete, as in Unix.
- **Storage** is any commercial database the side effect and the platform policy choose. Logical
  databases are compositions of State Atoms, mapped to physical storage.
- **Another Possibility**
State Atom = a globally addressable, typed name:value object representing an independently governed unit of authoritative business state. Its value may contain primitive attributes, structured records, collections, and explicit references to other State Atoms.

- *Example Relationships*

   ```yaml
   name: relationship:98765

   value:
   relationship_type: LEGAL_GUARDIAN
   subject: person:12345
   object: person:67890
   valid_from: "2026-12-01"
   valid_to: null
   status: ACTIVE
  ```

- *Example Logical State Atom representation*

   For example, define a registry for a newborn's lifecycle:

   ```yaml
   name: registry:newborn:12345

   value:
   type: APPEND_ONLY_EVENT_REGISTRY

   events:
      - event_id: evt-000001
         event_type: BIRTH_REGISTERED
         subject: person:12345
         occurred_at: 2026-12-01T09:15:00Z
         recorded_at: 2026-12-01T09:15:03Z
         producer: FA:BIRTH_REGISTRATION
         payload:
         jurisdiction: Oregon

      - event_id: evt-000002
         event_type: IDENTITY_CONFIRMED
         subject: person:12345
         occurred_at: 2026-12-01T09:20:00Z
         recorded_at: 2026-12-01T09:20:01Z
         producer: FA:IDENTITY_RESOLUTION
         payload:
         identity_status: CONFIRMED
   ```


This is the logical representation. It does not imply that the entire sequence is physically stored as one document or one database row.

The relationship is itself a named, addressable object. It provides several advantages:

   - Both people retain independent identities.
   - One person can have multiple relationships.
   - Relationships have their own lifecycle.
   - Relationships can carry evidence, dates, status and authorization.
   - Changing a relationship does not require rewriting either person's record.

### 1.5 The Platform Atom

The Platform Atom names a placement:

- one node with a CPU, as one process with threads;
- one node with a GPU, as several processes with threads;
- several federated nodes, in the cloud, across operating systems and in containers such as LXC or
  Docker.

Its unit of change is still open.

### 1.6 Security and boundaries

**Roles map to compositions of Domain Atoms.** A role receives a set of Domain Atoms and the
privileges that apply. One Domain Atom can serve several roles for reading. Write and delete rights
take a stricter profile.

**Events form the control plane, and transports the data plane.** An event wakes an atom. `TI` and
`TE` carry its data.

**Three boundaries stay apart.** The software boundary can shrink to a single Domain Atom, or it can
group many, once each transport is classed as internal to the software or crossing to the outside
world. The platform boundary is orthogonal to the software boundary. The system boundary takes in
both. How far each shrinks depends on how fine-grained the model is.

---

## 2. The three views, reconciled

| Topic | Owner | Claude | ChatGPT | Reconciled position |
|---|---|---|---|---|
| Worth pursuing? | Yes, without deep research | Yes, with little research | Yes, through a controlled experiment, not research | Pursue it through an experiment on paper |
| The unit | One workflow is one atom | Matches RI-2's type-1 workflow | The smallest independently governed unit of design, change, admission and execution | Adopt ChatGPT's wording. The workflow is the atom's core |
| Communication | Events only | Workflows already connect only through events (D-5) | Events only, with queries and state treated with care | Events carry control. Reads need a declared path |
| State | Not addressed at first. The State Atom answers it later | The crux: records shared across workflows are a second channel | Owning, changing and reading state are three questions. Model C: one writer, declared readers | The initial choice was Model C. Paper 03 assigns record types to subdomains and each transition to one Domain Atom. |
| Commands and events | Actors send commands, atoms announce events | Not addressed | An event is a fact and grants no authority. It must not be a disguised command | Adopt ChatGPT's contract |
| Singleton | Every member a singleton | Not addressed | One declaration and one identity, never one execution | Adopt ChatGPT's meaning. The binding and the actors are not singletons |
| Policy | Not addressed | Policy is set per domain, so a reused atom needs a rule | Bind policy when the atom joins a domain, explicitly and sealed | Bind policy at composition |
| Consistency | Not addressed | Changes across atoms become consistent only eventually, which needs compensation | Atomic within an atom; coordination across atoms declared, with compensation as its own governed action | Adopt ChatGPT's split |
| The snapshot | Boundaries for people. The machine sees atoms | "Only a human-facing view" | The snapshot seals the admitted composition and its authority | ChatGPT is right. Global addressing never grants global authority |
| Reuse | Families of domains composed from atoms | Atoms reused across domains | Reuse needs policy bound per composition | Reuse is the main payoff, and policy binding is its price |
| Test case | NHC-OS | `web_mail`'s `CR_1` | `web_mail` first, then the NHC-OS newborn slice | `web_mail` and `address_book`, then NHC-OS |

The exchange produced two corrections. Claude called the snapshot "only a human-facing view."
ChatGPT clarified that a snapshot is sealed executable state that carries authority. The reconciled
view keeps that meaning. The owner's later view added what the first two missed: state and placement
each become atoms in their own right.

---

## 3. Open questions, answered

| # | Question | Answer |
|---|---|---|
| 1 | Is a State Atom a single value or a typed record? | A typed record of a declared record type (paper 03) |
| 2 | One ledger per atom? | No. One ledger per domain |
| 3 | How is a reused atom admitted? | It is copied into a subdomain and passes that domain's admission |
| 4 | Which transports are internal? | Cross-subdomain: events and declared reads. Cross-domain: published events and service contracts |
| 5 | The Platform Atom's unit of change? | Dropped |
| 6 | When does the standard change? | After slice 2 |

## 4. Next steps

The roadmap (`../doc/ROADMAP.md`, §5) holds the slices. Slice 1 builds atoms and subdomains inside a domain.

## 5. Policy and behavior

Every artifact belongs to a policy lane or a behavior lane. These lanes relate through judgment,
not cause and effect.

| | Policy | Behavior |
|---|---|---|
| Answers | What must hold? | What happens? |
| Form | Rules that are true or false: profiles, constitutions, record types, and their lifecycles | Steps that run: workflows, events, contracts, capabilities, ingress, and egress |
| Time | Timeless. It never runs and causes nothing | Occurs in time: runs, events, and transitions |
| Change | Rare. Each change re-judges everything that claims it | Frequent. It never changes the policy it claims |
| Sealing | First | After the policy it claims |

**Policy defines a space, and behavior moves within it.** Policy states what is allowed. It defines
record types, their states, transitions, and the rules that every request and artifact must meet.
Behavior is the set of moves that a system makes. Each workflow takes lifecycle-declared
transitions, and each step meets the rules in its constitution. Construction checks that every move
stays within the allowed space and refuses moves outside it.

**Two relations, never confused:**
- **Policy judges behavior.** Behavior claims one policy, and construction judges it against that
  policy alone.
- **Domain policy narrows platform policy.** A domain's space lies inside its platform's space and
  never extends beyond it. Narrowing relates two policies, never policy to behavior.

**Cause and effect lives inside behavior.** A command starts a workflow, the workflow announces an
event, and the event starts the next workflow. Policy stands outside that chain: it decides which
chains are admissible, and takes no part in any run.

**A test for any artifact: remove it, and see what changes.**
- When the system does less, the artifact was behavior.
- When fewer refusals allow the system to do more, the artifact was policy.

A building code and a building design relate the same way, as do a type system and a program.

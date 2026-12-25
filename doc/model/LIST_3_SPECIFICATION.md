# List 3 — Canonical Specification

This document says what one specification holds, when it is closed, and how it grows from a
requirement to a sealed release. It then says how a release builds on the one before it, and how
releases compose into a federation. It is layer 3 of the model. List 1 names what a specification
can declare, and list 2 gives the rules it must meet.

**The central choice.** A release is finite, whole and sealed. It holds every declaration it needs, it
says what it rests on, and nobody changes it afterwards. A person fills every gap before the seal,
and no machine fills one.

## Knowledge map

```mermaid
flowchart LR
    subgraph people["People decide"]
        BP["Business problem"]
        DC["Confirmed decisions"]
    end
    subgraph machine["Machines work out and judge"]
        GD["Generated declarations"]
        PR["Proposal"]
        CO{"Construction"}
    end
    subgraph release["One release"]
        P1["Policy part"]
        P2["Behavior part"]
        P3["Binding part"]
    end
    PV["Predecessor release"]
    PF["Platform release"]
    MF["Manifest version"]
    OT["Other members' releases"]

    BP -- "answered as" --> DC
    DC -- "determine" --> GD
    GD -- "listed in" --> PR
    PR --> CO
    CO -- "gap or conflict: back to a person" --> DC
    CO -- "seals" --> P1
    P1 -- "judges" --> P2
    P2 -- "tied down by" --> P3
    P1 -- "builds on" --> PV
    P1 -- "narrows" --> PF
    MF -- "pins" --> P3
    MF -- "pins" --> OT
```

## 1. Terms

| Term | Meaning |
|---|---|
| **Specification** | A finite set of declarations and the relations between them |
| **Part** | The sealed policy, behavior or binding declarations of one governed unit |
| **Release** | The complete set of parts for one approved state of a governed unit |
| **Composition** | The releases one manifest version pins, with the crossings it permits |
| **Canonical form** | The one agreed way to write a declaration, so equal content gives equal bytes |
| **Predecessor** | The release a new release replaces |
| **Closed** | Every required decision has a stated basis, and every applicable check passes |
| **Local copy** | A record type that holds facts another domain owns |

## 2. What a release holds

| Content | Why it is there |
|---|---|
| Every declaration of the unit, in its three parts | They are the specification |
| The bytes of each component its bindings name | A run needs nothing from outside |
| The identity of its platform release, its predecessor and its profile | A reader sees what it rests on |
| Derived parts, such as an index or an execution plan | They save work. Each is worked out from the declarations alone |
| A description of itself: its content, its digests and its claims | A stranger can check it |

**A release leaves out what decides nothing.** Requirements documents, prose, file names and folder
paths stay outside. So do records, evidence and secrets.

**A declaration has two layers.** The **envelope** says which kind it is, who answers for it and where
it came from. The **body** says what it declares. The kind definition fixes the body's fields.

**Identity comes from meaning.**

- Each declaration states its own name. The name stays when the meaning changes.
- The digest of its kind and body says which meaning it has now.
- The digest of the whole declaration says which sealed form it is. A new origin or a new accountable
  authority changes this digest and leaves the meaning as it was.
- A release's identity covers every part and its own description. Changing any part changes it.
- A reference inside a release uses the name alone. A reference from outside also names the release.

## 3. When a release is closed

A release is **closed** when all six statements hold.

| Statement | Rules in list 2 |
|---|---|
| Every declaration has a known kind, and its fields and relations fit that kind | `closed_vocabulary`, `typed_value`, `typed_relation`, `whole_aggregate` |
| Every reference reaches one declaration, here or in a release this one pins | `resolved_reference` |
| Every required decision has an owner and a stated basis | `one_source`, `declared_authority`, `no_invention` |
| Every structural rule holds | All of Section 9 of list 2 |
| Every rule about runs names its mechanism, its assumptions and, where it relies on one, its proof | `one_source`, `proof_premises_hold` |
| Everything a run needs is inside | `complete_release` |

**A closed release can still be the wrong one.** Closure shows that nothing is missing or in
conflict. Only a person can say that the decisions are the right ones.

**The checker sends three kinds of problem back.**

| Problem | Example | Who resolves it |
|---|---|---|
| **Gap** | No policy says who may open a wallet after acceptance | The designer decides |
| **Conflict** | Two rules cannot both hold | The owner of each rule |
| **Ambiguity** | A name reaches two declarations | The designer names one |

## 4. From a requirement to a release

| Step | Who acts | Result |
|---|---|---|
| 1. State the problem | The owner | What the unit is for, and what it must achieve |
| 2. Decide | The designer, asked by a worker | A confirmed answer to each question, with its reason |
| 3. Generate | A machine | The declarations that follow from the answers |
| 4. Realize | A developer | A component for each contract that needs one |
| 5. Propose | A named principal | A list of exactly what changes |
| 6. Judge | Construction | Each rule's verdict |
| 7. Accept | The owner | A recorded acceptance |
| 8. Seal | Construction | The release |

**Each step takes the current specification and explicit decisions, and nothing else.** Write $M_i$
for the specification after step $i$, $x_i$ for the decisions taken there, and $f_i$ for the step's
rule:

$$
M_{i+1} = f_i(M_i, x_i)
$$

The same inputs then always give the same release. Any worker who records the same answers gets the
same declarations.

**Every declaration leads back to a decision.** A reader can follow each generated field to the answer
that caused it. A field that leads nowhere is an invention, and construction refuses it.

**A problem found late goes back to step 2.** Nobody mends a generated declaration by hand, because
the next generation would lose the change.

## 5. The order of parts

**Construction seals policy first, then behavior, then binding.** Each part is judged by what is
already sealed.

| Part | Judged by | Holds |
|---|---|---|
| Policy | The platform's policy | What must hold |
| Behavior | The unit's own sealed policy | What the unit does |
| Binding | The sealed policy and behavior | Who may start it, what realizes it, and what proves it |

The order keeps one proposal from carrying both a rule and the thing that rule judges. A federation has
a policy part alone.

**Only a complete release runs.** Anyone may inspect a release that lacks a part. The runtime refuses
it.

**A federation accepts complete releases alone.** Its manifest pins each member by the identity of its
last part, which covers the parts before it.

## 6. Building on a release

**Each release names its predecessor.** The releases of one unit form one chain. The first release of a
domain builds on its platform's release. The first release of a platform builds on nothing, and
meets every rule all the same.

**A proposal lists only what changes, and construction judges the whole result.** An unchanged
declaration may stop holding when something it relies on changes. A proposal says for each entry
whether it adds, amends or removes.

**Canonical forms decide what changed.** Construction compares the two releases and works out the list.
A new layout or a reworded comment changes nothing. The body's digest shows a change of meaning, and the
whole declaration's digest also shows a change of origin or authority.

**A change keeps faith with everything that depends on it.** Construction compares each change with its
dependents.

| Changed | Safe for its dependents | Unsafe |
|---|---|---|
| **Record type** | Add an optional field with its value when empty. Add a state or a transition | Remove or retype a field in use. Add a rule that stored records break |
| **Service contract** | Accept a new optional input | Add a required input. Remove a reply. Add a reply the caller has no route for |
| **Event** | Carry another optional value | Remove or retype a carried value. Change what the fact means |
| **Component contract** | Add an outcome that its workflow already routes | Change an outcome's meaning |
| **Rule** | Narrow it, when every declaration it judges still passes | Loosen it without the authority that stated it |

**A contract that several members answer has dependents on both sides:** the members that call, and the
members that answer.

**An unsafe change has three ways forward.**

1. Its dependents change in the same release.
2. It takes a new name, and the old and the new stand side by side until the last dependent moves.
3. For stored records, the change carries a migration that brings every record to the new form.

**A change inside one unit takes the first way or the third.** A change that crosses members takes the
second, because each member releases on its own.

**Each attempt at a run stays under the release it started on.** The platform lets open attempts finish,
or stops them, before the new release takes over. A stopped attempt changed no record, and the run tries
again under the new release. The new release also judges each request, event or deadline that waited
across the change, before it starts anything.

**A platform's new release reaches a domain through the domain's own change.** The domain builds on the
new platform release, and construction judges all of the domain against it.

## 7. What a profile decides

A profile chooses among what the vocabulary and the rules leave open. Each choice needs something
that meets it. A choice nothing meets is a claim without support, and construction refuses it.

| Choice in a platform profile | Met by |
|---|---|
| Facilities, and the domains it requires or rules out | Construction, when it judges the release |
| Call forms, and how each resolves | Construction, for every step |
| Outcomes and result classes | Construction, for every contract and egress |
| Protocols, reach and result classes at the edge | The boundary |
| Forms of names | Construction |
| How long evidence stays | The evidence store |
| What a checker trusts | Acceptance, and the evidence store |
| What happens when a change stops halfway | Recovery |
| Who may read, and whether reads are recorded | The inspector, with the readers and disclosure views |
| Who may propose a change | Construction |
| How long a request stays valid at most | The boundary, which refuses a later one |
| Methods of identification, and the facts each one proves | The boundary, with each domain's identifications |
| Conformance claims | Construction, which checks what each claim requires |
| Which derived parts a release carries | Construction, when it seals |

A profile states *what*. The kinds in the last column state *how*. So a profile holds no mechanism, and
no mechanism makes a policy choice.

## 8. Composing releases

**A federation composes releases by pinning them.** One manifest version names one release per member
and every crossing between them. It copies no member's declarations. A member's new release
changes nothing in the federation until a new manifest version pins it.

**A composition is closed when all six statements hold.**

| Statement | Rule in list 2 |
|---|---|
| Every member's release is complete and accepted | `pinned_members` |
| Every member accepts the federation in its own policy | `accepted_membership` |
| Every crossing has its publication, its permission and its grant | `permitted_crossing` |
| Both ends of each crossing agree on the contract | `typed_relation`, `compatible_change` |
| Every duty across members has a member that answers for it | `one_source` |
| The members' rules and the federation's duties can all hold | `duties_hold_together` |

**A member depends only on what another member publishes:** its service contracts and its published
events. It never reads another member's records or names its internal declarations.

**Several members may answer one contract.** Each crossing names the member that calls, the contract and
the member that answers. A provider joins or leaves through the manifest, and the caller's release stays
as it was.

### 8.1 References to another member's records

**A reference into another domain is carried, and nobody follows it.** The owner issues an identifier
through a published event or a reply. The receiver stores it as a value and names the owner. The
receiver can hand it back to the owner in a request. Construction checks that the owner publishes an
identifier of that type. Whether the record still exists is for the owner to say.

### 8.2 Local copies

**A domain that needs another domain's facts keeps a local copy.** The copy is a record type of its own,
and its own workflow fills it from published events. The owner stays the authority for those facts.

**The copy states how far behind it may be.** That limit sits on the record type, because it describes
the copy. A workflow may demand a fresher copy for its own decision, and never a staler one. Past the
limit, the workflow treats the fact as unknown and takes a declared outcome.

### 8.3 Can the duties all hold?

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

## 9. Joining, leaving and replacing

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

## 10. Cases the specification must decide

| Case | Expected result |
|---|---|
| Two people reformat one declaration differently | Both have the same canonical form, so the release's identity stays the same |
| A proposal amends a record type, and an unlisted workflow reads a field it removes | Construction judges the whole result and refuses it, naming the workflow |
| A policy change and the behavior that needs it arrive in one part | Construction refuses. The policy seals first |
| A provider adds a required input to a service contract | Construction refuses the next manifest under `compatible_change`. The provider publishes a second contract beside the first |
| A deadline is waiting when a new release drops its path | The current release has no such path, so nothing starts. The record says why |
| A profile promises evidence for ten years, and the evidence store keeps one | Construction refuses the release under `profile_decides` |
| A workflow relies on a local copy that is past its limit | The workflow takes its declared outcome for an unknown fact, under `fresh_copy` |
| One member must erase, and a law binds it to keep the same record | A conflict. Construction refuses the manifest unless one duty names the other as an exception |
| A decision is reworded, and the declaration generated from it keeps the same body | The declaration's origin changed, and its meaning did not. Nothing that depends on it has to change |
| Two federations order one member to erase and to keep the same field | The member's own construction finds the conflict and refuses its release, unless one duty names the other as an exception |
| A second provider joins, and an insurer already asks the first under a shared contract | A new manifest version lists the second provider. The insurer's release stays as it was |
| A provider leaves while a patient's records must stay available | The closing version names who keeps the records and who may read them, or construction refuses it |

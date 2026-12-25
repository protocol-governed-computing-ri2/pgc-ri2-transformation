# List 5 — Canonical Binding

This document says how the names in a specification connect to real things: a caller to a real person,
a step to working code, and a claim to the records that prove it. It then says who may see what,
and what a release takes on trust. It is layer 5 of the model. List 1 names what a specification
can declare, list 2 gives the rules, list 3 says what a release holds, and list 4 says what
happens when it runs.

**The central choice.** A binding connects one name to one real thing, and says why anyone should
believe the connection. It adds no meaning. Whatever nobody can prove, the release names, together
with the person who decided to trust it.

## Knowledge map

```mermaid
flowchart LR
    subgraph names["Names in the specification"]
        AC["Actor"]
        PA["Start path"]
        CO["Transform, side effect<br/>or door"]
        CL["Claim"]
    end
    subgraph bindings["Bindings"]
        ID["Identification"]
        GS["Grant"]
        RB["Realization binding"]
        EO["Evidence obligation"]
    end
    subgraph real["Real things"]
        PR["A person or a system"]
        CP["A component, by digest,<br/>and a place"]
        RE["Records,<br/>seen through a view"]
    end
    subgraph basis["Why believe it"]
        PF["Proof of identity"]
        OW["The owner's decision"]
        CK["A check, or a trust decision"]
        VE["A list of paths, a proof<br/>or a review"]
    end
    TR["What the release<br/>takes on trust"]

    AC --- ID --> PR
    PA --- GS --> AC
    CO --- RB --> CP
    CL --- EO --> RE
    ID -. "believed by" .-> PF
    GS -. "believed by" .-> OW
    RB -. "believed by" .-> CK
    EO -. "believed by" .-> VE
    PF & CK & VE -. "ends in" .-> TR

    classDef bind fill:#D3EEF0,stroke:#1F6F78,color:#0E3A3F
    classDef plain fill:#FFFFFF,stroke:#6B6B6B,color:#2B2B2B
    classDef trust fill:#FAF0D4,stroke:#946014,color:#593B09
    class ID,GS,RB,EO bind
    class AC,PA,CO,CL,PR,CP,RE,PF,OW,CK,VE plain
    class TR trust
```

## 1. Terms

| Term | Meaning |
|---|---|
| **Binding** | A declaration that connects a name in the specification to a real thing |
| **Basis** | What makes a binding worth believing |
| **Trust decision** | A person's recorded decision to rely on something nobody has proved |
| **Principal** | Who acts: one person or one system. Nobody shares one |
| **Actor** | The specification's name for a kind of caller: a person, a role or a member |
| **Role holding** | The fact that a principal holds a role in one domain, from one moment to another |
| **Fitness** | What a component must show before a binding may name it |
| **Verifier** | A party that checks a claim through the records it may see |
| **Protected value** | A value that only named parties may learn. The fact that a record exists can be one |
| **Disclosure** | A rule that lets a named party learn a protected value |

## 2. What every binding declares

| Part | Holds |
|---|---|
| **Name** | What it binds: an actor, a start path, a transform, a side effect, a door or a claim |
| **Real thing** | What stands behind the name: a principal, the callers a path admits, a component or the records that prove a claim |
| **Basis** | The proof, the check, the owner's decision or the trust decision behind the connection |
| **Limits** | Where and how long the connection holds |

**Each binding answers its own question, and none answers for another.** Take one notice that Contacts
asks Mail to send.

| Question | Binding | Answer | It does not show |
|---|---|---|---|
| Who asks? | Identification | Contacts, known by its key | That Contacts may ask |
| May it ask? | Grant | Yes, for a person it registered | That the notice went out |
| What does the work? | Realization binding | The mail component, by digest, with a passing check | That this run reached it |
| What proves it? | Evidence obligation | The mail server's receipt, seen through the reply | That the person read the notice |

**Each binding changes on its own.** A new component leaves every grant as it was. Construction then
checks everything that relied on the old connection.

| Changed | Construction checks again |
|---|---|
| Identification | Every grant that admits its actors, and every separation of roles |
| Grant | Its path, its actors, its condition and the facts it needs |
| Realization binding | The contract, the duties of the old component, the cost and each claim about the step |
| Evidence obligation | Its records, its verifier's view and the privacy test |

**A binding seals last, so it can change alone.** The policy and behavior parts of the release keep
their identities.

## 3. Who acts

### 3.1 Four things kept apart

| Thing | Example | Where it lives |
|---|---|---|
| **Principal** | Gomer | Outside the specification. The domain keeps a reference to them |
| **Actor** | Contacts administrator, a role | A declaration of the domain |
| **Role holding** | Gomer holds that role since Monday | State the platform keeps, with a record of each change |
| **Tool** | A browser | Nowhere. It carries the request and has no standing |

**A run names up to three parties:** who acted, for whom, and through which member. A member that acts
for a person names that person by the reference the person's own domain gave.

**Acting for another person rests on a record.** A guardian acts for a child because a guardianship
record says so. The same kind of record covers an adult under guardianship and a dead person's estate.
Identification only proves who the guardian is. The constitution names the link type that gives this
standing, and each grant says whether it accepts a representative.

**An emergency needs nobody to act for the person.** When a patient is unconscious, the clinician acts
under their own role, on the emergency path of Section 4.1.

**Every start, every read of the governance and every proposal names its principal.** The platform
identifies all three in the same way.

**Each domain gives a principal its own reference.** Two domains cannot link one person by comparing
their references. Evidence names a principal by this reference, never by name or address.

### 3.2 What the platform knows about a caller

| Method | The facts it proves | What it takes on trust |
|---|---|---|
| **Declared name** | None. The caller states a name | The caller's word |
| **Verified credential**, a mailed link | The caller controls the address | That only the right person opens it |
| **Verified credential**, a key | The caller holds the key | That only the right party can use it |
| **Verified credential**, an identity card | The caller is one real person, with one principal | That nobody lends the card |
| **Sign-in through a member** | The facts the other member proved | That member's method, and the link to it |

**Each identification states three things about its method:**

- which facts it proves;
- how long one identification lasts, and what ends it;
- what it takes on trust.

**A grant names the facts it needs.** The constitution sets them, because they depend on the harm a wrong
caller could do. Construction refuses a grant when no identification of its actors proves them all. At
a start, the platform refuses a caller about whom one of them is missing.

**No order ranks the methods.** A mailed link proves control of an address, and one person may have two.
An identity card proves one person, and no address. A grant that needs both facts names both.

**A sign-in through a member proves no more than that member proved.** The receiving domain counts a fact
when three things hold: the member's method proves it, the platform knows the member by its own
credential, and the domain's trust decision covers that fact.

### 3.3 Roles

**A principal holds a role for a time.** The owner's office assigns and revokes each role, or delegates
that decision to a named role. Each change leaves a record, and the next start or commit sees it.

**The platform looks up a holding when a run starts, and again when it commits.** A role that ends in
between ends the authority to commit.

### 3.4 Keeping hands apart

Three separations stop one person from deciding too much.

| Separation | Rules out | The platform reads |
|---|---|---|
| **By role** | One principal holding two named roles together | The role holdings |
| **By subject** | A principal deciding about themselves, or about a person they represent | The record's field that names the person, and the record that names their representative |
| **By earlier step** | One principal taking two named steps on one record | The record's field that names who took the first step |

The constitution states each separation.

**A separation by role looks at one moment.** One person can give up a role, take the other and
finish the job alone. Where that matters, the constitution separates by earlier step, because the
record remembers.

**A separation holds between principals, and people may hold more than one.** Someone with two email
addresses can be two principals. A constitution that must separate people asks for an identification
that proves one principal per person.

**A separation by subject compares two principals in one domain's terms.** An insurer's clerk may also be
a covered person. The insurer knows the clerk by its own reference, and the covered person by the
registry's. It asks the registry whether the two are one person, or its constitution states the gap.

**The design must say whether people may act on their own record.** Take a grant that lets a role act on
records about people, such as an administrator who approves an identity check. Its holder may one day
meet their own record. Construction finds each such grant, because the record type names the field that
holds the person. It reports a gap until the constitution says yes or no. The answer also covers anyone
the holder represents: a child's guardian cannot decide the child's identity check.

## 4. Who may start

**Only a grant lets a run start.** Knowing the caller, reaching the platform and holding the right
component each leave that question open.

| Trigger | Who stands behind the start | The grant names |
|---|---|---|
| **Command** | The principal who asks, as a person or in a role | The admitted people and roles, the facts it needs, the condition |
| **Service request** | The calling member, and the person it acts for, if any | The member and the contract |
| **Event** | The receiving domain's owner, by a standing decision | The source and its event |
| **Reply** | The receiving domain's owner, by a standing decision | The contract and the reply outcome |
| **Deadline** | The receiving domain's owner, by a standing decision | The record type and the state |

**A member calls by service request, never by command.** The manifest then judges every start that crosses
members.

**A person's permission ends with their own run.** A doctor's command may announce an event, and the
event may start a run in another domain. That run acts under its own domain's grant. The records name
the doctor as the cause, and the doctor's permission does not travel with the event.

**The platform settles all authority before it says anything about the record.** It asks in this order:

1. Who is the caller, and which facts about them are proved?
2. Does a grant admit this caller on this path, and does its condition hold?
3. Does the record the request names allow this caller: as its owner, for its owner or by role?
4. Does a separation or a missing consent stand in the way?
5. Does the trigger concern the record now? This is the guard.

A no at steps 1 to 4 is a refused start. For an event, a reply or a deadline, the source takes the
caller's place, and step 3 falls away. Some records are found only while the run works. The run then
asks questions 3 and 4 at that step, before it uses the record, and ends declined on a no.

**A caller learns only what they may.** A caller without authority over a record gets the same answer as
for a record that does not exist. The execution record keeps the full reason.

**A reason explains a grant and decides nothing.** The platform reads the grant's condition. When the
reason and the condition disagree, the owner corrects one of them.

### 4.1 Consent

A grant says who may start a workflow. **Consent** says whether the person concerned allows a use of
facts about them.

- **Consent is a record.** The person creates it through a workflow, and can withdraw it the same way.
- **Policy gives consent its force.** The constitution says which uses need consent. Those workflows
  check it before the use.
- **Consent only narrows.** It starts nothing, and it permits nothing that policy rules out.
- **Consent uses the words of a duty.** It names the subject, the action, the parties, the time and the
  exceptions. A machine can then compare consents with the duties of list 3.
- **No answer means no.** A missing consent, or a copy past its limit, stops the use.
- **A withdrawal reaches runs that have yet to commit.** The commit check reads the consent again. In
  another domain, the withdrawal arrives within the freshness limit of that domain's copy. A use that
  already committed stands, and erasing its results is a separate duty.

One domain may own all consents, and other domains then keep local copies.

**An emergency has a path of its own.** A doctor may need a record that the patient never agreed to
share. The workflow then has an emergency path, with its own actors and its own grant. The constitution
names the exception to consent, and states a duty to review each use by a deadline.

### 4.2 How fast each permission can end

| What ends | How it ends | Takes effect |
|---|---|---|
| A session | The person signs out, or its time runs out | At once |
| A role holding | The owner's office revokes it | At the next start or commit |
| A consent | The person withdraws it | At the next start or commit, and within the limit of each copy |
| A grant or a component | A new release | When the release takes over |
| Any workflow or component, in an emergency | The operator stops it | At once |

**An operator's stop only narrows.** The operator can stop a workflow or a component at once. A stop
starts nothing, widens nothing and replaces nothing. When the operator lifts it, the release applies
again as it was. The platform records who stopped what, and why.
A request to a stopped workflow fails and may be tried again. Its deliveries wait, so no fact is lost.

## 5. What does the work

### 5.1 Fitness

A component is fit when it meets its contract and every duty that goes with it.

| Duty | How a component shows it | What stays open |
|---|---|---|
| Returns only the contract's outcomes and outputs | Cases, and the platform refuses any other result | Whether an allowed answer is the right one |
| A transform touches nothing outside | Structure: it imports pure doors alone | Nothing |
| A transform gives the same answer for the same inputs | Structure: it can reach no clock and no random source | Nothing |
| Keeps nothing from one run to the next | Structure: each run starts it afresh | Nothing |
| Stays within its cost | Measurement, and the platform stops it at the limit | The cost of unusual inputs |
| Repeats an outside change safely | Cases in which the answer is lost | How the real outside system behaves |

**Structure beats testing.** A component that has no way to reach the network needs no test to show that
it stays away. An implementation should show each duty by structure where it can. "Nothing" in the last
column assumes that the platform runs components as it promises. Section 8 lists that assumption.

### 5.2 The basis of a realization binding

Each binding names one of two bases.

| Basis | Says |
|---|---|
| **A passing check** | Which check ran, on which component and which contract, and the record it left |
| **A trust decision** | Who decided, under which authority, what it covers, what they looked at and when to look again |

**Construction checks that the binding names a basis for every duty.** It never opens the check record,
because evidence decides nothing. The record serves two readers: the person who accepts the binding,
and any verifier who runs the check again. When the record does not match the binding, the claim of
fitness is violated, and the authority that accepted the binding answers.

### 5.3 Choosing among several components

A profile may allow several components for one contract, such as one for each kind of processor. The
choice rests on declared facts about the place, and never on the content of the request. A choice that
depended on the content would be a business decision, and such decisions belong to workflows. Every
candidate gives the same outcome for the same inputs, and the execution record names the one that ran.

### 5.4 Where a component runs

**A place changes no result.** Moving a component to another machine leaves every outcome as it was.

**A place outside the platform's environment is an outside system.** Sending a protected value there
discloses it, so the constitution must permit the disclosure. The environment profile names who runs
the environment itself, and the release trusts them.

### 5.5 People and AI models

**A person acts through a command.** Each decision a person makes has its own grant and its own record,
and no component stands in for the person.

**An AI model whose answers vary is a component that gives advice.** The platform records its answer
before anything uses it. A check then judges the answer, and only the check's outcome picks a route.

## 6. What proves it

An evidence obligation names its subject, its claim, the observations each verifier needs, where those
stay available, what follows when proof is missing, and its basis. The basis says why the observations
settle the claim: a complete list of paths, a proof or a review. This section says which claims need
an obligation, who may check one and how a machine tells whether it can work.

### 6.1 Which claims need one

| Claim | Stated by |
|---|---|
| Every run and every refused start followed the release, under a named grant | The platform, once for all domains |
| Every determination, governed read, change of a role and act of the operator followed the rules in force | The platform, once for all domains |
| Every outside change ended as its outcome says | The domain that caused it |
| Every duty with a time limit was met | The authority that states the duty |
| Any other fact a second party relies on | The domain that makes the claim |

**A claim says only what its records can settle.** A receipt from the mail server settles "the server
accepted it". Nothing the platform holds settles "the person read it", so the platform makes no such
claim.

### 6.2 Verifiers

| Verifier | Sees through |
|---|---|
| The caller | The egress |
| Another member | A reply or a published event |
| The person concerned | A workflow that shows them their own records |
| The operator or an auditor | A disclosure view |
| A stranger | The sealed release, and the records someone hands over |

**Three kinds of support differ in strength.**

| Support | The verifier | Rests on |
|---|---|---|
| **Worked out again** | Repeats the decision from the release and the recorded inputs | The verifier's own machine |
| **Observed** | Reads what the platform recorded at the time | The platform's records, and what protects them |
| **Vouched for** | Accepts another party's word | That party |

**A claim is as strong as its weakest necessary support.** The obligation states the strength of each
observation. A party's word about its own work counts as vouched for, and so does an outside system's
receipt.

### 6.3 Can the claim be settled?

A verifier can settle claim $c$ when histories that look the same to them always give the same answer.
Write $O_v(h)$ for what verifier $v$ sees of history $h$:

$$
O_v(h) = O_v(h') \;\Rightarrow\; c(h) = c(h')
$$

**For a claim about one run's path, construction can test this.** A workflow's steps run forward only, so
its paths are finite. Construction lists the paths and groups those that look alike to the verifier. A
group that holds both a yes and a no shows that the claim cannot be settled. Take the notice again,
with the claim "the address lookup got no answer". The table shows four of its paths.

| Path the run took | The caller sees | The operator sees | Is the claim true? |
|---|---|---|---|
| Contacts gave the address, and the server accepted | `notice_sent` | Both steps' outcomes | No |
| Contacts refused | `no_address` | `refused` | No |
| Contacts found no pending notice | `no_address` | `not_pending` | No |
| Contacts never answered | `no_address` | `no_reply` | Yes |

The caller sees `no_address` for a yes and for two noes, so the caller cannot settle this claim. The
operator can. The designer names the operator as verifier, narrows the claim, or gives the caller a
finer answer that policy permits. Sometimes a value tells two paths apart where the outcome does not.
The obligation then names that value among its observations.

**A claim across several runs needs an argument.** Its paths combine without limit, so its obligation
rests on a proof, or on a review as Section 7.4 says.

### 6.4 Claims across members

**Each member proves its own part.** The federation's constitution names the claim, the members it binds
and the verifier. Each member reports through a reply or a published event, and binds its own records
to that report.

**The domain that starts a duty joins the reports.** It already knows the person, so it learns nothing new
about who they are. It gives each member a request identity of its own, and two members cannot match
theirs. It counts one report for each bound member. A missing report leaves the claim open, and the
party the duty names answers for it.

**For a duty about a person, each member answers "settled" and nothing more.** The member did its part,
had nothing to do, or kept something under an exception the duty names. The same answer covers all
three, so nobody learns which members know the person. A member that must keep something by law tells
the person directly. The member's own records show what it did, and an auditor reads them through that
member's disclosure view.

### 6.5 How long proof lasts

**Evidence outlives the facts it speaks about.** The platform keeps the record of
a decision as long as its profile promises. The record holds digests and references, so erasing a
person's facts leaves it valid. When the domain also erases the link between the person and their
reference, the record still proves that a decision was made, and names nobody.

## 7. Who may see what

### 7.1 Protected values

**The record type says which of its fields are protected,** and gives each protected field one or
more classes, such as contact details and health. Rules, duties, consents and disclosures all use these
classes. An input takes the classes of the field it fills. An input that fills no field states its own.

**The fact that a record exists can be protected too.** Being a patient of a clinic can be the secret,
with every field empty. The record type then says so, and any outcome that reveals the record needs a
disclosure. "This address is already registered" is such an outcome.

**Protection follows the value.** Whatever a run works out from a protected value is protected too: a
total, a yes or no, and even the outcome that the value picked. Construction can follow each value,
because every step names where its inputs come from.

**Only a disclosure ends the protection.** The constitution states each one: the class or the outcome,
who may learn it, and why. The party that learns it is an actor, a reader or an outside system. A
disclosure may release the value itself, or only a coarser result, such as "over 18" in place of a
birth date. One disclosure can cover a whole class, such as "people may see facts about themselves".

**Reading the governance and reading the business are two permissions.** An operator may read every
declaration, and every execution record through the view given to them. A protected business field
needs a disclosure that names the operator. The same holds for each record type on its own, so
permission to read orders gives no permission to read wallets.

### 7.2 Every place a value can rest

A protected value stays protected wherever the platform puts it.

| Place | What it may hold |
|---|---|
| Business records | The value. Only disclosed readers reach it |
| Events | Open values and references. A protected value needs a disclosure to each receiver, and an erasable field stays out |
| Execution records | The path, references and digests. A protected outcome needs a disclosure to each reader |
| Queued requests, kept answers and effect notes | What the work needs, until the work is settled and any repeat is void |
| Local copies in other domains | What a disclosure permits, under the owner's duties |
| The debug log | Nothing protected |
| Backups | The value, until the backup's stated end |

**A digest hides only what nobody can guess.** Anyone can hash every phone number and compare. For a
value from a small set, the platform uses a digest made with a secret key.

### 7.3 Does anything leak?

A protected input $x$ stays hidden from verifier $v$ when changing it changes nothing they see. Write
$h \sim_x h'$ when two histories share the same public facts and permitted disclosures, and differ only
in $x$ and what follows from it:

$$
h \sim_x h' \;\Rightarrow\; O_v(h) = O_v(h')
$$

**One table answers both questions.** Section 6.3 groups the paths that look alike to a verifier. The same
groups show leaks: when a protected value picks between two paths, both must fall in one group, unless
a disclosure lets the verifier tell them apart. In the notice example, the caller cannot tell the three
reasons for `no_address` apart. That hides why the address is missing, and still reveals that no
address was given. Policy must permit the second fact.

**A verifier can also learn from the side.** The path table leaves these channels open.

| Channel | Example |
|---|---|
| **Count** | The number of notices shows how many people were refused |
| **Timing** | A lookup that finds nothing answers faster |
| **Size and order** | A longer reply shows a longer list |
| **Absence** | A missing monthly report shows that something happened |
| **Linking** | One reference that appears in two reports joins them |

**Policy decides each channel for each protected class.** It closes the channel, makes it coarser or
accepts it with a reason. A channel nobody decided is a gap.

**Privacy is itself a claim.** For each protected class the domain claims: "nobody learns this except
through a disclosure". That claim has an evidence obligation like any other, with a proof or a review
as its basis.

### 7.4 Who reviews what no machine can show

Some claims have neither a proof nor a complete list of paths. A **review** then stands in as the
obligation's basis, and it is a trust decision.

| Part | Requirement |
|---|---|
| **Reviewer** | A role the constitution names. The reviewer did not write the design |
| **Method** | The path table, the flow of each protected value and the list of channels |
| **Result** | What holds, what stays open, and why that is acceptable |
| **Reach** | The declarations it looked at. A change to any of them ends the review |

**Construction checks that the obligation names a current review.** It leaves the review's content to
people: the reviewer advises, and the owner accepts. An obligation seals with the binding part, after
the behavior it judges, so a review can name the exact declarations it read. A proof replaces
the review once one exists.

## 8. What a release takes on trust

Every chain of reasons ends in something nobody proves. A release says where each chain ends.

| Taken on trust | Named in |
|---|---|
| Only the right person can use a key or an address | The identification |
| A member identified its own people properly | The identification, with that member |
| An outside system's answer is true | The outside system's declaration |
| A component is fit where no check shows it | The realization binding |
| The clock is close enough and never runs back | The environment profile |
| Whoever runs the machines keeps them private | The environment profile |
| The machine behaves as the model says | The platform's realization bindings, with their tests |
| Construction and the proof checkers do their work | The platform profile, which pins each by digest |
| A review was careful | The evidence obligation that rests on it |

**Each entry is a trust decision.** It says who decided, under which authority, what it covers and when
to look again. Construction refuses a declaration that leaves out a trust decision its kind requires.

**A machine collects this list from the declarations.** A stranger who reads it knows exactly what they
must believe before the rest follows.

## 9. Who decides what

| Question | Decided by |
|---|---|
| Which methods of identification exist, and the facts each one proves | The platform's boundary |
| Which method an actor uses | The domain, among those |
| Which facts about a caller a start needs | The constitution |
| Who may act for another person | The constitution. A record shows who does |
| Who may start a workflow | The grant set, within policy |
| Who holds a role | The owner's office |
| Which hands stay apart | The constitution |
| Which uses need consent | The constitution. The person gives or withdraws it |
| Which component does the work, and where | The realization binding |
| Which claims need proof, and who may check them | The authority that requires the claim |
| Which fields are protected, and whether a record's existence is | The record type |
| Who may learn a protected value | The constitution |
| What the release takes on trust | The authority that accepts each binding or profile |
| Whether to stop something at once | The operator |

An implementation chooses its own sign-in screens, keys, component format and storage. It must give the
same guarantees.

## 10. Cases the bindings must decide

| Case | Expected result |
|---|---|
| A grant needs a proved address, and its actor only declares a name | Construction refuses the release under `known_well_enough` |
| A grant needs one principal per person, and its actor signs in by a mailed link | Construction refuses it under the same rule. A mailed link proves an address |
| A guardian opens their child's record | The guardianship record gives them standing, and the grant accepts a representative |
| An administrator opens the identity check about themselves | Refused start, under `acts_kept_apart`. Another administrator decides |
| A role may act on records about people, and nothing says whether that includes the holder's own | Construction reports the gap |
| One person takes two separated roles under two email addresses | The platform sees two principals. A constitution that must separate people asks for one principal per person |
| Someone gives up one role, takes the other and finishes the job alone | The separation by earlier step stops them, because the record names who acted first |
| A caller names another person's order, then an order that does not exist | The same answer both times |
| A new component sends a second mail when an answer is lost, and the old one did not | It fails that check, so its binding has no basis for that duty. Construction refuses it under `same_duties_after_replacement` |
| The check record named by a binding describes another component | A verifier finds it. The authority that accepted the binding answers |
| An AI model would sort one request differently on a second try | After a commit, a repeat returns the first outcome. Before one, a new attempt asks again, and a check judges the new answer |
| That AI model runs at another company, and the request holds a health fact | Construction refuses the release under `disclosed_by_rule`, unless the constitution permits the disclosure |
| A patient withdraws consent while a run is open | The commit check finds it, and the new attempt stops before the use |
| Two members compare the requests they got about one forgotten person | Each request has its own identity, so nothing matches |
| A member never knew the person it is asked to forget | It answers "settled", like every other member |
| A doctor opens a record in an emergency, without consent | The emergency path admits it under the named exception, and a review falls due |
| The debug log would show an address | Construction refuses the release under `disclosed_by_rule` |
| A caller asks why no address was found | The caller cannot settle it. The operator can |
| A person is forgotten, and later someone asks whether a decision about them followed the rules | The record settles it and names nobody |
| The operator finds a faulty component on a Sunday | The operator stops it. A new release replaces it |
| An obligation counts a mail server's receipt as the platform's own observation | Construction refuses it under `named_trust`, because the receipt is the mail server's word |

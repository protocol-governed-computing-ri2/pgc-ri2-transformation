# Design 3e — Evidence, Privacy and Trust

This document says why anyone should believe what a system claims, and who may learn what. It covers
consent, the fitness of a component, the claims a system makes and who may check each one, protected
values and the trust a release takes. Designs 3a to 3d say how a run works, and this one says what a run
owes to the people it concerns.

**The model leads here, and RI-2 follows in steps.** Section 8 says which parts RI-2 builds today.

## 1. Consent

A grant says who may start a workflow. **Consent** says whether the person concerned allows a use of
facts about them.

- **Consent is a record.** The person creates it through a workflow, and can withdraw it the same way.
- **Policy gives consent its force.** The constitution says which uses need consent. Those workflows
  check it before the use.
- **Consent only narrows.** It starts nothing, and it permits nothing that policy rules out.
- **Consent uses the words of a duty.** It names the subject, the action, the parties, the time and the
  exceptions. A machine can then compare consents with the duties of design 2a §7.6.
- **No answer means no.** A missing consent, or a copy past its limit, stops the use.
- **A withdrawal reaches runs that have yet to commit.** The commit check reads the consent again. In
  another domain, the withdrawal arrives within the freshness limit of that domain's copy. A use that
  already committed stands, and erasing its results is a separate duty.

One domain may own all consents, and other domains then keep local copies.

**An emergency has a path of its own.** A doctor may need a record that the patient never agreed to
share. The workflow then has an emergency path, with its own actors and its own grant. The constitution
names the exception to consent, and states a duty to review each use by a deadline.

## 2. How fast each permission can end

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

## 3. Fitness: why a component is trusted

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
column assumes that the platform runs components as it promises. Section 7 lists that assumption.

### 3.1 The basis of a realization binding

Each binding names one of two bases.

| Basis | Says |
|---|---|
| **A passing check** | Which check ran, on which component and which contract, and the record it left |
| **A trust decision** | Who decided, under which authority, what it covers, what they looked at and when to look again |

**Construction checks that the binding names a basis for every duty.** It never opens the check record,
because evidence decides nothing. The record serves two readers: the person who accepts the binding,
and any verifier who runs the check again. When the record does not match the binding, the claim of
fitness is violated, and the authority that accepted the binding answers.

### 3.2 Choosing among several components

A profile may allow several components for one contract, such as one for each kind of processor. The
choice rests on declared facts about the place, and never on the content of the request. A choice that
depended on the content would be a business decision, and such decisions belong to workflows. Every
candidate gives the same outcome for the same inputs, and the execution record names the one that ran.

### 3.3 Where a component runs

**A place changes no result.** Moving a component to another machine leaves every outcome as it was.

**A place outside the platform's environment is an outside system.** Sending a protected value there
discloses it, so the constitution must permit the disclosure. The environment profile names who runs
the environment itself, and the release trusts them.

### 3.4 People and AI models

**A person acts through a command.** Each decision a person makes has its own grant and its own record,
and no component stands in for the person.

**An AI model whose answers vary is a component that gives advice.** The platform records its answer
before anything uses it. A check then judges the answer, and only the check's outcome picks a route.

## 4. Claims, and what proves them

An evidence obligation names its subject, its claim, the observations each verifier needs, where those
stay available, what follows when proof is missing, and its basis. The basis says why the observations
settle the claim: a complete list of paths, a proof or a review. This section says which claims need
an obligation, who may check one and how a machine tells whether it can work.

### 4.1 Which claims need one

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

### 4.2 Verifiers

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

### 4.3 Can the claim be settled?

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
rests on a proof, or on a review as Section 6 says.

### 4.4 Claims across members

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

### 4.5 How long proof lasts

**Evidence outlives the facts it speaks about.** The platform keeps the record of
a decision as long as its profile promises. The record holds digests and references, so erasing a
person's facts leaves it valid. When the domain also erases the link between the person and their
reference, the record still proves that a decision was made, and names nobody.

## 5. Who may see what

### 5.1 Protected values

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

### 5.2 Every place a value can rest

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

### 5.3 Does anything leak?

A protected input $x$ stays hidden from verifier $v$ when changing it changes nothing they see. Write
$h \sim_x h'$ when two histories share the same public facts and permitted disclosures, and differ only
in $x$ and what follows from it:

$$
h \sim_x h' \;\Rightarrow\; O_v(h) = O_v(h')
$$

**One table answers both questions.** Section 4.3 groups the paths that look alike to a verifier. The same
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

## 6. Who reviews what no machine can show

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

## 7. What a release takes on trust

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

## 8. What RI-2 builds today

| Part | RI-2 |
|---|---|
| The basis of each realization, identification and outside system | Built. Construction refuses a binding with none (D170, D173) |
| Protected classes, and disclosures to the actors a workflow serves | Built. Construction follows each protected field to every actor a step shows it to, and each outcome that reveals a value in use (D182, D183) |
| Following a protected value into logs, queues and kept answers | Waits (R4) |
| Consent, and the emergency path | Waits for a consent domain |
| Evidence obligations | The kind has a definition. No domain states one yet, and the runtime records the same facts for every run (R35) |
| Reviews, and the table of side channels | Wait for the first obligation that needs one |
| The operator's stop | Waits (R8) |

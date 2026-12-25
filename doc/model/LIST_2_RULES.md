# List 2 — Canonical Rules

This document says what a rule is, who may state one, when it is checked and what happens when it
fails. It then lists two families of rules: those every specification obeys, and those the machines
obey. It is layer 2 of the model. Layer 1, the vocabulary, says what a specification can declare.
Layer 2 says which specifications are acceptable, and what makes that judgment worth trusting.
Appendix A maps design 1a's invariants onto these rules, Appendix B maps RI-2's coherence laws, and
Appendix C maps every requirement of the standard that RI-2 restates.

**The central choice.** Each requirement has one accountable source and as many checks as it needs.
A later rule can only narrow what an earlier rule allows. When no rule settles a question, the
checker reports the gap, and a person decides.

## Knowledge map

```mermaid
flowchart LR
    subgraph sources["Who states rules"]
        ST["Standard"]
        PL["Platform"]
        DO["Domain"]
        FE["Federation"]
    end
    RQ["Requirement"]
    subgraph checks["Its checks, one or more"]
        Q1["Structural<br/>judges the specification"]
        Q2["Step<br/>judges each step"]
        Q3["Obligation<br/>judges a stretch of history"]
        Q4["Comparison<br/>judges two or more histories"]
    end
    subgraph stages["When a check runs"]
        CO["Construction"]
        AC["Acceptance and readiness"]
        RU["Run: start, step, commit"]
        RE["Review"]
    end
    subgraph verdicts["Verdict"]
        HO["Holds"]
        VI["Violated"]
        NA["Does not apply"]
        UN["Unknown"]
    end

    ST -- "narrowed by" --> PL
    PL -- "narrowed by" --> DO
    ST -- "states" --> RQ
    PL -- "states" --> RQ
    DO -- "states" --> RQ
    FE -- "states duties across members" --> RQ
    RQ --> Q1 & Q2 & Q3 & Q4
    Q1 --> CO & AC
    Q2 --> RU
    Q3 --> RU & RE
    Q4 --> RE
    Q4 -. "supported by" .-> Q1
    stages --> verdicts
```

## 1. Terms

| Term | Meaning |
|---|---|
| **Requirement** | What must hold, stated once by an accountable source, with a permanent name |
| **Rule** | A requirement together with all its checks |
| **Check** | One test of a requirement: what it judges, when it runs and what it relies on |
| **Condition** | A check written in the condition language, so a machine evaluates it as data |
| **Verdict** | What one check concludes about one subject |
| **Finding** | A violated check, with its rule, its subject and the field at fault |
| **Gap** | A requirement, or part of one, that no check covers yet |

## 2. What a rule declares

| Part | Holds |
|---|---|
| **Requirement** | Its name, its statement, its source and the reason for it |
| **Scope** | The kinds, declarations or duties it governs, and when it applies |
| **Checks** | One or more, as below |
| **Gaps** | Each part no check covers, with who will catch a violation meanwhile |

Each check declares six things.

| Part | Holds |
|---|---|
| **Question** | Structural, step, obligation or comparison (Section 3) |
| **Stage** | When it runs (Section 5) |
| **Subject** | What it judges: a declaration, an aggregate, a call, a history or a set of histories |
| **Test** | A condition, or a named procedure of the machine that runs it |
| **Assumptions** | What the check takes as true, such as "the clock never runs backwards" |
| **On failure** | What the checker refuses, or which declared outcome or recovery follows |

**A rule also states how anyone knows its check works.** A planted defect that the checker refuses
shows that a check catches a violation. It cannot show that a violation is impossible. A claim that
something can never happen needs an argument from structure, a comparison or a second derivation.

**Code holds no rules.** A rule lives in a declaration, and code evaluates it. The machine's own
procedures, such as recomputing a digest, are the only exception. A requirement still names each one.

## 3. Four questions

The question a check answers sets what it needs and when it can be settled.

| Question | Judges | Settled when | Example |
|---|---|---|---|
| **Structural** | The specification | Before any run. A sealed specification is finite, so the check always ends | Each atomic workflow has one ingress |
| **Step** | One step of one run | At that step | Only the owner of a transition stages it |
| **Obligation** | A stretch of history | When the required outcome arrives, or the deadline passes | A pending notice ends as sent, failed or uncertain by its deadline |
| **Comparison** | Two or more histories | By analysis. One run can never settle it | Evidence never reveals a private input |

**Construction prepares for every question.** It settles the structural checks. For the other three,
it checks that the specification declares how the rule is enforced: the mechanism, the assumptions
and the evidence.

**An obligation needs a time limit, or a stated reason to have none.** Without one, nobody can ever
say it was broken. The rule names the clock, the start, the outcomes that end it and what follows
when time runs out.

**A comparison rests on structural rules, and the rule records the step between them.** "Evidence
records hold digests, never values" is structural. It supports "evidence reveals no private input"
only while nobody can guess the value from its digest. The rule states that assumption.

**One requirement may need several questions.** Take "at most one live order for a unit".

| Check | Question | Stage |
|---|---|---|
| The order's record type names the states in which an order holds its unit. Every live state is among them, and a new order starts in one | Structural | Construction |
| No transition leads from a state that gave the unit up to one that holds it | Structural | Construction |
| Two orders for one unit cannot both commit | Step | Commit |

### 3.1 Where checks are not enough: proof obligations

A machine can check every structural rule, because a release is finite. Two other questions have no
such check.

- **Do the checks together guarantee the requirement?** Runs can commit in more orders than anyone can
  test.
- **Does what one verifier sees stay the same across histories?** No single run shows it.

A **proof obligation** closes that distance. The rule that needs one declares it.

| Part | Holds |
|---|---|
| **Claim** | What the proof shows, in the terms of the model |
| **Model** | The description of runs, operations and records it reasons about, at a pinned version |
| **Premises** | Everything it takes as true, each with the rule or test that establishes it |
| **Proof** | The argument itself, in a form a machine can check |
| **Checker** | The small program that checks it, at a pinned version |
| **Left open** | What the claim leaves out, such as timing or exhausted resources |

**One proof serves every release that meets its premises.** Domains share the same kinds and the same
state operations, so the proof speaks about those. Construction then checks the premises in each
release, which is a structural check. A changed model, vocabulary or state operation needs the proof
again.

**A proof speaks about the model, and tests connect the model to the machine.** The premise "the runtime
commits as the model says" rests on tests, on the runtime's own structure or on a proof of its code. A
rule never hides that premise.

**A search can stand in while a proof is missing.** A tool that tries every history up to a size finds
many mistakes, and says nothing about larger ones. The rule then records the size it reached as a gap.

**A review can stand in where no search fits.** A reviewer the constitution names, who did not write the
design, compares what each verifier can see and records what stays open. The review ends when a
declaration it read changes.

**Some comparisons need no proof.** A workflow's steps run forward only, so construction can list the
paths of one run and compare what a verifier sees of each. That settles a claim about one run's path.

These rules need a proof. Checks alone support the others.

| Rule | What the proof must show |
|---|---|
| `invariants_hold` | Each subdomain condition survives every order in which runs can commit |
| `changes_stay_home` | No chain of calls changes a record outside the caller's subdomain |
| `one_transaction`, `guard_rechecked` | Every set of runs that commits gives the result of some one-at-a-time order |
| `retry_once`, `safe_outside_effect`, `outside_change_accounted` | No order of failure and retry gives a second effect, or hides an uncertain one |
| `delivery_settles`, `order_per_record` | No order of failure and delivery loses an event, applies it twice or swaps two events about one record |
| `claim_can_be_settled`, for claims across several runs | Any two histories that look the same to the verifier give the claim the same answer |
| `protected_input_hidden` | Histories that differ only in a protected input look the same to the verifier |

**The first proof covers uniqueness, under `invariants_hold`.** It shows two facts about every history of
runs that overlap and commit in any order. At most one live record holds a value, and a value nobody
holds can be taken again. The proof covers every record type, with any number of records, values and
runs. A machine checked it. It rests on seven premises.

| Premise | Established by |
|---|---|
| A new record starts in a state that holds its value | Construction, from the record type |
| Every state the rule calls live holds the value | Construction, from the record type |
| No transition leads from a state that gave the value up to one that holds it | Construction, from the record type |
| A commit takes only a declared transition | `declared_transition` |
| A commit finds the record in the state the run read | `one_transaction` |
| A commit finds no other record that holds the value | Tests of the platform's state operations |
| A record that leaves its holding states, or takes another value, frees the old one | Tests of the platform's state operations |

A planted defect removed each of five premises in turn: the second, the third and the last three. Each
time, a search found a broken history. **Left open:** a condition that joins several records needs a
proof of its own.

**A search stands in for the proof about outside changes.** It covers one request with two outside
changes, three attempts, refused commits and lost answers. It found no change that was made twice or
hidden. Longer runs stay open.

**The proof of `protected_input_hidden` comes next,** because it matters most to a person.

**No proof shows that a rule says what people meant.** A person accepts the requirement.

## 4. Who states a rule, and where

| Source | States rules about | Place |
|---|---|---|
| **Standard** | Every specification, and every machine | The shape of a kind goes in its kind definition. Every other rule goes in the platform constitution that restates it |
| **Platform** | Every unit on that platform | A platform constitution |
| **Domain** | Its own declarations and runs | Its constitution |
| **Federation** | Duties that cross its members | Its constitution |

**Four tests place a rule.** Take the first that fits.

1. **Does it describe the shape of one kind?** Put it in the kind definition: a field, a count, a
   relation.
2. **Does it describe one state atom?** Declare it on that record type or link type: uniqueness, the
   owner field, the lifecycle.
3. **Does it join several declarations, or judge a request?** Put it in the constitution of the unit
   that owns them all. Scope it to one subdomain when it concerns that subdomain alone.
4. **Does it bind several members?** Put it in the federation's constitution.

**Each requirement has one source.** Another document may restate it for a reader, and then names
the source. A restatement adds no force.

**A trigger can fail for two reasons, and each has its own place.**

| Question | Place | When it is false |
|---|---|---|
| Does this trigger concern this record now? | The guard on the ingress path | The trigger does not apply. Nothing starts, and nothing went wrong |
| May this source start this workflow? | The grant, with its condition in the constitution | The platform refuses the start and records the refusal |

A person who lacks the role is refused. A payment event for an order already shipped does not apply.
The platform tests the grant first, so a refused caller learns nothing about the record.

## 5. When a check runs

| Stage | The check reads | It can settle |
|---|---|---|
| **Construction** | The proposal, its baseline and its pinned rules | Structural rules |
| **Acceptance** | One sealed release | That the seal is whole, and that its composition still passes |
| **Readiness** | A deployment | That record types, components, permissions and recovery are in place |
| **Start** | The trigger, the caller, the guard and the grant | Whether a run may begin |
| **Step** | One call, with the records it reads | Whether that call is allowed |
| **Commit** | Everything the run read and staged | Whether the changes may commit together |
| **Recovery** | Open attempts after a failure | What happens to unfinished work |
| **Review** | Evidence, through a verifier's view | Obligations, and claims about past runs |

**Each check runs at the earliest stage that can settle it.** A structural rule left to a run lets a
broken release through. A tool may check a rule earlier still, while a person writes the
requirement. That check is a convenience, and construction checks the rule again.

**A check runs again whenever something it read may have changed.** A run tests a guard when it
starts and tests it again at commit, because another run may have changed the record in between.

## 6. How rules combine

**Every applicable rule must hold.** No rule outranks another, and no permission cancels a refusal.
One violated check refuses the whole subject.

**A later source can only narrow.** The standard comes first, then the platform, then the domain.
Every specification the domain's rules accept, the platform's rules accept too. This holds over the
vocabulary they share. A domain also adds names of its own, so construction tests narrowing in two
steps:

1. It sets the domain's own names aside. What remains must pass the platform's rules.
2. It checks that every platform declaration the domain refers to is unchanged.

**Three sets nest.** What policy requires lies inside what the unit specifies, and that lies inside
what policy permits. The constitution lists both by name. A permission alone requires nothing. Silence
permits nothing.

**A federation adds duties and leaves its members' rules in place.** It cannot loosen a member's
rule, and a member joins only by accepting the federation's rules. When a federation's duty and a
member's rule cannot both hold, construction refuses the composition. A duty to erase and a legal
hold on the same record are such a pair, unless the duty names the hold as an exception.

**A conflict goes to a person.** The checker names the rules that conflict and picks no winner.

## 7. Verdicts

| Verdict | Means | What follows |
|---|---|---|
| **Holds** | The check ran, and the subject passed | The work continues |
| **Violated** | The check ran, and the subject failed | The checker refuses the subject and records a finding |
| **Does not apply** | The rule's scope leaves this subject out | The work continues. The record says why |
| **Unknown** | The check could not settle it, because proof is missing, late or in conflict | The rule's declared consequence applies |

- **Unknown never counts as holds.** At construction, unknown refuses. During a run, it ends in a
  declared uncertain outcome. After a commit, the claim stays open and the outcome stands.
- **A fault never counts as a verdict.** A condition that meets a missing field or runs out of steps
  stops the check, and the checker reports the fault.
- **A refusal changes nothing it judged.** A refused proposal seals nothing, and a refused start
  changes no record. Each one leaves a record of the refusal.
- **Every finding names its rule.** The reader learns which requirement failed, on which declaration
  and at which field.
- **The record lists every rule that was in force,** with its verdict. A reader can then tell a rule
  that held from a rule nobody checked.

## 8. The language of conditions

An implementation may choose its own condition language. The language must give four guarantees.

1. **Every evaluation ends,** within a declared number of steps.
2. **The same inputs give the same verdict,** on any machine.
3. **A condition reads only declared inputs.** It reads no clock, no file and no network. A rule
   about time reads a time the platform recorded.
4. **Its meaning is pinned.** A release names the version of the language that judges it.

## 9. The rules on a specification

These rules hold for every specification, on any platform. Each has a permanent name. The last column
gives the stages of its checks. A step, obligation or comparison rule is also checked at
construction, which confirms that the specification declares how the rule is enforced.

### 9.1 Shape

| Rule | Requirement | Question | Checked at |
|---|---|---|---|
| `closed_vocabulary` | Every declaration uses a kind the vocabulary lists, and only the fields that kind defines | Structural | Construction |
| `declared_identity` | Each declaration states its own identity and kind, and no two share an identity. File names, folder paths and order decide nothing | Structural | Construction |
| `typed_value` | Every field holds a value of its declared type. A reference names the type it refers to | Structural | Construction |
| `typed_relation` | Every relation reaches its declared target kind, in its declared count, in both directions | Structural | Construction |
| `resolved_reference` | Every reference resolves to one declaration in the release, its baseline or its pinned composition | Structural | Construction |
| `whole_aggregate` | Every aggregate holds exactly its declared members | Structural | Construction |
| `admitted_category` | Every track holds only the categories it admits, and every relation obeys its category | Structural | Construction |
| `one_meaning` | A term has one meaning within its subdomain | Structural | Construction |

### 9.2 Governance

| Rule | Requirement | Question | Checked at |
|---|---|---|---|
| `one_source` | Each requirement has one accountable source and a complete set of checks, or a declared gap | Structural | Construction |
| `proof_premises_hold` | Every premise of a proof the release relies on holds in that release | Structural | Construction |
| `checks_can_refuse` | Each check is shown to refuse a planted violation | Structural | Construction |
| `profile_decides` | A profile decides every item its claims need, and claims only what the platform can enforce | Structural | Construction |
| `declared_authority` | Every authority and every governing relation comes from a declared act, over a stated set of subjects | Structural | Construction |
| `both_ends_agree` | A governed declaration names the rules it answers to, and those rules cover it | Structural | Construction |
| `only_rules_govern` | Authority comes from normative declarations alone. A name, a contract, a component or a piece of evidence confers none | Structural | Construction |
| `child_narrows_parent` | A child keeps every constraint of its parent and leaves the parent's declarations unchanged | Structural | Construction |
| `behavior_within_policy` | A unit specifies every capability its constitution requires, and none that its constitution leaves out | Structural | Construction |
| `authority_on_its_road` | Each authority decides only within its jurisdiction. It delegates only what it holds, and stays answerable for it | Structural | Construction |
| `no_invention` | The checker reports every missing or ambiguous decision and supplies no default | Structural | Construction |
| `whole_seal` | A release identifies every part it seals, and anyone can recompute its identity from those parts | Structural | Acceptance |
| `complete_release` | A release runs only when it has all its parts and holds everything a run needs | Structural | Construction, acceptance |

### 9.3 Ownership

| Rule | Requirement | Question | Checked at |
|---|---|---|---|
| `one_workflow_per_capability` | Each business capability a domain specifies belongs to one atomic workflow | Structural | Construction |
| `one_subdomain` | Each record type, link type and atomic workflow belongs to one subdomain of its own domain | Structural | Construction |
| `one_owner_per_transition` | Each transition belongs to one atomic workflow, in the state atom's own subdomain | Structural | Construction |
| `changes_stay_home` | A workflow changes only its own subdomain's records, and a link type joins only its own subdomain's record types | Structural, step | Construction, step |

### 9.4 State

| Rule | Requirement | Question | Checked at |
|---|---|---|---|
| `stable_identity` | Each record keeps one identity, and no later change alters it | Structural, step | Construction, step |
| `live_lifecycle` | A record can reach every declared state, and can leave every state that is not final | Structural | Construction |
| `declared_transition` | Every change of state is a declared transition | Structural, step | Construction, step |
| `state_operations_only` | Only the platform's state operations change records | Structural, step | Construction, step |
| `erasable_fields` | A workflow erases only fields its record type lets it erase, and no record needs an erased field | Structural | Construction |
| `invariants_hold` | Every uniqueness rule and every subdomain condition over records holds after each commit | Structural, step | Construction, commit |

### 9.5 Behavior

| Rule | Requirement | Question | Checked at |
|---|---|---|---|
| `resolved_step` | Each step resolves to one operation, in a call form the profile admits | Structural | Construction |
| `closed_contract` | A contract lists all its inputs, outputs and outcomes, and a result outside that list is refused | Structural, step | Construction, step |
| `declared_effects` | Every effect passes through a declared side effect, and a transform causes none | Structural, step | Construction, step |
| `captured_input` | The platform records a value that could differ on a second run before anything uses it, and such a value never picks a route by itself | Structural, step | Construction, step |
| `check_has_rules` | At least one condition of the constitution is scoped to each check step | Structural | Construction |
| `inputs_serve_decision` | A workflow takes only the inputs its decision uses, and an optional input states its value when empty | Structural | Construction |
| `named_key` | A workflow that changes an existing record names that record in its key | Structural | Construction |
| `declared_reads` | A workflow reads only the state atoms it declares | Structural, step | Construction, step |
| `fresh_copy` | A decision uses a local copy of another domain's facts only within the copy's stated limit | Structural, step | Construction, step |
| `routed_outcome` | Every outcome reaches the caller through a declared result. A step leads to it, or the platform gives it, and no step leads back to an earlier one | Structural | Construction |
| `one_transaction` | A run's changes, outcome and event commit together, inside one subdomain, as if runs took turns | Structural, step | Construction, commit |
| `retry_once` | A repeated request finds the first committed outcome and changes nothing more. After the time the request names, the platform refuses it | Step, obligation | Start, recovery |
| `safe_outside_effect` | After a change to an outside system may have happened, the platform reconciles it, retries it safely or ends in an uncertain outcome | Step, obligation | Step, recovery |
| `outside_change_accounted` | Every outside change a request caused reaches a committed outcome that names it, or stays an open item that the domain owner's office answers for. A workflow whose decision can change between attempts declares an outcome for a change that no longer fits | Structural, obligation | Construction, recovery, review |

### 9.6 Interaction

| Rule | Requirement | Question | Checked at |
|---|---|---|---|
| `declared_interaction` | All communication between subdomains and between members uses a declared interaction. One member reaches another only by a service request, a reply or a published event | Structural, step | Construction, step |
| `one_operation_name` | Each operation a caller can name resolves to one ingress, before any request arrives | Structural | Construction |
| `path_has_grant` | Each start path pairs with one grant of the same name, source and conditions | Structural | Construction |
| `path_fills_inputs` | Each path fills every required input from what its trigger carries | Structural | Construction |
| `event_after_commit` | Only a committed run announces its event | Step | Commit |
| `lasting_event_fields` | An event carries only declared fields of records its run changed, names its subject among them, and carries no erasable field | Structural | Construction |
| `coherent_wait` | A join or a deadline waits in a state the record can reach and leave, for a declared time | Structural | Construction |
| `no_lost_arrival` | For each state in which a trigger can find its record, final states included, its path takes it, a later path starts the workflow, a workflow keeps the fact, or the design says why the fact no longer matters. A reply counts only for the latest request | Structural | Construction |
| `circles_pause` | Every circle of automatic starts passes through a deadline or a person | Structural | Construction |
| `guard_rechecked` | A guard still holds when the run commits | Step | Commit |
| `interaction_decides_nothing` | Guards and grants only test. Every choice of a change sits in an atomic workflow | Structural | Construction |

### 9.7 Authority to start

| Rule | Requirement | Question | Checked at |
|---|---|---|---|
| `start_needs_grant` | A run starts only through a matching grant, whether a person or a trigger starts it | Structural, step | Construction, start |
| `grant_within_policy` | Each grant stays within its domain's policy, and its condition is one the constitution states | Structural | Construction |
| `identification_within_boundary` | Each identification a domain chooses is one its platform's boundary supports | Structural | Construction |
| `owner_checked` | A workflow that acts on an owned record checks that the caller owns it, represents its owner or holds a role that allows it | Structural, step | Construction, start, step |
| `known_well_enough` | The platform has proved every fact about a caller that the grant needs | Structural, step | Construction, start |
| `roles_kept_apart` | No principal holds two roles the constitution separates | Step | When a role is assigned, start |
| `acts_kept_apart` | The constitution says whether a role holder may act on a record about themselves or a person they represent, and which steps on one record need two principals. The platform refuses what it rules out | Structural, step | Construction, start, step |
| `consent_checked` | A use that the constitution ties to consent goes ahead only while the person's consent holds, or under an exception the constitution names. A missing, withdrawn or outdated consent stops it | Structural, step | Construction, start, step, commit |

### 9.8 Realization

| Rule | Requirement | Question | Checked at |
|---|---|---|---|
| `realization_meets_contract` | Each realization meets its contract, and the authorization, effect, recovery and evidence duties that apply | Structural, step | Construction, step |
| `one_effective_realization` | Each required call has one effective realization | Structural, step | Construction, step |
| `stated_fitness` | Each realization binding states its cost and its basis of fitness for every duty, and the basis shows what the binding claims | Structural | Construction, review |
| `same_duties_after_replacement` | A replacement component meets every duty of the one it replaces | Structural | Construction |
| `named_trust` | Each declaration that relies on something unproved names it, and names who decided to trust it | Structural | Construction |

### 9.9 Evidence and privacy

| Rule | Requirement | Question | Checked at |
|---|---|---|---|
| `every_decision_recorded` | Every determination, run, refused start, governed read, role change and act of the operator leaves a record | Structural, step | Construction, every later stage |
| `listed_evidence_fields` | An evidence record holds only the fields the evidence content rule lists | Structural, step | Construction, step |
| `disclosed_by_rule` | A protected value, and anything worked out from it, reaches a party only through a disclosure the constitution permits | Structural, step | Construction, step |
| `claim_can_be_settled` | What a verifier may see tells apart the cases its claim needs, and missing proof has a declared consequence | Comparison | Construction, review |
| `protected_input_hidden` | Changing only a protected input changes nothing a verifier sees, apart from permitted disclosures | Comparison | Construction, review |

### 9.10 Federation

| Rule | Requirement | Question | Checked at |
|---|---|---|---|
| `pinned_members` | Each manifest pins one sealed release per member, and builds on the manifest version before it | Structural | Construction |
| `accepted_membership` | Each member's profile accepts the federation | Structural | Construction |
| `compatible_change` | A change keeps everything its dependents use, moves them in the same release, or takes a new name | Structural | Construction |
| `governed_exit` | A member leaves only when the manifest answers for each authority, record, duty, proof and identifier it held | Structural | Construction |
| `permitted_crossing` | Each crossing has a published contract or event, the manifest's permission and the receiver's grant | Structural, step | Construction, start |
| `duties_hold_together` | A member's rules and the duties of every federation it accepts can all hold at once | Structural | Construction |
| `duty_discharged` | Each bound member reports the outcome it owes in time, or the duty stays open with a named party who answers for it | Obligation | Review |

## 10. The rules on the machines

A specification can meet every rule of Section 9 and still be judged, sealed or run by a machine that
misbehaves. These rules bind construction, the runtime, the inspector and the process of change. No
specification can break them, so construction never checks one against a proposal. The builder of the
machine shows that it holds.

| Shown by | Means |
|---|---|
| **Refusal** | A planted violation is refused |
| **Structure** | The machine has no way to do otherwise |
| **Comparison** | Two runs, two orders or two machines give the same result |
| **Rebuild** | Someone else works the result out again from the same inputs |
| **Proof** | A machine-checked argument over a model, with its premises named (Section 3.1) |

### 10.1 Judging

| Rule | Requirement | Shown by |
|---|---|---|
| `every_rule_runs` | The machine first settles which rules apply, then runs every one of them, before the effect they govern | Comparison, refusal |
| `refusal_dominates` | Every applicable rule must hold, in any order, and one refusal decides | Comparison |
| `refusal_is_total` | A refused subject leaves nothing half done, and nothing can set a refusal aside | Refusal |
| `refusal_explains_itself` | A refusal names what was refused, the rule, the place and the authority. It stays distinct from a business outcome and from a rule set nobody could establish | Refusal |
| `silence_refuses` | Where the declarations give no answer, the machine refuses. It never guesses, defaults or continues | Refusal |
| `checking_changes_nothing` | Evaluating a rule changes no governed state | Structure |
| `same_inputs_same_result` | The same declarations, state and request give the same result, on any conforming machine | Comparison |

### 10.2 Constructing and sealing

| Rule | Requirement | Shown by |
|---|---|---|
| `construction_only_judges` | Construction decides without running anything. It adds no meaning and repairs nothing | Structure |
| `nothing_by_discovery` | Construction reads only what the proposal lists and the rules it pins | Structure, refusal |
| `policy_from_outside` | No proposal carries the policy that judges it | Refusal |
| `traceable_origin` | Every derived or produced element names what it came from, and keeps that origin | Rebuild |
| `sealed_never_changes` | Nothing modifies a sealed release. A change makes a successor | Structure |
| `genesis_exempts_nothing` | A platform's first release meets every rule a later one meets | Refusal |

### 10.3 Running

| Rule | Requirement | Shown by |
|---|---|---|
| `accepted_before_use` | The runtime accepts a release whole, or refuses it whole, before it runs anything | Refusal |
| `runs_only_the_seal` | Every step, route and input comes from the accepted release and the run's declared inputs | Structure |
| `runtime_holds_no_meaning` | The runtime holds no business meaning, offers no way to add any, and never works out which rules govern | Structure |
| `nothing_carried_over` | The runtime carries no hidden state from one run to the next | Structure |
| `environment_decides_nothing` | A fact about the environment changes a result only when a declaration makes it an input | Comparison |
| `arrival_changes_nothing` | How a request arrived never changes what the run does | Comparison |
| `stop_only_narrows` | An operator can stop a workflow or a component at once. A stop starts, widens and replaces nothing, and it leaves a record | Structure |
| `edge_holds_no_meaning` | The boundary translates protocols. It decides no business question, and no contract depends on a protocol | Structure |
| `delivery_settles` | Each event reaches every start path that takes it and takes effect there once. A delivery that keeps failing is parked, with a named party who answers for it | Comparison, proof |
| `order_per_record` | Events about one record reach each receiver in commit order | Comparison, proof |
| `acknowledged_is_durable` | The runtime tells a caller only what a restart cannot take back | Comparison |

### 10.4 Evidence and inspection

| Rule | Requirement | Shown by |
|---|---|---|
| `evidence_decides_nothing` | No determination reads evidence. A verifier reads it afterwards | Structure |
| `record_can_be_rechecked` | A stranger can check a record without trusting the machine that wrote it | Rebuild |
| `attestation_names_its_claim` | An attestation says who vouches, for what and for which property. It proves nothing and admits nothing | Refusal |
| `inspection_changes_nothing` | Answering a question changes nothing and runs nothing | Structure |
| `inspection_reads_the_seal` | Inspection reads sealed releases and their derived parts, through a boundary of its own | Structure |
| `declared_questions_only` | Every question a reader may ask is a declared read operation | Refusal |
| `whole_answer_or_refusal` | A read gives the whole answer or refuses. It never answers empty in place of a refusal | Refusal |
| `derived_follows_source` | A derived part, such as an index or a reading view, is worked out from its source alone. It claims no more than its source, and nobody edits it | Rebuild |

### 10.5 Changing

| Rule | Requirement | Shown by |
|---|---|---|
| `governed_change` | Every change to a declaration, rules included, goes through one governed process, against a fixed baseline | Refusal |
| `standing_is_declared` | Every proposal and every read names its principal, and a declared rule gives that principal standing | Refusal |
| `decisions_are_data` | Each decision sits in a declared field that a machine can address. Facts, beliefs and open questions stay apart | Refusal |
| `person_accepts` | A person accepts at each declared gate. Passing the checks never counts as acceptance | Structure |
| `generated_from_design` | Each generated artifact follows from the accepted design alone, and nobody edits it | Rebuild |
| `change_is_complete` | A change drops nothing, invents nothing, covers everything asked, and is complete only when its result runs | Comparison, refusal |
| `meaning_decides_change` | Canonical forms decide whether meaning changed, and a change of meaning arrives in a new release | Comparison |
| `declared_succession` | A successor names what it replaces and what that invalidates, and nothing else refers to the replaced one | Refusal |
| `history_stays` | A replaced declaration stays readable, past claims stand, and only a recorded human decision deletes | Structure |

## 11. How rules change

- **A requirement keeps its name while its meaning holds.** A change of meaning takes a new name and
  says what it replaces.
- **Each release keeps the rules that admitted it.** A changed rule judges the next release and
  leaves sealed releases as they were.
- **A changed rule judges again everything that claims it.** Construction rechecks each declaration
  that depends on it before the next release seals.
- **An incoming rule never judges its own admission.** The rules already pinned judge it.
- **Loosening a rule needs the authority that stated it.** A domain cannot loosen a platform's rule,
  and a platform cannot loosen the standard's.

## 12. Cases the rules must decide

| Case | Expected result |
|---|---|
| A domain's constitution permits an action the platform rules out | Construction refuses the release under `child_narrows_parent` |
| A release drops a workflow for a capability its policy requires | Construction refuses it under `behavior_within_policy` |
| Two events reach one receiver at once, and both guards pass | One run commits. The other fails `guard_rechecked` |
| A payment event arrives for an order already shipped | The guard says the trigger does not apply. The record shows no refusal |
| A condition reads a field the declaration lacks | The check faults, and construction does not admit the release |
| Every record holds only listed fields, and a listed count still reveals a private fact | `listed_evidence_fields` holds and `protected_input_hidden` is violated |
| A member never answers a request to forget a person | `duty_discharged` is unknown, then violated once its time limit passes. The named party answers |
| Construction meets a proposal that leaves an outcome with no route | It refuses and names the outcome. It adds no route, under `construction_only_judges` |
| Two machines judge one proposal and disagree | At least one machine breaks `same_inputs_same_result`. The release waits until its builder corrects it |
| A design lets shipping give up a unit that a shipped order must still hold | Construction refuses it under `invariants_hold`, because a live state gives up the unit |
| Two workflows start each other by event, with no deadline and no person between them | Construction refuses the release under `circles_pause` |
| A federation orders erasure, and one member's law orders the record kept | Construction refuses the composition under `duties_hold_together`, unless the duty names the exception |

## 13. Open questions

1. **Does `one_meaning` belong to a machine?** A checker can find a term defined twice. A person
   judges whether two definitions differ.

## Appendix A. Design 1a's invariants on the canonical rules

| Invariant | Rules |
|---|---|
| I-01 Parent containment | `child_narrows_parent` |
| I-02 Policy containment | `behavior_within_policy` |
| I-03 Recursive refinement | `child_narrows_parent` |
| I-04 Exclusive capability ownership | `one_workflow_per_capability` |
| I-05 Record and transition ownership | `one_subdomain`, `one_owner_per_transition` |
| I-06 Additive accounting | `one_workflow_per_capability` |
| I-07 Explicit interaction | `declared_interaction` |
| I-08 Explicit authority | `start_needs_grant` |
| I-09 Closure without invention | `no_invention`, `resolved_reference` |
| I-10 Snapshot integrity | `whole_seal`, `pinned_members` |
| I-11 One transaction per run | `one_transaction`, `changes_stay_home` |
| I-12 Exclusive change privilege | `state_operations_only` |
| I-13 Shared definitions | `child_narrows_parent`, `typed_relation` |
| I-14 Publication and recovery | `event_after_commit`, `retry_once` |
| I-15 Subsystem partition | None. Subsystems belong to the stakeholder view, which no specification declares |
| I-16 Member acceptance | `accepted_membership` |
| I-17 Inherited constraints | `child_narrows_parent` |
| I-18 Accountable source | `one_source` |
| I-19 Resolved steps | `resolved_step` |
| I-20 Binding correctness | `grant_within_policy`, `realization_meets_contract` |
| I-21 Event activation | `path_has_grant`, `start_needs_grant`, `guard_rechecked` |
| I-22 Evidence sufficiency | `claim_can_be_settled` |
| I-23 Evidence privacy | `protected_input_hidden`, `listed_evidence_fields` |
| I-24 Federation closure | `permitted_crossing`, `duties_hold_together`, `duty_discharged` |
| I-25 Declared shape | `typed_relation`, `whole_aggregate`, `closed_vocabulary` |
| I-26 Three atoms | `one_subdomain`, `whole_aggregate`, `interaction_decides_nothing` |

## Appendix B. RI-2's coherence laws on the canonical rules

| Rule | RI-2 laws |
|---|---|
| `typed_value` | S2, S8, I1 |
| `typed_relation` | S3, A1, U2 |
| `whole_aggregate` | E1 |
| `one_meaning` | M6 |
| `authority_on_its_road` | G2 |
| `one_subdomain` | M1 |
| `changes_stay_home` | M2, M3 |
| `one_owner_per_transition` | M4 |
| `stable_identity` | S1 |
| `live_lifecycle` | S4 |
| `declared_transition` | K2 |
| `erasable_fields` | P1 |
| `resolved_step` | K5 |
| `check_has_rules` | K9 |
| `inputs_serve_decision` | K1, K4 |
| `named_key` | K10 |
| `declared_reads` | M5 |
| `routed_outcome` | K3, K8 |
| `one_transaction` | K6 |
| `path_has_grant` | T3, U1 |
| `path_fills_inputs` | T1, T2, C1 |
| `lasting_event_fields` | V1, V2, V3, V4 |
| `coherent_wait` | W1, D1 |
| `start_needs_grant` | G1 |
| `grant_within_policy` | U3 |
| `owner_checked` | G3 |
| `realization_meets_contract` | K7 |
| `stated_fitness` | B1 |
| `pinned_members` | F1, F2, F5 |
| `accepted_membership` | F6 |
| `permitted_crossing` | F3, F4 |

Two laws are conventions of RI-2, and another implementation may choose differently: N1, by which
names mirror the references they rest on, and O1, by which each field of a kind has a position.

RI-2 checks many of the remaining rules through its platform constitutions and its runtime. A rule
missing from this table has no coherence law of its own.

## Appendix C. The standard's requirements on the canonical rules

RI-2 restates 23 parts of the standard, with 334 requirements. Each requirement appears here once,
under the rule that carries most of its meaning. The numbers in the last column follow the part's
prefix, so `SN` 2 is SN-2.

| Part | Title | Prefix | Count | Rules, with their requirements |
|---|---|---|---:|---|
| `1b` | Semantic model | SM | 16 | `declared_transition` 1; `every_rule_runs` 2, 3; `silence_refuses` 4; `refusal_dominates` 5, 5a; `checking_changes_nothing` 6; `refusal_is_total` 7; `one_transaction` 7a; `guard_rechecked` 7b; `every_decision_recorded` 8; `governed_change` 9; `same_inputs_same_result` 10; `genesis_exempts_nothing` 11; `record_can_be_rechecked` 12; `standing_is_declared` 13 |
| `1c` | Architectural invariants | AI | 18 | `runs_only_the_seal` 1, 11; `declared_authority` 2; `construction_only_judges` 3; `every_rule_runs` 4, 5; `silence_refuses` 6; `refusal_dominates` 7; `refusal_is_total` 8; `whole_seal` 9; `accepted_before_use` 10; `nothing_by_discovery` 12; `declared_effects` 13; `every_decision_recorded` 14; `evidence_decides_nothing` 15; `record_can_be_rechecked` 16; `governed_change` 17; `standing_is_declared` 18 |
| `2a` | Governance standard | GS | 9 | `declared_authority` 1, 3, 4; `both_ends_agree` 2; `governed_change` 5, 6, 7; `refusal_dominates` 8; `only_rules_govern` 9 |
| `2b` | Governance ontology | GO | 12 | `admitted_category` 1, 3, 4, 5; `traceable_origin` 2, 9; `only_rules_govern` 6, 7, 8, 10; `declared_identity` 11; The standard's own documents 12 |
| `2c` | Machine block | MB | 15 | `declared_identity` 1, 2, 6, 7; `meaning_decides_change` 3; `closed_vocabulary` 4, 5, 8, 9, 10, 11, 12, 15; `traceable_origin` 13; The standard's own documents 14 |
| `2d` | Kind vocabulary | KV | 10 | `closed_vocabulary` 1, 2, 3, 4, 7, 10; `declared_identity` 5; `governed_change` 6; `meaning_decides_change` 8; The standard's own documents 9 |
| `2e` | Governance closure and authority | CA | 13 | `declared_authority` 1, 2, 3, 4, 6, 7, 8, 9; `authority_on_its_road` 5; `every_rule_runs` 10, 11; `refusal_explains_itself` 12; `standing_is_declared` 13 |
| `2f` | Enforcement and refusal | EN | 14 | `one_source` 1, 2, 3, 4; `checks_can_refuse` 5; `every_rule_runs` 6, 7; `refusal_explains_itself` 8, 9, 14; `refusal_is_total` 10, 11; `every_decision_recorded` 12; `evidence_decides_nothing` 13 |
| `3a` | Execution model | EX | 21 | `runs_only_the_seal` 1, 2, 3, 4, 7; `silence_refuses` 5, 14, 18; `routed_outcome` 6; `declared_transition` 8; `changes_stay_home` 9; `declared_effects` 10; `start_needs_grant` 11; `closed_contract` 12; `arrival_changes_nothing` 13; `every_decision_recorded` 15; `refusal_explains_itself` 16; `captured_input` 17; `stable_identity` 19; `typed_relation` 20; `live_lifecycle` 21 |
| `3b` | Snapshot | SN | 14 | `sealed_never_changes` 1, 12; `whole_seal` 2, 3, 5, 6, 14; `runs_only_the_seal` 4, 10; `policy_from_outside` 7; `accepted_before_use` 8, 9; `same_inputs_same_result` 11; `genesis_exempts_nothing` 13 |
| `3c` | Runtime | RT | 13 | `runtime_holds_no_meaning` 1, 11, 13; `runs_only_the_seal` 2; `accepted_before_use` 3; `sealed_never_changes` 4; `same_inputs_same_result` 5, 12; `silence_refuses` 6, 9; `declared_effects` 7; `every_decision_recorded` 8; `nothing_carried_over` 10 |
| `3d` | Capability | CP | 13 | `closed_contract` 1, 2, 3, 6; `silence_refuses` 4; `runs_only_the_seal` 5; `declared_effects` 7, 8; `realization_meets_contract` 9; `same_duties_after_replacement` 10; `only_rules_govern` 11; `captured_input` 12; `routed_outcome` 13 |
| `3e` | Evidence attestation provenance | EV | 19 | `every_decision_recorded` 1, 2, 3, 19; `evidence_decides_nothing` 4, 7; `listed_evidence_fields` 5; `same_inputs_same_result` 6; `attestation_names_its_claim` 8, 9, 11; `named_trust` 10; `traceable_origin` 12; `only_rules_govern` 13, 14; `record_can_be_rechecked` 15, 16, 17; `captured_input` 18 |
| `4a` | Governed construction | GC | 15 | `construction_only_judges` 1, 2, 7, 8; `every_rule_runs` 3, 5, 11; `nothing_by_discovery` 4; `refusal_is_total` 6; `same_inputs_same_result` 9, 10; `declared_identity` 12; `whole_seal` 13; `attestation_names_its_claim` 14; `routed_outcome` 15 |
| `4b` | Projection | PJ | 12 | `derived_follows_source` 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12 |
| `4c` | Identity and addressing | ID | 16 | `declared_identity` 1, 2, 4, 6, 7, 8, 9, 12; `meaning_decides_change` 3, 5; `resolved_reference` 10, 11, 13, 14, 16; `whole_seal` 15 |
| `4d` | Governed transformation | TR | 28 | `governed_change` 1, 15; `decisions_are_data` 2, 5, 5a, 6, 16, 25; `every_rule_runs` 3, 8; `checks_can_refuse` 3a; `refusal_explains_itself` 4; `change_is_complete` 7, 10, 11, 19, 20, 21, 22, 23; `no_invention` 9; `person_accepts` 12; `same_inputs_same_result` 13; `generated_from_design` 14, 17, 18; `genesis_exempts_nothing` 15a; `one_source` 24 |
| `4e` | Supersession | SU | 13 | `declared_succession` 1, 2, 3, 4, 5, 6, 9, 13; `history_stays` 7, 8, 10, 12; `meaning_decides_change` 11 |
| `5a` | Governed interaction boundary | IB | 16 | `edge_holds_no_meaning` 1, 3, 4, 7, 8, 9, 10; `one_operation_name` 2, 5, 11, 12; `path_fills_inputs` 6; `silence_refuses` 13; `listed_evidence_fields` 14; `governed_change` 15; `owner_checked` 16 |
| `5b` | Governed inspection | IN | 16 | `inspection_changes_nothing` 1, 2; `declared_questions_only` 3, 4, 5, 13; `whole_answer_or_refusal` 6, 8, 9, 10, 11; `inspection_reads_the_seal` 7, 14, 15; `standing_is_declared` 12, 16 |
| `6a` | Normative platform profile | NP | 12 | `child_narrows_parent` 1, 2, 3, 4, 10, 11; `profile_decides` 5, 6, 8, 12; `policy_from_outside` 7; `resolved_reference` 9 |
| `6b` | Execution environment profiles | EE | 8 | `same_inputs_same_result` 1, 6; `environment_decides_nothing` 2, 4, 5, 8; `child_narrows_parent` 3; `silence_refuses` 7 |
| `6c` | Domain profiles | DP | 11 | `child_narrows_parent` 1, 2; `declared_authority` 3, 4; `governed_change` 5, 6; `permitted_crossing` 7; `declared_interaction` 8; `closed_vocabulary` 9; `authority_on_its_road` 10; `genesis_exempts_nothing` 11 |

Three requirements bind the standard's own documents, and no system can break them. EX-11 forbids an
event to trigger execution. `start_needs_grant` reads it as "an event alone starts nothing": the
receiver's declared path and grant start the run.

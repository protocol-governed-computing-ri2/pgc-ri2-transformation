# RULE_CATEGORIES

**A domain states its behavior in rules, and every rule belongs to one of ten categories.** This catalog defines the ten. It gives each one a code, says how rules of one category combine, and says how to tell two categories apart.

People write change requests, and a worker proposes the rules from them. The owner accepts the rules. The generator reads them and builds the domain's workflows, records and roles.

## 1. The ten categories

| Code | Category | In full | The question it answers | Its moat |
|---|---|---|---|---|
| **In one workflow** | | | | |
| `RGNT` | **Grant** | Permission to start or learn | Who may ask for a workflow, or learn from it? | One workflow |
| `RTRG` | **Trigger** | Automatic start condition | What starts a run, other than a person who asks? | One workflow |
| `RGUA` | **Guard** | Precondition of a run | What must be true before a workflow acts? | One workflow |
| `RACT` | **Action** | Atomic effects | What does a workflow do once its guards hold? | One workflow, and whoever hears its event |
| `RRSP` | **Response** | Result the caller sees | What does the caller see at the end? | One workflow, and its caller |
| **Shared** | | | | |
| `RDEF` | **Definition** | Meaning of a word | What does a word mean? | Every rule that uses the word |
| `RCON` | **Constraint** | Invariant of the domain | What is always true of what we keep or say? | Every workflow that touches the thing |
| `RBAN` | **Ban** | Prohibition on acting or seeing | What may nobody do or see? | Every workflow that does the act |
| `RDTY` | **Duty** | Obligation with a deadline | What must follow, by when, and who answers if it does not? | Every workflow on its way, in other domains too |
| `RTRT` | **Trust** | Assumption we rely on | What do we rely on without proof? | Everything that rests on it |

**The moat of a rule is everything that a change of the rule could reach:** the rules and workflows that use it, those that hear their events, and other domains. The wider the moat, the more a change matters. The machine follows declared names. Where it cannot follow, as with exact words that people read, it says that the reach is unknown.

Each category has one name and one code. The words under *In full* explain the name, and only the name stands in a rule.

**The list is closed.** A rule that fits none of the ten shows a gap in this catalog, and a rule that holds two decisions is split. When one decision still seems to fit two categories after section 5, that is a gap too.

## 2. What a rule is

**A rule is the smallest decision that its owner can change by itself.** Each rule answers one of the ten questions, about one thing.

- **A rule in one workflow** stands in the change request of that workflow, a child.
- **A shared rule** stands in the parent, even when it reaches only one workflow today. It reaches each workflow by what it is about, so no list of workflows needs care.
- **A workflow may tighten a shared rule.** It may never loosen one.

**The parent states the information model first, and the other shared rules after it.** The pattern of a rule decides its block, and the build refuses a rule in the
wrong one:

| Block of the parent | Holds | Patterns |
|---|---|---|
| `### Information model` | Which values are valid | `has`, `one of`, `true when` |
|  | What we keep, and how it may change | `subdomain`, `kept`, `means` |
|  | What is always true of it | `unique`, `never changed`, `never deleted` |
| `### Shared rules` | People, cards, limits, bans, duties and trust | Every other pattern of a shared rule |

**One question decides what belongs in the model: does the domain remember it after the run?** If it does, the model holds it, even when one workflow uses it. If it
does not, the workflow holds it.

Every rule has the same lines, in this order, and leaves out the ones it does not need:

| Line | Holds |
|---|---|
| *its heading* | The permanent name of the rule |
| `category` | The full name of its category |
| *its pattern* | What the rule says, in named fields |
| `otherwise` | The exact words people see when the rule refuses. For a duty, who answers when it is missed |
| `question` | What the change request leaves open. A domain with an open question does not build |
| `because` | The reason |
| `examples` | A case and its result, best one that passes and one that fails |
| `from` | The answers in the change request that it rests on |

**The generator reads the fields, and people read the sentence.** The machine writes the sentence above each rule from its fields, so the two always agree. In the tables below, ‹fields› stand between angle marks, and a part in square brackets may be left out.

## 3. The rules of one workflow

**A child also lists what the caller gives,** under `They give`. Each entry says what it is, and what happens when it is left out. The list is no rule and has no code. A guard tests an entry by its name. An entry of spaces alone counts as left out. When we refuse text that was left out, a guard says that it must be given.

### 3.1 Grant · `RGNT`

**A grant gives one party leave to start one workflow, or to learn one fact from it.**

- **It answers:** Who may ask for a workflow, or learn from it?
- **Several together:** Any one grant that matches is enough. Nobody may do anything that no grant names. Leave to start a workflow gives no leave to learn a protected fact, and the other way round. A ban beats every grant.
- **It always gives:** A `because`: why this party may.
- **In the built domain:** `GS`, one for each start path.

| Pattern | The sentence it makes |
|---|---|
| `may` | ‹who› may ‹workflow›[ for ‹for›][ only as ‹as› at "‹at›"][ only when they signed in with its ‹signed in with›] |
| `may learn` | ‹who› may learn that another ‹another› holds the same ‹same› |
|  | ‹who› may learn the ‹what› of ‹of› |

```yaml
Who may · wallet operator:
  category: Grant
  may:
    who: the wallet operator
    workflow: open an ETH wallet
  because: enrollment opens a user's first one, and the wallet operator may open one again
```

### 3.2 Trigger · `RTRG`

**A trigger names one occurrence that starts one workflow: an event, a request from another domain, the answer to a request of our own, or a time that has passed.**

- **It answers:** What starts a run, other than a person who asks?
- **Several together:** Any one trigger starts the workflow. Each occurrence starts at most one run, so a repeat starts nothing new. The platform proves who sent a request before the trigger counts.
- **It always gives:** A `because`: why this occurrence starts the workflow.
- **In the built domain:** `TI`, one start path. A request also gets a service contract.

| Pattern | The sentence it makes |
|---|---|
| `starts when` | it starts when "‹event›" is announced |
|  | it starts when ‹member› asks for "‹request›"[, giving ‹fields›][, and we answer within ‹answer within›, while the asker ‹the asker›] |
|  | it starts when the answer to ‹service› is "‹answer›" |
|  | it starts when ‹record› has stood at "‹stage›" for ‹time› |

```yaml
On its own · user enrolled:
  category: Trigger
  starts when:
    event: user enrolled
  because: every enrolled user needs an ETH wallet, and nobody has to ask for it
```

**An event may come before its workflow can act.** The guard on the record's stage decides. The generator then works out what each other stage means: the record waits for a later event that also starts the workflow, or the event no longer matters. It writes beside the trigger what the record waits for, and stops when that event could never come.

### 3.3 Guard · `RGUA`

**A guard tests what the caller gave, or a record as it stands, before anything changes.** What it read must still hold when the run commits.

- **It answers:** What must be true before a workflow acts?
- **Several together:** All guards of a workflow must hold. When one fails, nothing changes, and the activity trail keeps the refusal. Section 6 says which reason people see.
- **It always gives:** An `otherwise`: the exact words people see when it fails.
- **In the built domain:** `GD`, a step in `ST`, or a row of the domain's constitution that a step runs.

| Pattern | The sentence it makes |
|---|---|
| `must be at` | the ‹record› must be at ‹stages› |
|  | the ‹record› must be at any stage but ‹any stage but› |
| `must be` | the ‹entry› must be ‹value› |
| `must exist` | there must be such ‹record›[, at ‹stages›] |
| `must answer` | ‹service› must answer "‹answer›", for ‹fields›. It gives ‹gives› |

```yaml
We check · active user:
  category: Guard
  must be at:
    record: user
    stages: [active]
  otherwise: "No user has this User_ID."
```

### 3.4 Action · `RACT`

**An action says what one successful run changes, announces and asks of others.**

- **It answers:** What does a workflow do once its guards hold?
- **Several together:** A workflow has one action. Its changes, its announcement and its requests commit together, or none does. What another domain does with a request happens later, in a run of its own. An outside system, such as a mail server, does its work during the run and cannot take it back. So an action that asks one changes no record, and each answer it may give has a response.
- **It always gives:** At least one effect, each on a line of its own. A run may also succeed without its action, such as forgetting somebody we never knew. Then a response says when, with `no such`.
- **What a run works out comes first.** `worked out` names a computation that a definition describes, and the ending under which the rest happens. Each other ending gets a response of its own, and the run then succeeds and announces nothing.
- **In the built domain:** `ST`, the event in `EV`, and requests in `RQ`.

| Pattern | The sentence it makes |
|---|---|
| `worked out` | ‹what› is worked out, and the rest happens only when ‹when› |
| `saved` | a new ‹record› is saved, at "‹stage›"[, with ‹fields›] |
| `moves` | the ‹record› moves to "‹stage›"[, and keeps ‹keeps›] |
|  | every ‹every› of the ‹of› moves to "‹stage›" |
| `becomes` | the ‹record›'s ‹field› becomes ‹value› |
| `erased` | the ‹record›'s ‹fields› is erased |
|  | ‹what› is erased |
| `announced` | "‹event›" is announced[, with ‹fields›] |
| `asked` | ‹service› is asked for[, with ‹fields›] |
|  | ‹who› is asked to ‹to›[, with ‹fields›] |

```yaml
Then, all or nothing:
  category: Action
  saved:
    record: wallet
    stage: open
    fields: [user, kind]
  announced:
    event: ETH wallet opened
    fields: [wallet]
```

### 3.5 Response · `RRSP`

**A response gives the words, the card or the answer that the caller gets from one workflow.**

- **It answers:** What does the caller see at the end?
- **Several together:** Exactly one main response applies to each run that somebody asks for and that succeeds. The build stops when two could apply, or none. A workflow that only an event, an answer or a time starts has no response, because nobody waits for one. A list also gives the identifier of each record beside its card. An added one joins it when its own condition holds. A card shows only what its caller may learn, and a personal list names whose records it shows.
- **It always gives:** The exact words, or the name of a card. The words of a refusal stand in the rule that refuses.
- **Words may name an entry between braces,** as in `The step budget of {step budget} was reached.` People then read what the run took.
- **In the built domain:** `TE`, and what the workflow returns.

| Pattern | The sentence it makes |
|---|---|
| `says` | they see "‹words›" |
|  | when we keep no such ‹no such›, they see "‹words›" |
|  | when ‹when›, they see "‹words›"[ and the ‹card›] |
|  | when ‹who› gives "‹answer›", ‹so›, and they see "‹words›" |
| `adds` | when ‹when›, they also see "‹words›" |
|  | when ‹who› gives "‹answer›", ‹so›, and they also see "‹words›" |
| `sees` | they see the ‹card›[ of each ‹of each›][ that belongs to ‹belonging to›][, at ‹stages›][, at any stage but ‹any stage but›][, narrowed by the ‹narrowed by› they give][, ‹order›][, and whether ‹and whether›] |
| `answers` | the answer is "‹words›"[ when ‹when›] |
|  | the answer is ‹value›[ when ‹when›] |

```yaml
They see:
  category: Response
  says:
    words: "The ETH wallet is open."
```

### 3.6 A workflow that works as another one

**Workflows that differ in one value share one text.** One child holds the rules, and each other child names that child and its own value:

```yaml
workflow: Open ETH wallet
why: Every enrolled user needs an ETH wallet, and nobody has to ask for it.

works as:
  workflow: Open USD wallet
  with: ETH
  in place of: USD
```

- **The two values change places** in every rule and every test case, and in the title. Both must be values of one word that the parent defines.
- **Each child keeps its own questions and answers.** A rule rests on the answer that stands in the same place in the child's own file, so both
  files answer each question the same number of times.
- **The machine writes out what follows.** The sentences of the rules stand above `works as`, with the child's own value.
- **A child may add a rule or a case.** One under a heading that the other child uses takes its place.
- **Only a child with rules of its own can be followed.** A change of it reaches every child that works as it does, and its file lists them.
- **`works as` is no rule and has no code.** Each rule keeps an address in each workflow, as in `web_wallet::DBWF_OPEN_ETH_WALLET#RGUA/kind`.

## 4. The shared rules

### 4.1 Definition · `RDEF`

**A definition fixes one word that rules use: a value, a verb, a card, a record with its stages, or a party and how we recognize it, or a subdomain and the records it keeps.**

- **It answers:** What does a word mean?
- **Several together:** A word has one definition. When it has exceptions, it says which one wins, and the build stops at two that could disagree. The order of the fields in a rule never matters.
- **It always gives:** The word itself. Nobody can break a definition, so its sentence says *is*, never *must*.
- **In the built domain:** The record type, the actor and its identification, and each place that uses the word. For a computation, also the contract and the shell of its component.

| Pattern | The sentence it makes |
|---|---|
| `one of` | ‹word› is one of: ‹values› |
| `true when` | ‹thing› is ‹word› when ‹condition› |
| `has` | ‹word› has ‹tests› |
| `shows` | the ‹card› shows: ‹fields› |
| `computed` | ‹word› is worked out from ‹from›. It gives ‹gives›. It ends in one of these ways: ‹ends when›. The machine cannot read how, and the cases judge it: ‹how› |
| `means` | to ‹verb› ‹record› is to bring it to "‹stage›" |
| `stands for` | ‹word› stands for one ‹record›. Each other domain gets its own, and only we can tell which ‹record› it names |
| `kept` | we keep each ‹record› under ‹under›, which we give and which never changes.[ It belongs to its ‹belongs to›.] It is at ‹stages›, and ‹final› is final. It starts at "‹starts at›"[, and may move ‹moves›] |
| `known` | ‹who› is ‹as›. We know ‹who› by ‹by›. That lasts ‹lasts› |
| `subdomain` | the ‹subdomain› subdomain keeps each ‹keeps›. It holds ‹holds› |
|  | the ‹subdomain› subdomain keeps no record. It holds ‹holds› |
| `reached` | ‹who› is ‹as›, which no domain runs. We reach it through ‹through›[, and wait at most ‹wait› for an answer] |
| `comes from` | each ‹word› comes from ‹from›, and we keep none of it |
| `reads` | ‹word› reads "‹text›", under the subject "‹subject›" |

```yaml
Kind:
  category: Definition
  one of:
    word: kind
    values: [ETH, BTC, USD]
  otherwise: "The kind is ETH, BTC or USD."
```

**A record states its own moves, before any workflow makes one.** `starts at` gives its first stage. `moves` lists, for each stage, the stages that it may go to:

```yaml
Order:
  category: Definition
  kept:
    record: order
    under: order id
    belongs to: customer
    stages: [ordered, paid, picked, shipped, cancelled]
    starts at: ordered
    moves:
      ordered: [paid, cancelled]
      paid: [picked]
      picked: [shipped]
    fields:
      unit: {is: a unit, always there: "yes"}
      customer: {is: a customer, always there: "yes"}
```

- **The model says which moves are possible. A workflow says who makes one, and when.** The build stops at a workflow that makes a move the model lacks, and at a move
  that no workflow makes.
- **A stage that no move leaves is final.** The machine works this out, and its sentence says so. A record that never moves has no `moves` line.
- **One row may speak for every other stage.** `any other stage: [forgotten]` lets a record be forgotten wherever it stands.
- **A run that changes a record and leaves its stage makes no move,** so the model does not list it.

**A definition may name something that a computation works out.** The rule says what goes in, what comes out and each way in which it can end. `how` says in plain words
what the computation does, for the owner and for whoever writes it. No machine reads `how`, and the rule's sentence says so. The test cases judge the result, so
each case that reaches the computation states every value and the ending.

```yaml
Sequence:
  category: Definition
  computed:
    word: sequence
    from: [start, step budget]
    gives:
      sequence: {is: a list of whole numbers, always there: "yes"}
      largest value: {is: a whole number, always there: except when a number is too large}
    ends when: [it reaches 1, the step budget runs out, a number is too large]
    how: it begins with the start. An even number is followed by half of it, and an odd number by 3 times it plus 1
```

**Somebody writes the computation,** in Rust. Its source stands beside the change request, in `CR_<n>_WORK_<WORD>.rs`, and the owner's approval covers it. It holds one
function, `work`, which takes each entry of `from` as a whole number and gives the ending and the values. The generator writes the shell around it. The build
stops at a computation without source, and at source without a computation.

### 4.2 Constraint · `RCON`

**A constraint limits what we keep, change, list or announce, whoever acts.**

- **It answers:** What is always true of what we keep or say?
- **Several together:** All constraints hold, always. The platform refuses a change that would break one, a list ends at its limit, and the generator stops at an announcement that would carry what it may not.
- **It always gives:** An `otherwise` when a person can meet the refusal.
- **In the built domain:** The record type, the size of a list, or a refusal in each workflow it reaches.

| Pattern | The sentence it makes |
|---|---|
| `unique` | two ‹record›s must never hold the same ‹field›[, while both are at ‹while at›] |
| `never changed` | we must never change ‹record›'s ‹field› |
| `proved first` | ‹who› must prove ‹record›'s ‹field› before we keep it |
| `list limit` | a list must never show more than ‹number› ‹record›s |
| `never announced` | an announcement must never carry ‹record›'s ‹field› |
| `never deleted` | we must never delete ‹what› |

```yaml
One user for each person:
  category: Constraint
  unique:
    record: user
    field: reference
  otherwise: "This person is already enrolled."
  because: each person holds one User_ID
```

### 4.3 Ban · `RBAN`

**A ban forbids an act or a sight to everybody, whatever role they hold.** Every domain has one `nobody may ask`. Its `otherwise` is what a stranger reads.

- **It answers:** What may nobody do or see?
- **Several together:** One ban is enough to refuse, and it beats every grant.
- **It always gives:** A `because`, and an `otherwise` when a person can try the act.
- **In the built domain:** A guard in each workflow it reaches, a field that no output holds, or two roles that the owner cannot give to one person.

| Pattern | The sentence it makes |
|---|---|
| `nobody may` | nobody may ‹acts› for ‹for› |
| `nobody may ask` | nobody may ask for ‹what› unless ‹unless› |
| `nobody may see` | nobody may see ‹record›'s ‹field› |
| `nobody may hold` | nobody may hold the roles ‹roles› together |

```yaml
Nobody opens or closes their own wallet:
  category: Ban
  nobody may:
    acts: [open a wallet, close a wallet]
    for: themselves
  otherwise: "You may not open or close a wallet of your own. Ask another wallet operator."
  because: nobody decides about their own money
```

### 4.4 Duty · `RDTY`

**A duty says that once one thing happens, a named party must make another thing happen in time.**

- **It answers:** What must follow, by when, and who answers if it does not?
- **Several together:** Each occurrence opens one duty for each party and each item, and a repeat opens no second one. A duty is met when its party has done the act for that occurrence and item. For another domain, its answer says so. It is over when what it is about has gone. A missed deadline breaks the duty, and it stays owed.
- **It always gives:** A time, counted from the occurrence, and an `otherwise` that names who answers when it is missed.
- **In the built domain:** No artifact by itself. The generator checks that workflows can meet it, and `tools/rules/duties.py` says what a running domain still owes.

| Pattern | The sentence it makes |
|---|---|
| `when` | when "‹event›" is announced, ‹who› must ‹action›[ for each ‹for each›] within ‹time› |
|  | when ‹at› announces "‹event›", ‹who› must ‹action› within ‹time› |

```yaml
Forget everywhere:
  category: Duty
  when:
    at: web_contacts
    event: contact forgotten
    who: [web_wallet, web_shop]
    action: forget a person
    time: a day
  otherwise: the contacts administrator answers for the missing reply
  because: a person who leaves leaves everywhere
```

### 4.5 Trust · `RTRT`

**A trust names what we take as true, what rests on it, and the moment that makes us look again.**

- **It answers:** What do we rely on without proof?
- **Several together:** Each stands by itself. When one proves false, every rule that rests on it is in doubt.
- **It always gives:** A `because`: why we may rely on it today.
- **In the built domain:** The `trusts` part of an identification.

| Pattern | The sentence it makes |
|---|---|
| `trust` | to know ‹to know›, we trust that ‹what›. We look again when ‹moment› |

```yaml
Only the person reads their mail:
  category: Trust
  trust:
    to know: the wallet operator
    what: only the person opens mail sent to their address
    moment: wallets hold money
  because: the sign-in link works once, within 15 minutes
```

## 5. Which category is it?

**Take one decision at a time. Ask these in order, and stop at the first yes.** The pairs below settle a doubt.

1. Does it say what a word means, what a record is, or who somebody is? **Definition**
2. Do we rely on it without any way to test it? **Trust**
3. Must something follow later, by a time, with somebody who answers for it? **Duty**
4. Does it say what a party may not do or see, even one who holds a grant? **Ban**
5. Does it limit what we keep, change, list or announce, whoever acts? **Constraint**
6. Does it say who may ask, or who may learn? **Grant**
7. Does it name an event, a request from another domain, an answer or a time that starts a run? **Trigger**
8. Must it be true before this workflow acts? **Guard**
9. Does it say what the workflow changes, announces or asks for? **Action**
10. Does it say what the caller sees? **Response**

**The pairs that people confuse:**

| Pair | The difference |
|---|---|
| Grant and guard | A grant looks at who asks. A guard looks at what they gave, and at the records |
| Grant and ban | A grant opens a door for one party. A ban closes it for everybody, and wins |
| Guard and constraint | A guard holds at one moment, in one workflow. A constraint holds always, in all of them |
| Ban and constraint | A ban looks at who acts: nobody opens a wallet of their own. A constraint looks at the thing, whoever acts: no record is ever deleted, and no announcement carries a reference |
| Trigger and duty | A trigger starts a workflow. A duty says that something must be done, and stays owed when the workflow it started fails |
| Action and duty | An action happens inside the run, all or nothing. A duty waits outside it |
| Action and response | An action changes something. A response only tells, and the same words may follow different changes |
| Definition and constraint | Nobody can break a definition. A constraint can be broken, so the platform refuses what would break it |
| Constraint and trust | The platform enforces a constraint. Nobody can enforce a trust, so somebody looks at it again |

## 6. When several rules meet

1. **A ban wins over a grant.** That is no contradiction, and the build goes on.
2. **Guards, constraints and bans add up.** A run goes on only when every one of them holds.
3. **People see one refusal, and only one that they may learn.** The platform fixes the order by kind of reason: they may not start it, a ban keeps them from acting for themselves, the record is not theirs, something is missing, something is not valid, the record is at the wrong stage, somebody else holds the value. A record that is not theirs and one that does not exist get the same words. A record that the run itself would make has no owner until the entries are valid, so there the question whose it is comes after them. No rule states its own place in this order.
4. **Two rules that contradict each other stop the build.** The generator names both, and a case in which they meet.

## 7. Codes and addresses

**A code names a category in an address.** It has four letters and starts with `R`, and no kind code does. It is a name for people and tools to find a rule by, and it carries no meaning of its own.

**The machine builds the address of each rule from its category and its heading:**

| The rule stands in | Its address | For example |
|---|---|---|
| A child | `‹domain›::DBWF_‹WORKFLOW›#‹code›/‹name›` | `web_wallet::DBWF_OPEN_ETH_WALLET#RGNT/wallet_operator` |
| The parent | `‹domain›::DPCN_‹DOMAIN›#‹code›/‹name›` | `web_wallet::DPCN_WEB_WALLET#RBAN/nobody_opens_or_closes_their_own_wallet` |

- **The name comes from the heading,** in small letters with `_` between the words. In a child it is the part after the dot, so `We check · active user` gives `active_user`. `Who may learn · web_contacts` gives `learn_web_contacts`.
- **A heading without a dot gives no name,** and the address ends at the code: `web_wallet::DBWF_OPEN_ETH_WALLET#RACT`.
- **An address names one rule.** The build stops when two rules would share one.
- **The heading is permanent.** The owner may change what a rule says and keep its address. A new heading makes a new rule.
- **A later change uses the heading of a rule to replace it.** The rule keeps its address, and everything that the change does not name stays as it was. A later change cannot take a rule away yet.
- **A change request never holds a code or an address.** Its YAML names the category in full, `category: Grant`. A second field for the code could disagree with the first.

A child uses these headings:

| Category | Its heading starts with |
|---|---|
| Grant | `Who may`, `Who may learn` |
| Trigger | `On its own` |
| Guard | `We check` |
| Action | `Then, all or nothing` |
| Response | `They see` |

## 8. Where the names come from

| Name | Taken from |
|---|---|
| Grant | The standard, `1b` §2.5: a declared way to start a workflow, and permission to use it. Here a grant may also let somebody learn a fact |
| Trigger | The standard, `1a` §8: an occurrence on which a run may begin. The standard counts a person's command as one too. Here a grant covers the command, and a trigger the other four forms |
| Guard | RI-2's `GD`: what a step tests before it acts on a record. Here it also tests what the caller gave |
| Action | The usual word for the third part of an event, condition and action rule |
| Response | The usual word for what a caller gets back. *Answer* already names the replies in a change request |
| Definition, Constraint, Ban | Plain English. Others say *invariant* for a constraint and *prohibition* for a ban |
| Duty | The standard, `2g` §8.1. Its table asks the same: what must happen, by when, and who answers |
| Trust | The standard's *trust decision*, `3d` §6.1: what it covers, and when to look again |

## 9. The words that a field may hold

**Most fields hold a name that another rule declares, or words that people read.** The build stops at a name that no rule declares. A few fields hold words that the machine itself knows, and this section lists them all. A new word needs a change of the generator, and of this list.

| Field | Its words | Their meaning |
|---|---|---|
| a row of `moves`, in `kept` | any other stage | Every stage but the one that the row leads to |
| `tests`, in `has` | at most ‹number› characters | Counted as the entry was given |
|  | none of ‹marks› | Each mark stands apart, as in `none of < > @` |
|  | one ‹mark› | Exactly one |
|  | text before the ‹mark› | No blank and no second mark right before it |
|  | a ‹mark› after the ‹mark› with text on both sides | `dot` stands for `.` |
|  | no blank inside | No space, tab or line break, except at either end |
|  | only digits and no 0 at the start | A whole number from 1, written plainly |
|  | only digits and no 0 at the start between any spaces | The same, and spaces at either end do not count |
|  | an email address at the start | Text, an @ and text, before any blank or comma |
| `condition`, in `true when` | only letter case or the spaces at either end differ | We keep the value in small letters, without those spaces |
|  | only letter case or the spaces at either end differ, and we keep each as given | A field compares so, and shows what they gave |
| `from`, in `computed` | an entry | A guard lets only whole numbers from 1 through |
| `gives`, in `computed`: `is` | a whole number | At most 9007199254740991, the largest that the platform carries |
|  | a list of whole numbers | The same for each one |
| `gives`, in `computed`: `always there` | yes | At every ending |
|  | except when ‹ending› | At that ending it may be missing |
| `ends when`, in `computed` | the ‹entry› runs out | This entry limits the steps of the computation |
|  | any other words | A name for the ending, which one response answers |
| `as`, in `known` | another domain | It proves its key |
|  | a role | The owner assigns it and revokes it |
|  | somebody who signed in | They prove who they are |
| `by`, in `known` | the email address they prove | A link mailed to that address signs them in |
|  | its key | The key that another domain signs with |
|  | the reference that ‹domain› gives | That domain signs our people in |
| `the asker`, in `starts when` | waits | The answer reaches the run that asked, and nothing keeps it |
|  | goes on | The request waits in a queue, and the answer comes back later |
| `what` and `unless`, in `nobody may ask` | a workflow, a grant lets them | The only words this ban takes |
| `workflow`, in `may` | the title of its workflow | With an article where English wants one, and *their own* for *my* |
| `for`, in `may` | anyone | Whoever the record is about |
|  | anyone, themselves included | They may also act on a record about themselves |
| `value`, in `must be` | given | They gave something other than spaces |
|  | free | No other record holds it |
|  | any other words | Exactly these words |
| `value`, in `becomes` | what they give | The entry with the name of the field |
|  | its ‹field› | Another field of the same record |
| `what`, in `never deleted` | a record | Whatever we keep |
|  | an entry of ‹who› | What an outside system that only grows took from us |
| `what`, in `erased` | everything it holds | The record goes. Only its identifier stays, and nobody gets it again |
| `of`, in `may learn` | their own ‹record›, any ‹record› | Whose record they learn about |
| `field`, `what` | a class of personal fields, such as names | Every field of that class |
| `order`, in `sees` | the oldest first | In the order in which the records were made |
|  | the newest first | As an outside system lists them |
| `so`, in `says` | nothing had to change | The run succeeds, and announces nothing |
|  | nothing was done | The run is refused |
|  | nobody answered | The run ends without an answer |
|  | nobody knows whether it was done | The same, and we never repeat the request by ourselves |
| `fields`, in `asked` | words | The subject and the text of what somebody asked us to send, as `reads` fixes them |
| `value`, in `answers` | whether the ‹record› is at ‹stages› | Yes or no, and nothing else |
|  | the ‹record›'s ‹field› | One field |
|  | the ‹record›'s ‹word›, if it is at ‹stages› | The word that stands for the record, such as a reference, or nothing |
| `service` | a ‹service› from ‹domain› | What we ask of another domain |
|  | the service ‹service› from ‹domain› | The same, for a service whose name is a verb, such as `enroll` |
| any time | 30 seconds, 15 minutes, an hour, 2 days | A number, and a unit |

**An entry or a field is one of these:** `text`, `yes or no`, a word that a definition fixes, or a record. An entry that is a record may say `by` which field they name it.

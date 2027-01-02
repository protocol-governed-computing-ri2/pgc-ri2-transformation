# CR_[n] · [domain]

## Non-authoritative

> [Why this change matters, in one short paragraph.]
>
> ## Problem statement · `[domain]`
>
> | Domain | Change | Owner | Answered by | Confirmed by |
> | --- | --- | --- | --- | --- |
> | `[domain]` | `CR_[n]`: [what it brings] | [Who decides every rule here] | [Who] | [Who, and when] |
>
> | Workflow | Why it exists | Its change request |
> | --- | --- | --- |
> | [Workflow title] | [One sentence] | [CR_[n]_[WORKFLOW].md](CR_[n]_[WORKFLOW].md) |
>
> ---
>
> ### Q1 · What is the domain name?
>
> `Q1.1` `[domain]`
>
> | Clarify | Question | Answered in |
> | --- | --- | --- |
> | C1.1 | [What the worker asked about the lines above] | Q1.1 |
>
> ### Q2 · What is the domain for?
>
> `Q2.1` [What it does for whom, in plain words.]
>
> | Clarify | Question | Answered in |
> | --- | --- | --- |
> | C2.1 | [What the worker asked about the lines above] | Q2.1 |
>
> ### Q6 · What does the service keep, and what must stay private?
>
> 1. `Q6.1` [Each thing the domain remembers after a run, even when one workflow uses it: what it holds, and who must never see it.]
>
> | Record | Starts at | May move | Ends at |
> | --- | --- | --- | --- |
> | `Q6.2` [Record] | [First stage] | [first stage → next stage, or Never] | [Last stage] |
>
> | Clarify | Question | Answered in |
> | --- | --- | --- |
> | C6.1 | [What the worker asked about the lines above] | Q6.1 |
>
> ### Q5 · When are two the same?
>
> `Q5.1` [Which two records, requests or values count as the same.]
>
> | Clarify | Question | Answered in |
> | --- | --- | --- |
> | C5.1 | [What the worker asked about the lines above] | Q5.1 |
>
> ### Q3 · Who takes part?
>
> | Who | What they do | What they must never be able to do |
> | --- | --- | --- |
> | `Q3.1` [Person, role or member] | [What they do in several workflows] | [What they must never do or learn] |
>
> | Clarify | Question | Answered in |
> | --- | --- | --- |
> | C3.1 | [What the worker asked about the lines above] | Q3.1 |
>
> ### Q4 · How does the interaction start and end?
>
> 1. `Q4.1` [What holds each time, in several workflows.]
>
> | Clarify | Question | Answered in |
> | --- | --- | --- |
> | C4.1 | [What the worker asked about the lines above] | Q4.1 |
>
> ### Q7 · Who should hear about it, and what comes next?
>
> `Q7.1` [What several workflows announce, who hears it, and what must follow.]
>
> | Clarify | Question | Answered in |
> | --- | --- | --- |
> | C7.1 | [What the worker asked about the lines above] | Q7.1 |
>
> ### Q8 · What does the business call this workflow, the request, what happened, and the people?
>
> | What | Its name |
> | --- | --- |
> | `Q8.1` [A record, a role or a word that several workflows use] | [Name] |
> | `Q8.2` [Another] | [Name] |
>
> | Clarify | Question | Answered in |
> | --- | --- | --- |
> | C8.1 | [What the worker asked about the lines above] | Q8.1 |
>
> ### Q9 · What is out of scope, and what is not decided yet?
>
> - `Q9.1` [What this change leaves out, and where it belongs.]
>
> | Clarify | Question | Answered in |
> | --- | --- | --- |
> | C9.1 | [What the worker asked about the lines above] | Q9.1 |
>
> ### Q10 · Can you give examples?
>
> | Given | Request, with values | What happens |
> | --- | --- | --- |
> | `Q10.1` [What is there before] | [Who asks for what, with real values] | [What they see, in exact words, and what changes] |
>
> | Clarify | Question | Answered in |
> | --- | --- | --- |
> | C10.1 | [What the worker asked about the lines above] | Q10.1 |
>
> ### Q11 · Would you like to add any other information about this problem?
>
> `Q11.1` [Anything else, or None.]
>
> | Clarify | Question | Answered in |
> | --- | --- | --- |
> | C11.1 | [What the worker asked about the lines above] | Q11.1 |

## Authoritative

### Domain

```yaml
domain: ‹domain›
why: ‹What the domain does, in one sentence.›
owner: ‹the domain's stakeholder›
owner decides because: ‹why this domain is an authority of its own›
federation: ‹federation, or none›
trail read by: ‹the role that reads the activity trail›
```

### Information model

```yaml
# ---- What values are valid ----

‹Word›:
  category: Definition
  one of:
    word: ‹word›
    values: [‹value›, ‹value›]
  otherwise: "‹What people see when it is another one.›"
  from: [Q8.1]

# ---- What we keep, and how it may change ----

‹Name› subdomain:
  category: Definition
  subdomain:
    subdomain: ‹name›
    keeps: [‹record›]
    holds: ‹what its records are, in words›
  from: [Q6.1]

‹Record›:
  category: Definition
  kept:
    record: ‹record›
    under: ‹identifier›
    stages: [‹first stage›, ‹last stage›]
    starts at: ‹first stage›
    moves:
      ‹first stage›: [‹last stage›]
    fields:
      ‹field›: {is: text, always there: "yes"}
  from: [Q6.1]

# ---- What is always true of it ----

‹What is always true›:
  category: Constraint
  unique:
    record: ‹record›
    field: ‹field›
  otherwise: "‹What people see when it would break.›"
  because: ‹why it must hold›
  from: [Q5.1]
```

### Shared rules

```yaml
# ---- What other words mean, and who is who ----

‹Role›:
  category: Definition
  known:
    who: ‹the role›
    as: a role
    by: ‹how we recognize them›
    lasts: ‹until when, or for how much›
  from: [Q3.1]

# ---- What nobody may do or see ----

‹What nobody may do›:
  category: Ban
  nobody may:
    acts: [‹act›]
    for: themselves
  otherwise: "‹What people see when they try.›"
  because: ‹why nobody may›
  from: [Q3.1]

Nobody starts a workflow without a grant:
  category: Ban
  nobody may ask:
    what: a workflow
    unless: a grant lets them
  otherwise: "‹What a stranger reads.›"
  because: ‹why a stranger learns no more›
  from: [Q4.1]

# ---- What must follow ----

‹What must follow›:
  category: Duty
  when:
    event: ‹event›
    who: we
    action: ‹act›
    time: ‹how long, counted from the event›
  otherwise: ‹who answers when it is missed›
  because: ‹why it must follow›
  from: [Q7.1]

# ---- What we trust ----

‹What we trust›:
  category: Trust
  trust:
    to know: ‹the role›
    what: ‹what we cannot check›
    moment: ‹what makes us look again›
  because: ‹why we may trust it today›
  from: [Q3.1]
```

### Where test cases start

```yaml
starts:
  ‹nothing yet›:
    given: ‹what is there, in words›
  ‹situation›:
    after: [‹workflow›/case.‹idea›]
    given: ‹what those cases leave behind, in words›
```

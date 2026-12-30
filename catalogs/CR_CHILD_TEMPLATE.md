# CR_[n] · [Workflow title]

## Non-authoritative

> [One short story explaining why someone uses this workflow.]
>
> ## Problem statement · [Workflow title]
>
> The [parent](CR_[n]_PARENT_[DOMAIN].md) answers what concerns the domain or several workflows. Where this workflow adds nothing, write: None of its own.
>
> ---
>
> ### Q3 · Who takes part?
>
> | Who | What they do | What they must never be able to do |
> | --- | --- | --- |
> | `Q3.1` [Person, role or member] | [What they do here] | [What they must never do or learn] |
>
> | Clarify | Question | Answered in |
> | --- | --- | --- |
> | C3.1 | [What the worker asked about the lines above] | Q3.1 |
>
> ### Q4 · How does the interaction start and end?
>
> 1. `Q4.1` [How it starts, what we check, what happens, and the exact words people see.]
>
> | Clarify | Question | Answered in |
> | --- | --- | --- |
> | C4.1 | [What the worker asked about the lines above] | Q4.1 |
>
> ### Q5 · When are two the same?
>
> `Q5.1` [When a repeated request, or two records, count as the same here.]
>
> | Clarify | Question | Answered in |
> | --- | --- | --- |
> | C5.1 | [What the worker asked about the lines above] | Q5.1 |
>
> ### Q6 · What does the service keep, and what must stay private?
>
> 1. `Q6.1` [What this workflow keeps or changes, and who must never see it.]
>
> | Clarify | Question | Answered in |
> | --- | --- | --- |
> | C6.1 | [What the worker asked about the lines above] | Q6.1 |
>
> ### Q7 · Who should hear about it, and what comes next?
>
> `Q7.1` [What it announces, who hears it, and what comes next.]
>
> | Clarify | Question | Answered in |
> | --- | --- | --- |
> | C7.1 | [What the worker asked about the lines above] | Q7.1 |
>
> ### Q8 · What does the business call this workflow, the request, what happened, and the people?
>
> | What | Its name |
> | --- | --- |
> | `Q8.1` Workflow | [Name] |
> | `Q8.2` What happened | [Name] |
>
> | Clarify | Question | Answered in |
> | --- | --- | --- |
> | C8.1 | [What the worker asked about the lines above] | Q8.1 |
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

### Rules

```yaml
workflow: ‹Workflow title›
why: ‹Why someone uses it, in one sentence.›

Who may · ‹who›:
  category: Grant
  may:
    who: ‹the role›
    workflow: ‹workflow title›
  because: ‹why they may›
  from: [Q3.1]

On its own · ‹event›:
  category: Trigger
  starts when:
    event: ‹event›
  because: ‹why this event starts it›
  from: [Q4.1]

They give:
  ‹entry›: {is: ‹text or a record›, if left out: we refuse}

We check · ‹what it tests, such as active user›:
  category: Guard
  must be at:
    record: ‹record›
    stages: [‹stage›]
  otherwise: "‹What people see when the guard fails.›"
  from: [Q4.1]

Then, all or nothing:
  category: Action
  saved:
    record: ‹record›
    stage: ‹stage›
    fields: [‹field›]
  announced:
    event: ‹event›
    fields: [‹record›]
  from: [Q4.1, Q7.1]

They see:
  category: Response
  says:
    words: "‹What people see at the end.›"
  from: [Q4.1]
```

### Test cases

```yaml
cases:
  case.‹ordinary›:
    title: ‹A short sentence›
    caller: ‹a person of the cast, another domain, nobody, or time when a deadline passes›
    as: ‹the role they act in›
    start: ‹a situation from the parent›
    request: {‹entry›: ‹value›}
    then: ‹the event that is announced›
    keeps: {stage: ‹stage›, ‹field›: ‹value›}
    shows: ‹The words they see.›
    learns: ‹the answer they get, a card, or the records of a list›
    follows: [‹the events of the runs that this one starts›]
    because: ‹why this is right›
    from: [Q10.1]
  case.‹refused›:
    title: ‹A short sentence›
    caller: ‹a person of the cast›
    signed in with: ‹an address that is not the one in the cast›
    known as: ‹the reference by which another domain names them, when it signs our people in›
    holds the role: ‹never, or no longer, when they act in a role that they do not hold›
    after: [‹workflow›/case.‹idea›, ‹workflow›/case.‹idea›]
    request: {‹entry›: the ‹record› of ‹workflow›/case.‹idea›}
    refused by: ‹the heading of the rule that refuses, no grant, or no such ‹record››
    because: ‹why this is right›
    from: [Q10.1]
```

# CR_[n] Contract · [domain]

## Non-authoritative

> [Why this change matters. Optional background, links and the reason for the delivery order.]
>
> Copy once per change, as `CR_[n]_PARENT_[DOMAIN].md`. Replace every bracketed prompt. Give
> every binding row and paragraph a permanent name (see `CR_AUTHORING_GUIDELINES.md`). Add rows as
> needed. Where a whole table does not apply, replace it with a named statement such as
> “We keep no records.” Keep explanations here. Everything below the next heading binds.
>
> Diagrams: [workflow map](diagrams/workflow_map.md) · [lifecycles](diagrams/lifecycles.md) · [records](diagrams/records.md) · [rules](diagrams/rules.md) · [run cases](diagrams/run_cases.md). The machine draws them from this change with `draw_diagrams.py`, and `check_cr.py` proves they match it.

## Authoritative

### Purpose and scope

1. `scope.owner` · CR_[n] for `[domain]`. [Owner] decides every rule here.
2. `purpose.[idea]` · [Who needs what result? State the defining rule or algorithm in plain words.]
3. `scope.subdomain` · [Name each subdomain and what it holds.]
4. `scope.later` · [What is outside this change? Name any other domains involved and what they supply, or say standalone.]

### Terms

| Name | Meaning | Not to be confused with |
| --- | --- | --- |
| `term.[idea]` | [A word every child uses, defined once] | [A word a reader could take for it] |

### Actors

| Name | How we recognize them | What they do | What they may never do |
| --- | --- | --- | --- |
| `actor.[idea]` | [Identity source, trust and matching rule. Name the cast member who plays them in cases] | [Workflows they start] | [Restriction or none] |

### Workflows in delivery order

| Name | Public name | Who may start it | What it does |
| --- | --- | --- | --- |
| `workflow.[idea]` | `[operation]` | [`actor.[idea]` and access limits] | [Business result] |

| Name | Raised by | When and how often | What it carries | Who receives it |
| --- | --- | --- | --- | --- |
| `event.[idea]` | `workflow.[idea]` | [Trigger and count] | [Fields or nothing] | [Recipients or nobody yet] |

### What we keep

1. `policy.[idea]` · [What does the service keep, and in which subdomain? What does it start with?]

| Record or log | Field | What it holds | How we store and compare it | Who may change it |
| --- | --- | --- | --- | --- |
| `record.[idea]` | `[field]` | [Meaning and kind] | [Format, key or uniqueness rule] | [`workflow.[idea]` or nobody] |

| Name | Setting | Current value |
| --- | --- | --- |
| `setting.[idea]` | [A value the business may change without changing the rules] | [Value] |

### Lifecycle and privacy

| Name | Record or log | From | Workflow | To |
| --- | --- | --- | --- | --- |
| `transition.[idea]` | `record.[idea]` | [Starting state or nothing] | `workflow.[idea]` | [Resulting state or removed] |

1. `privacy.[idea]` · [Who may see each record or output? What expires, is erased or can be reused?]
2. `privacy.[idea]` · [Which requests leave a trail? What does it include, what must stay private and who can read it?]

### Rules for every workflow

1. `policy.check_order` · [In what order do we check the caller, input kinds, unexpected fields and the child's refusals? Which failure is shown?]
2. `policy.retries` · [How are new requests, identical retries and conflicting retries recognized and handled? Give any exact shared refusal.]
3. `policy.on_refusal` · [What changes, stays unchanged or is announced on refusal or partial failure?]
4. `testing.cast` · [Which cast do the cases draw their people from? How does a case show a mistake?]

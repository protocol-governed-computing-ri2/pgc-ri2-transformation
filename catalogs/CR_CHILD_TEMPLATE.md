# CR_[n] · [Workflow title]

## Non-authoritative

> [One short story explaining why someone uses this workflow.]
>
> Copy once per workflow, as `CR_[n]_[WORKFLOW].md`, where `[WORKFLOW]` is the idea of its
> `workflow.[idea]` row in the parent, in capitals. Replace every bracketed prompt. Give every
> binding row and paragraph a permanent name (see `CR_AUTHORING_GUIDELINES.md`). Refer to parent
> decisions and to rules by name, never by position. Add rows as needed. Omit the decision table
> for a single unconditional result. Everything below the next heading binds.

## Authoritative

### What the caller does

1. `input.start` · [Where does the caller start, what do they submit and where do they see the answer?]
2. `input.prepare` · [How are entries prepared before checks? Define spaces and case where relevant. The platform counts an entry of only white space as left out, so `If blank` says the same as `If missing`.]

| Field | Label | Kind | Required | If missing | If blank |
| --- | --- | --- | --- | --- | --- |
| `[field]` | [Label] | [Kind] | [Yes or no] | [Default, omit or `rule.[idea]`] | [Default, keep or `rule.[idea]`] |

### Refusals, checked in row order

| Name | Refuse if | Exact message |
| --- | --- | --- |
| `rule.permission` | [Who may not start this workflow, as the parent says] | “[Message]” |
| `rule.[idea]` | [First workflow-specific failure] | “[Message]” |

### What happens after the checks pass

1. `step.[idea]` · [State the initial values and action. For repeated work, define one step, the limit and when to stop.]

| Name | When, first matching row wins | What to do next |
| --- | --- | --- |
| `branch.[idea]` | [First matching condition] | [Action, then the next row or `end.[idea]`] |
| `branch.otherwise` | Otherwise | [Action, then the next row or `end.[idea]`] |

| Name | Outcome | What the caller sees | What changes |
| --- | --- | --- | --- |
| `end.[idea]` | [Result] | [Exact feedback and values shown] | [Effect or nothing] |

### Test cases

1. `testing.defaults` · [Each case starts independently with which state, caller and ordinary inputs? Setup and entries below override them.]
2. `testing.notation` · A dash (`–`) omits an entry. `""` is empty text. Quoted text keeps its spaces. A rule name expects that refusal and its exact message. A refusal changes nothing.

| Name | Setup or earlier requests | Entries | Expected result and visible effects |
| --- | --- | --- | --- |
| `case.[ordinary]` | [Ordinary request] | [Values] | [`end.[idea]`, concrete output and changes] |
| `case.[at_limit]` | [At a limit] | [Values] | [Exact result at the boundary] |
| `case.[past_limit]` | [Just beyond it] | [Values] | [`rule.[idea]` or `end.[idea]`, and changes] |
| `case.[two_failures]` | [Two failures at once] | [Values] | [The `rule.[idea]` that wins] |

# LEDGER_TEMPLATE_V0

identity: `platform::LEDGER_TEMPLATE_V0`

This template holds every question a domain ledger asks. The machine starts each new ledger as a
copy of it, and fills in only the domain's name and identity. So every ledger asks the same
questions in the same order, whoever answers them. The domain owner answers each question by
replacing its `~` with an answer. A machine reads the answers and writes both domain lanes. Nobody
edits what the machine writes.

## How to read a question

Each question has a heading, one line of facts, the fields an answer holds, and its answer:

````text
### O-2 · rule · What must an operation meet?
`many` · seeds `DPCN` · traces `6c` §5, DP-2
fields: `applies_to`, `holds` in CEL, `refuses_with`, `reason`
```yaml
~
```
````

| Mark | Meaning |
|---|---|
| `value` | One answer |
| `one` | One of the answers the question lists |
| `many` | A list of answers. `[]` means none |
| `~` | Not answered yet. The machine generates nothing that depends on it |
| seeds | The artifact kinds the answer feeds |
| traces | Where the question comes from: a part of the standard, a requirement, or `industry` for practice an expert must confirm |

## Rules

1. Every question stays in every ledger, answered or not.
2. A ledger holds headings, fact lines and answers. All prose goes inside the answers, in fields
   such as `for`, `means`, `reason` and `because`.
3. The machine refuses a ledger whose questions differ from this template's.
4. The machine refuses a term that G-4 does not define.
5. The same ledger always gives the same lanes.
6. Changing a question makes a new version of this template, and every ledger moves to it.

## G. The domain

### G-0 · problem · What problem does the domain solve, in the designer's own words?
`value` · seeds the reading views · traces `industry`
fields: `statement`. The designer writes it first. A worker may copyedit it only with the designer's confirmation, and asks every later question from it.
```yaml
~
```

### G-1 · purpose · What is the domain for, and what does it leave out?
`value` · seeds the domain profile · traces `6c` §5 (its subjects)
fields: `for`, `leaves_out`
```yaml
~
```

### G-2 · owner · Who decides this ledger?
`value` · seeds the domain profile · traces `6c` §3
fields: `owner`
```yaml
~
```

### G-3 · authority_claim · Is the domain an authority, or a concern of one?
`one` · seeds the domain profile, and `DPAU` for an authority · traces `6c` §4, §5, DP-3, DP-4
answers: `authority`, with its `basis`; or `concern`, with the authority it is a concern `of`
```yaml
~
```

### G-4 · terms · What does each term the domain uses mean?
`many` · seeds the names in every kind · traces `industry`
fields: `term`, `means`
```yaml
~
```

### G-5 · depends_on · Which other domains does it read, through what they declare?
`many` · seeds the domain profile · traces `6c` §7, DP-8
fields: `domain`, `surface`
```yaml
~
```

## B. Boundary

### B-1 · actor · Who may call the domain, and how does the platform identify them?
`many` · seeds `DBAC` · traces `6c` §5 (its boundary exposure), `5a`
fields: `actor`, `identified_by`
```yaml
~
```

### B-2 · authorization · Which actors may call each operation, and when?
`many` · seeds `DBAC`, `DBTI` · traces `2e`, `6c` §5
fields: `operation`, `actors`, `when` in CEL, `reason`
```yaml
~
```

### B-3 · public_operation · Which operations are offered from outside?
`many` · seeds `DBTI`, `DBTE` · traces `6c` §5 (its boundary exposure), `5a`
fields: `operation`, `public_name`, `outcomes`
```yaml
~
```

## O. Operations

### O-1 · operation · What does the domain do when asked?
`many` · seeds `DBIN`, `DBWF`, `DBCC` · traces `6c` §5 (its workflows), `3a`
fields: `operation`, `inputs` as name and type, `outcomes`, `routes`, each with `when` in CEL and `to`
```yaml
~
```

### O-2 · rule · What must an operation meet?
`many` · seeds `DPCN` · traces `6c` §5 (its governance), DP-2
fields: `applies_to`, `holds` in CEL, `refuses_with`, `reason`
```yaml
~
```

### O-3 · table · Which named tables do the rules look up?
`many` · seeds `DPCN` · traces `6c` §5 (its governance)
fields: `table`, `columns`, `rows`
```yaml
~
```

### O-4 · announces · Which events does each operation announce?
`many` · seeds `DBEV` · traces `3a` §8
fields: `operation`, `event`, `carries`
```yaml
~
```

### O-5 · case · Given a state, which outcome does a request give, and why?
`many` · seeds the run cases and planted defects · traces `industry`
fields: `when`, `given` for a state, `request`, `then`, and `gives` or `because`
```yaml
~
```

## C. Capabilities

### C-1 · state · What does the domain remember?
`many` · seeds `DBCS` · traces `6c` §5 (its stores), DP-7, `3a` §6.2
fields: `state`, `identity`, `fields`, `lifecycle`, `written_by`
```yaml
~
```

### C-2 · computation · Which values does the domain work out?
`many` · seeds `DBCT` · traces `6c` §5 (its capabilities), `3d`
fields: `value`, `by`, `from`, `budget`, `outcomes`
```yaml
~
```

### C-3 · effect · What does the domain write out that it never reads back?
`many` · seeds `DBCS` · traces `6c` §6 (its effects are enumerable), CP-8
fields: `effect`, `by`, `after`, `writes`, `mode`, `removed_by`
```yaml
~
```

## M. Asked by the machine

### M-1 · binding · Where does a capability run, or keep its state?
`many` · seeds `DBRB` · traces `3d`
fields: `capability`, `place`. Answer only when the machine asks. `[]` means it has not asked.
```yaml
~
```

## X. Open

### X-1 · open · Which questions wait on someone?
`many` · seeds nothing, and refuses what it blocks · traces `industry`
fields: `asks`, `waits_on`, `blocks`
```yaml
~
```

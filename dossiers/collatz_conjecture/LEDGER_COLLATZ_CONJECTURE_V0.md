# LEDGER_COLLATZ_CONJECTURE_V0

identity: `collatz_conjecture::LEDGER_COLLATZ_CONJECTURE_V0` · template `platform::LEDGER_TEMPLATE_V0`

## G. The domain

### G-0 · problem · What problem does the domain solve, in the designer's own words?
`value` · seeds the reading views · traces `industry`
fields: `statement`. The designer writes it first. A worker may copyedit it only with the designer's confirmation, and asks every later question from it.
```yaml
statement: >-
  I want a new domain, collatz_conjecture. The Collatz conjecture says that any positive whole
  number reaches 1 if you repeat one step: halve it when it is even, or triple it and add 1 when it
  is odd. I want a simple web page where I enter a whole number, and the domain validates it. The
  page lets me cap the number of steps. The domain must never loop forever. After a run, the page
  shows the sequence and a graph of it marking its largest value, and the domain keeps the
  sequence.
```

### G-1 · purpose · What is the domain for, and what does it leave out?
`value` · seeds the domain profile · traces `6c` §5 (its subjects)
fields: `for`, `leaves_out`
```yaml
for: >-
  Works out the Collatz sequence of a positive whole number, within a step budget. A person enters
  a number on an interactive web page. The domain checks the number, and the page shows either the
  sequence or why the number was turned away.
leaves_out: Proving that every sequence reaches 1.
```

### G-2 · owner · Who decides this ledger?
`value` · seeds the domain profile · traces `6c` §3
fields: `owner`
```yaml
owner: the collatz owner
```

### G-3 · authority_claim · Is the domain an authority, or a concern of one?
`one` · seeds the domain profile, and `DPAU` for an authority · traces `6c` §4, §5, DP-3, DP-4
answers: `authority`, with its `basis`; or `concern`, with the authority it is a concern `of`
```yaml
concern:
  of: platform::PPAU_OWNER_V0
```

### G-4 · terms · What does each term the domain uses mean?
`many` · seeds the names in every kind · traces `industry`
fields: `term`, `means`
```yaml
- {term: start, means: the whole number a person enters}
- {term: sequence, means: the numbers from the start down to 1, each one step after the one before}
- {term: step, means: one use of the Collatz rule, which halves an even number, and triples an odd number and adds 1}
- {term: step budget, means: "the most steps one request may take. A person may enter any step budget, with no upper limit. When they leave it empty, the step budget is 1000"}
```

### G-5 · depends_on · Which other domains does it read, through what they declare?
`many` · seeds the domain profile · traces `6c` §7, DP-8
fields: `domain`, `surface`
```yaml
[]
```

## B. Boundary

### B-1 · actor · Who may call the domain, and how does the platform identify them?
`many` · seeds `DBAC` · traces `6c` §5 (its boundary exposure), `5a`
fields: `actor`, `identified_by`
```yaml
- {actor: anyone, identified_by: nothing}
```

### B-2 · authorization · Which actors may call each operation, and when?
`many` · seeds `DBAC`, `DBTI` · traces `2e`, `6c` §5
fields: `operation`, `actors`, `when` in CEL, `reason`
```yaml
- {operation: compute sequence, actors: [anyone], when: "true", reason: the sequence is public and computing it changes nothing}
```

### B-3 · public_operation · Which operations are offered from outside?
`many` · seeds `DBTI`, `DBTE` · traces `6c` §5 (its boundary exposure), `5a`
fields: `operation`, `public_name`, `outcomes`
```yaml
- {operation: compute sequence, public_name: collatz.sequence, outcomes: [finished, unfinished, refused]}
```

## O. Operations

### O-1 · operation · What does the domain do when asked?
`many` · seeds `DBIN`, `DBWF`, `DBCC` · traces `6c` §5 (its workflows), `3a`
fields: `operation`, `inputs` as name and type, `outcomes`, `routes`, each with `when` in CEL and `to`
```yaml
- operation: compute sequence
  inputs: {start: whole_number}
  outcomes: [finished, unfinished, refused]
  routes: []
```

### O-2 · rule · What must an operation meet?
`many` · seeds `DPCN` · traces `6c` §5 (its governance), DP-2
fields: `applies_to`, `holds` in CEL, `refuses_with`, `reason`
```yaml
- applies_to: compute sequence
  holds: "start > 0"
  refuses_with: the start is not a positive whole number
- applies_to: compute sequence
  holds: "start <= 1000000"
  refuses_with: the start is larger than this domain accepts
  reason: the domain keeps every answer within reach of its step budget
```

### O-3 · table · Which named tables do the rules look up?
`many` · seeds `DPCN` · traces `6c` §5 (its governance)
fields: `table`, `columns`, `rows`
```yaml
[]
```

### O-4 · announces · Which events does each operation announce?
`many` · seeds `DBEV` · traces `3a` §8
fields: `operation`, `event`, `carries`
```yaml
[]
```

### O-5 · case · Given a state, which outcome does a request give, and why?
`many` · seeds the run cases and planted defects · traces `industry`
fields: `when`, `given` for a state, `request`, `then`, and `gives` or `because`
```yaml
- when: a person enters a number
  request: {start: 7}
  then: shows the sequence
  gives: [7, 22, 11, 34, 17, 52, 26, 13, 40, 20, 10, 5, 16, 8, 4, 2, 1]
  shows: {graph: "the sequence, marking the largest, 52"}
  keeps: the run, appended to the result log
  because: 7 reaches 1 in 16 steps, within the default step budget of 1000
- when: a person enters a number
  request: {start: 0}
  then: refused
  shows: {message: Enter a positive integer.}
  keeps: nothing
  because: 0 is not a positive whole number
- when: a person enters a number
  request: {start: 27, step budget: 50}
  then: stopped by the step budget
  shows: {note: the step budget of 50 was reached, last number: 566, graph: "the 51 numbers so far, marking the largest, 1780"}
  keeps: nothing
  because: 27 needs 111 steps to reach 1
- when: a person enters a number
  request: {start: 1}
  then: shows the sequence
  gives: [1]
  shows: {graph: "one point, marking the largest, 1"}
  keeps: the run, appended to the result log
  because: 1 is already 1, so the sequence takes no steps
- when: a person enters a number
  request: {start: "-3"}
  then: refused
  shows: {message: Enter a positive integer.}
  keeps: nothing
  because: the entry is not a positive whole number
- when: a person enters a number
  request: {start: "7.5"}
  then: refused
  shows: {message: Enter a positive integer.}
  keeps: nothing
  because: the entry is not a positive whole number
- when: a person enters a number
  request: {start: abc}
  then: refused
  shows: {message: Enter a positive integer.}
  keeps: nothing
  because: the entry is not a positive whole number
- when: a person enters a number
  request: {start: ""}
  then: refused
  shows: {message: Enter a positive integer.}
  keeps: nothing
  because: the entry is not a positive whole number
- when: a person enters a number
  given: the sequence returns to a number it has already seen
  request: {start: a start whose sequence loops}
  then: stopped by a loop
  shows: {note: Loop detected.}
  keeps: nothing
  because: no real start is known to loop, so the run tests this case with a planted defect
- when: a person enters a number
  request: {start: 7, step budget: 0}
  then: refused
  shows: {message: Enter a positive integer.}
  keeps: nothing
  because: the step budget is not a positive whole number
- when: a person enters a number
  request: {start: 7, step budget: -5}
  then: refused
  shows: {message: Enter a positive integer.}
  keeps: nothing
  because: the step budget is not a positive whole number
- when: a person enters a number
  request: {start: 7, step budget: "7.5"}
  then: refused
  shows: {message: Enter a positive integer.}
  keeps: nothing
  because: the step budget is not a positive whole number
- when: a person enters a number
  request: {start: 7, step budget: abc}
  then: refused
  shows: {message: Enter a positive integer.}
  keeps: nothing
  because: the step budget is not a positive whole number
```

## C. Capabilities

### C-1 · state · What does the domain remember?
`many` · seeds `DBCS` · traces `6c` §5 (its stores), DP-7, `3a` §6.2
fields: `state`, `identity`, `fields`, `lifecycle`, `written_by`
```yaml
[]
```

### C-2 · computation · Which values does the domain work out?
`many` · seeds `DBCT` · traces `6c` §5 (its capabilities), `3d`
fields: `value`, `by`, `from`, `budget`, `outcomes`
```yaml
- value: sequence
  by: collatz_sequence
  from: [start]
  budget: {default_steps: 1000, request_may_set: true, maximum_steps: unlimited}
  outcomes: [finished, unfinished]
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
[]
```

## X. Open

### X-1 · open · Which questions wait on someone?
`many` · seeds nothing, and refuses what it blocks · traces `industry`
fields: `asks`, `waits_on`, `blocks`
```yaml
- asks: >-
    The designer accepts any start, and stops with a note when a number grows too large. Still to
    decide: the note's words; whether the page shows anything besides the note, and whether anything
    is kept; and whether a start already above 9,007,199,254,740,991 gets the same note or "Enter a
    positive integer."
  waits_on: the collatz designer
  blocks: [the case for a number that grows too large, the rule for the largest number]
```

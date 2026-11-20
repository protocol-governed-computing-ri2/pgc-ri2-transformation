# LEDGER_COLLATZ_CONJECTURE_V0

identity: `collatz_conjecture::LEDGER_COLLATZ_CONJECTURE_V0` · template `platform::LEDGER_TEMPLATE_V0`

## P. Problem

### Front office: the end user's view

### P-1 · domain · Is this a new domain or a change to an existing one, and what is it called?
`value` · seeds the domain profile · traces `6c` §10, DP-6
fields: `change`, either `new` or `existing`; `name`, suggested for a new domain
```yaml
change: new
name: collatz_conjecture
```

### P-2 · problem · What functional problem does the domain solve, in the designer's own words?
`value` · seeds the domain profile and the reading views · traces `6c` §5 (its subjects)
fields: `statement`, `leaves_out`. A worker may copyedit the statement only with the designer's confirmation, and asks every later question from it.
```yaml
statement: >-
  The Collatz conjecture says that any positive whole number reaches 1 if you repeat one step:
  halve it when it is even, or triple it and add 1 when it is odd. The domain works out the
  sequence of a positive whole number within a step budget, and must never loop forever.
leaves_out: Proving that every sequence reaches 1.
```

### P-3 · interface · How does the end user interact with the domain?
`many` · seeds `DBTI`, `DBTE` · traces `6c` §5 (its boundary exposure), `5a`
fields: `through`, such as a web page; `enters`; `sees`; `updates`; `messages`
```yaml
- through: a web page on this machine
  enters:
    name: required, declared and taken on trust
    start: required
    step budget: optional, and 1000 when left empty
  sees:
    reaches 1: the sequence, and a graph marking its largest value
    append fails: "the sequence and its graph, with the note: Result not saved."
    step budget runs out: the step budget reached, the last number, and a graph of the numbers so far
    loop detected: Loop detected.
    number too large: Number too large to continue., and the last number when a run started
    bad entry: Enter a positive integer.
    not a collatz user: Not authorized.
  updates: nothing
```

### Back office: the support staff's view

### P-4 · platform_support · What do support staff need from the platform to run the domain?
`many` · seeds requests to the platform lanes · traces `3e`, `industry`
fields: `need`, such as a console log for troubleshooting; `for`; `kept`
```yaml
~
```

### P-5 · application_support · What does the domain keep or do for support staff that the end user never sees?
`many` · seeds `DBCS` · traces `6c` §5 (its stores), §6
fields: `need`, `keeps`, `reviewed_by`, `removed_by`
```yaml
- need: a result log for support staff
  keeps: each run that reaches 1, with its start, step budget, sequence and largest value
  reviewed_by: anyone
  removed_by: a person, by hand
```

## B. Boundary

### B-1 · owner · Who decides this ledger?
`value` · seeds the domain profile · traces `6c` §3
fields: `owner`
```yaml
owner: the collatz owner
```

### B-2 · authority_claim · Is the domain an authority, or a concern of one?
`one` · seeds the domain profile, and `DPAU` for an authority · traces `6c` §4, §5, DP-3, DP-4
answers: `authority`, with its `basis`; or `concern`, with the authority it is a concern `of`
```yaml
concern:
  of: platform::PPAU_DOMAINS_V0
```

### B-3 · depends_on · Which other domains does it read, through what they declare?
`many` · seeds the domain profile · traces `6c` §7, DP-8
fields: `domain`, `surface`
```yaml
[]
```

### B-4 · actor · Who may call the domain, and how does the platform identify them?
`many` · seeds `DBAC` · traces `6c` §5 (its boundary exposure), `5a`
fields: `actor`, `identified_by`
```yaml
- actor: collatz user
  identified_by: the name a person declares in the page's name field, taken on trust
```

### B-5 · authorization · Which actors may call each operation, and when?
`many` · seeds `DBAC`, `DBTI` · traces `2e`, `6c` §5
fields: `operation`, `actors`, `when` in CEL, `refuses_with`, `keeps`, `checked`, `reason`
```yaml
- operation: compute sequence
  actors: [collatz user]
  when: "actor.name == 'collatz user'"
  refuses_with: Not authorized.
  keeps: nothing
  checked: before the entries
  reason: it exercises a security feature
```

### B-6 · public_operation · Which operations are offered from outside?
`many` · seeds `DBTI`, `DBTE` · traces `6c` §5 (its boundary exposure), `5a`
fields: `operation`, `public_name`, `result_classes`, each outcome with its result class
```yaml
- operation: compute sequence
  public_name: collatz.sequence
  result_classes:
    shows the sequence: accepted
    stopped by the step budget: accepted
    stopped by a loop: accepted
    stopped, number too large: accepted
    refused: refused
```

## O. Operations

### O-1 · operation · What does the domain do when asked?
`many` · seeds `DBIN`, `DBWF`, `DBCC` · traces `6c` §5 (its workflows), `3a`
fields: `operation`, `does`, one of create, change, read, query or compute; `thing` it acts on; `creates`; `may_change`; `keeps`; `inputs` as name and type; `outcomes`; `ends`, each capability outcome and the operation outcome it ends with; `routes`, each with `when` in CEL and `to`
```yaml
- operation: compute sequence
  does: compute
  inputs:
    start: {type: text, required: true, means: what the person typed as the start}
    step budget: {type: text, required: false, when_empty: "1000", means: what the person typed as the step budget}
  outcomes: [shows the sequence, stopped by the step budget, stopped by a loop, "stopped, number too large", refused]
  ends:
    reaches 1: append the run, then shows the sequence
    step budget runs out: stopped by the step budget
    loop detected: stopped by a loop
    number too large: stopped, number too large
  routes: []
```

### O-2 · rule · What must an operation meet?
`many` · seeds `DPCN` · traces `6c` §5 (its governance), DP-2
fields: `applies_to`, `holds` in CEL, `refuses_with`, `reason`
```yaml
- applies_to: compute sequence
  holds: "start.matches('^ *[1-9][0-9]* *$')"
  refuses_with: Enter a positive integer.
- applies_to: compute sequence
  holds: "step_budget.matches('^ *$') || step_budget.matches('^ *[1-9][0-9]* *$')"
  refuses_with: Enter a positive integer.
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
fields: `when`, `caller`, `given` for a state, `request`, `then`, `gives`, `shows`, `keeps`, `because`. Asked right after the problem.
```yaml
- when: compute sequence
  caller: collatz user
  request: {start: 7}
  then: shows the sequence
  gives: [7, 22, 11, 34, 17, 52, 26, 13, 40, 20, 10, 5, 16, 8, 4, 2, 1]
  shows: {graph: "the sequence, marking the largest, 52"}
  keeps: the run, appended to the result log
  because: 7 reaches 1 in 16 steps, within the default step budget of 1000
- when: compute sequence
  caller: collatz user
  request: {start: 0}
  then: refused
  shows: {message: Enter a positive integer.}
  keeps: nothing
  because: 0 is not a positive whole number
- when: compute sequence
  caller: collatz user
  request: {start: 27, step budget: 50}
  then: stopped by the step budget
  shows: {note: the step budget of 50 was reached, last number: 566, graph: "the 51 numbers so far, marking the largest, 1780"}
  keeps: nothing
  because: 27 needs 111 steps to reach 1
- when: compute sequence
  caller: collatz user
  request: {start: 1}
  then: shows the sequence
  gives: [1]
  shows: {graph: "one point, marking the largest, 1"}
  keeps: the run, appended to the result log
  because: 1 is already 1, so the sequence takes no steps
- when: compute sequence
  caller: collatz user
  request: {start: "-3"}
  then: refused
  shows: {message: Enter a positive integer.}
  keeps: nothing
  because: the entry is not a positive whole number
- when: compute sequence
  caller: collatz user
  request: {start: "7.5"}
  then: refused
  shows: {message: Enter a positive integer.}
  keeps: nothing
  because: the entry is not a positive whole number
- when: compute sequence
  caller: collatz user
  request: {start: abc}
  then: refused
  shows: {message: Enter a positive integer.}
  keeps: nothing
  because: the entry is not a positive whole number
- when: compute sequence
  caller: collatz user
  request: {start: ""}
  then: refused
  shows: {message: Enter a positive integer.}
  keeps: nothing
  because: the entry is not a positive whole number
- when: compute sequence
  caller: collatz user
  given: the sequence returns to a number it has already seen
  request: {start: a start whose sequence loops}
  then: stopped by a loop
  shows: {note: Loop detected.}
  keeps: nothing
  because: no real start is known to loop, so the run tests this case with a planted defect
- when: compute sequence
  caller: collatz user
  request: {start: 7, step budget: 0}
  then: refused
  shows: {message: Enter a positive integer.}
  keeps: nothing
  because: the step budget is not a positive whole number
- when: compute sequence
  caller: collatz user
  request: {start: 7, step budget: -5}
  then: refused
  shows: {message: Enter a positive integer.}
  keeps: nothing
  because: the step budget is not a positive whole number
- when: compute sequence
  caller: collatz user
  request: {start: 7, step budget: "7.5"}
  then: refused
  shows: {message: Enter a positive integer.}
  keeps: nothing
  because: the step budget is not a positive whole number
- when: compute sequence
  caller: collatz user
  request: {start: 7, step budget: abc}
  then: refused
  shows: {message: Enter a positive integer.}
  keeps: nothing
  because: the step budget is not a positive whole number
- when: compute sequence
  caller: collatz user
  request: {start: " 7 "}
  then: shows the sequence
  gives: [7, 22, 11, 34, 17, 52, 26, 13, 40, 20, 10, 5, 16, 8, 4, 2, 1]
  shows: {graph: "the sequence, marking the largest, 52"}
  keeps: the run, appended to the result log
  because: spaces at either end are trimmed
- when: compute sequence
  caller: collatz user
  request: {start: "007"}
  then: refused
  shows: {message: Enter a positive integer.}
  keeps: nothing
  because: the start must be plain digits that do not begin with 0
- when: compute sequence
  caller: collatz user
  request: {start: "+7"}
  then: refused
  shows: {message: Enter a positive integer.}
  keeps: nothing
  because: the start must be plain digits that do not begin with 0
- when: compute sequence
  caller: collatz user
  request: {start: "7,000"}
  then: refused
  shows: {message: Enter a positive integer.}
  keeps: nothing
  because: the start must be plain digits that do not begin with 0
- when: compute sequence
  caller: collatz user
  request: {start: "1e3"}
  then: refused
  shows: {message: Enter a positive integer.}
  keeps: nothing
  because: the start must be plain digits that do not begin with 0
- when: compute sequence
  caller: collatz user
  request: {start: "9007199254740991"}
  then: "stopped, number too large"
  shows: {note: Number too large to continue., last number: 9007199254740991}
  keeps: nothing
  because: the start is odd, and its first step would pass 9,007,199,254,740,991
- when: compute sequence
  caller: collatz user
  request: {start: "100000000000000000000"}
  then: "stopped, number too large"
  shows: {note: Number too large to continue.}
  keeps: nothing
  because: the start is already past 9,007,199,254,740,991, so no run starts
- when: compute sequence
  caller: someone else
  request: {start: "7"}
  then: refused
  shows: {note: Not authorized.}
  keeps: nothing
  because: only the exact name collatz user may run compute sequence, and the name is checked first
- when: compute sequence
  caller: ""
  request: {start: "7"}
  then: refused
  shows: {note: Not authorized.}
  keeps: nothing
  because: only the exact name collatz user may run compute sequence, and the name is checked first
- when: compute sequence
  caller: Collatz User
  request: {start: "7"}
  then: refused
  shows: {note: Not authorized.}
  keeps: nothing
  because: only the exact name collatz user may run compute sequence, and the name is checked first
- when: compute sequence
  caller: " collatz user "
  request: {start: "7"}
  then: refused
  shows: {note: Not authorized.}
  keeps: nothing
  because: only the exact name collatz user may run compute sequence, and the name is checked first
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
fields: `value`, `types`, each value's type; `by`, `from`, `reads_only`, `budget`, `outcomes`
```yaml
- value: [sequence, largest value]
  types: {sequence: list of whole_number, largest value: whole_number}
  by: work out the sequence
  from: [start, step budget]
  reads_only: its inputs
  budget: {default_steps: 1000, request_may_set: true, maximum_steps: unlimited}
  outcomes: [reaches 1, step budget runs out, loop detected, number too large]
```

### C-3 · effect · What does the domain write out that it never reads back?
`many` · seeds `DBCS` · traces `6c` §6 (its effects are enumerable), CP-8
fields: `effect`, `by`, `after`, `writes`, each field with its `type` and what it `means`; `reads`, `mode`, `removed_by`, `when_it_fails`
```yaml
- effect: append to the result log
  by: append the run
  after: shows the sequence
  writes:
    start: {type: whole_number, means: "the whole number used, after trimming spaces"}
    step budget: {type: whole_number, means: "the budget used, 1000 when left empty"}
    sequence: {type: list of whole_number, means: the sequence}
    largest value: {type: whole_number, means: its largest value}
  reads: nothing, not even the clock
  mode: append only, repeats included; never changes or removes an entry
  removed_by: a person, by hand
  when_it_fails: {outcome: shows the sequence, shows: Result not saved.}
```

## M. Asked by the machine

### M-1 · binding · Where does a capability run, or keep its state?
`many` · seeds `DBRB` · traces `3d`
fields: `capability`, `place`. Answer only when the machine asks. `[]` means it has not asked.
```yaml
~
```

## T. Terms

### T-1 · terms · What does each term the domain uses mean?
`many` · seeds the names in every kind · traces `industry`
fields: `term`, `means`. The worker adds a term when the designer first uses it, and the designer confirms its meaning.
```yaml
- {term: start, means: the whole number a person enters}
- {term: sequence, means: "the numbers from the start down to 1, each one step after the one before"}
- {term: step, means: "one use of the Collatz rule, which halves an even number, and triples an odd number and adds 1"}
- {term: step budget, means: "the most steps one request may take. A person may enter any step budget, with no upper limit. When they leave it empty, the step budget is 1000"}
- {term: collatz user, means: "the only actor who may run compute sequence: a person who types exactly collatz user in the page's name field"}
- {term: result log, means: "the record of each run that reaches 1, kept for support staff, append only, and cleaned up by hand"}
- {term: largest value, means: "the biggest number in a sequence. The graph marks it"}
- {term: loop, means: a sequence that comes back to a number it has already seen}
- {term: number too large, means: "a number above 9,007,199,254,740,991, the largest whole number the platform holds"}
- {term: name, means: "the name a person declares in the page's name field. Only collatz user, exactly, may run compute sequence"}
```

## X. Open and parked

### X-1 · open · Which questions wait on someone?
`many` · seeds nothing, and refuses what it blocks · traces `industry`
fields: `asks`, `waits_on`, `blocks`
```yaml
- asks: >-
    What do support staff need from the platform to run the domain, such as a console log for
    troubleshooting: what it records, and how long it is kept?
  waits_on: the collatz designer
  blocks: [P-4]
```

### X-2 · parked · What did the designer say that belongs to a later question?
`many` · seeds nothing · traces `industry`
fields: `said`, the designer's own words; `for`, the question it waits for. The worker tells the designer when it parks an item, and brings it back when that question comes up.
```yaml
- said: >-
    Any one can review the result log as part of its output data/collatz_conjecture/
  for: M-1
```

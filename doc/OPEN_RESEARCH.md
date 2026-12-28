# Open research

## How large must the vocabulary be?

How many independent concerns does a governed system have? The model answers with a test, and the
number depends on what the test is applied to.

**A kind is redundant when the rest of the specification settles it.** Take two valid
specifications that agree on every other kind and link. If they must also agree on this kind, the
others settle it, and the kind adds nothing. If two valid specifications agree everywhere else and
differ on this kind, the kind carries a decision of its own.

For example, narrow one grant so that a receiver refuses a start it used to accept. Keep the
workflow, its ingress and its event unchanged. The two releases hold the same number of artifacts
of every kind, and they differ in who may start the workflow. So the grant carries its own
decision, and a count of artifacts cannot see it.

**Test removals together, and rebuild what each one removes.** Suppose a specification records
both "this workflow owns this decision" and its exact inverse, "this decision is owned by this
workflow". Each settles the other, so a one-at-a-time test calls both redundant. One of them must
stay, because the owner can change. So each proposed reduction comes with a rebuild: a way to
reconstruct the removed declarations from the ones kept, checked across the whole target class. The
rebuild keeps authority, change ownership, histories and what each verifier sees. After each
removal, the analysis works out again what depends on what. A bounded search can find a
counterexample. When it finds none, the general claim stays open.

Two vocabularies can say the same things in different words, and their sizes can differ. So the
model looks for a smallest vocabulary for a stated class, and expects to find more than one.

**Dimensions are a view of the model, not a layer of it.** A specification with typed links can be
laid out as a table with one column for each kind of link. With fixed sets of workflows and events,
one column can hold the whole activation relation: which event may start which workflow. Another
column can hold the grants. Rules then limit which combinations may appear. That layout keeps the
links. Replacing each column by a count loses them. The right columns depend on what the analysis
must keep.

So the model uses the layers to say what is being studied, and a **named view** to measure
inventory, variation or coverage. Each named view states its scope and what it leaves out. The five
layers, the three tracks and the number of independent concerns answer three different questions.

**State the class without the vocabulary.** "Every system RI-2 can express" makes the test
circular. State the class in business terms instead. A first candidate: systems with explicit
business responsibilities, governed changes of state, independently authorized interactions and
checkable obligations, including refusals, failures and recovery. A system in the class that the
vocabulary can express only through an unwritten convention is a counterexample. A business
decision hidden inside a component or in free text does not count as expressed.

**Artifact counts measure coverage.** How many artifacts of each kind a store holds shows which
kinds the examples use. A kind with no artifacts marks a gap in the examples, and is no reason by
itself to retire the kind. Several kinds that always appear once per workflow are still separate
when each carries its own decision.

Five experiments apply the test.

| Experiment | What it does | What a result shows |
|---|---|---|
| Vary one decision | Change one grant, one component or one evidence obligation, and hold everything else fixed | A valid pair that differs in one decision shows that decision is independent |
| Seek a rule that derives a kind | Propose a rule that works out one kind from the others, then look for two valid specifications that break it | One such pair disproves the rule |
| Merge or remove a kind | Translate the examples into the smaller vocabulary and back. Compare authority, ownership, allowed histories, refusals and evidence | A lost distinction names what the smaller vocabulary cannot keep |
| Join two complete domains | Compose them with delegation, revocation, retries and partial failure | An obligation with no home shows a missing link, rule or concern |
| Try an unfamiliar system | Apply the fixed vocabulary to a workload chosen in advance, such as providers leaving a health care federation while patient records stay available | A counterexample narrows the class or calls for an extension |

The number of independent concerns is open. No count of kinds, codes or artifacts gives it, and no such
count enters the standard on its own.

## Can a few checks and proofs show that every rule holds?

### Our motivation

**Tests show the cases that ran.** Evidence shows what happened in each run. Neither one speaks for an
ordering, a crash or a retry that nobody has tried. We want to say that a system does what its
specification says in every possible case, and to say what that statement rests on.

**The standard defines the goal.** Its `1b` §2.10 calls a system a *correct implementation* when three
claims hold under stated premises:

- the specification allows only histories that satisfy the rules;
- the real system produces only histories the specification allows;
- every trigger reaches an ending.

Its `7a` §7.6 says what a checked proof must state. Neither says how to find the proofs.

**RI-2 has the rules, and one checked proof.** `catalogs/MODEL_RULES.md` lists 122 rules. Construction
alone settles 46 of them. `proofs/OneOrder.lean` proves for any number of runs that at most one live record
holds a unique value, and it serves `invariants_hold`. `proofs/PREMISES.md` ties each of its premises to a law or
a test, and the regression checks those ties. Two more rules name a proof as part of what shows them,
`delivery_settles` and `order_per_record`. Tests alone support both today.

**A proof for each rule and each domain would cost too much.** Many rules share a form, and every
domain runs on one platform. So one proof about the platform might serve every domain that meets its
premises. The question is how far that reuse goes.

### Our approach

**1. Classify the 122 rules.** Each rule keeps its name, and each requirement keeps its identifier. The
catalog already gives a rule's subject and the stage or means that shows it. The classification adds two
answers.

| Question | Answers |
|---|---|
| What does the rule judge? | The specification, one step, a stretch of history, or several histories compared |
| What does it promise? | **Safety**: something wrong never happens. **Progress**: something required does happen |

One rule may make several promises, and each needs its own support. `delivery_settles` makes three:

| Promise | Sort |
|---|---|
| Each delivery takes effect or is parked | Progress |
| No event takes effect twice at one path | Safety |
| Each parked delivery names a party who answers for it | Safety |

**2. Find the gaps.** Start from the rules, never from the 174 conditions that RI-2's constitutions hold.
The conditions show only what RI-2 can already express, so they would hide the hardest rules. For each
promise, record what supports it now: a check, a test, a search, a proof or nothing.

**3. Prove `order_per_record` next.** The uniqueness proof sets the method: a searched model, a checked
argument, and a list of premises. The rule says that events about one record take effect in the order
they committed. For events `e1` and `e2` about one record that both take effect at start path `p`:

```text
commit(e1) < commit(e2)  ⇒  effect_p(e1) < effect_p(e2)
```

The formula speaks of effects, because the platform may try a delivery many times. It also holds in a
system that delivers nothing, so it needs the progress promise of `delivery_settles` beside it.

- **Model** the trail, the cursor, the retry, the crash, the parked delivery and its release.
- **Search** every order of a few events, paths and crashes. A counterexample costs least here.
- **Prove** the rule for any number of events.
- **Connect the proof to RI-2.** Name each premise and the check or test that establishes it, such as
  "a delivery and its cursor commit together".
- **Show that the proof can fail.** Remove a premise, and the search must find a broken order.

**4. Then prove `delivery_settles`.** It adds progress, and it needs premises about the world: the
platform keeps running, and somebody releases what is parked.

**5. Look for what the three proofs share.** Reuse is shown when a second domain, or a second rule, uses a
proof by meeting its premises alone.

### One question the pilot must settle first

**RI-2 and the standard name different things.** The standard promises order to each *start path* (`3g` §7).
RI-2's catalog says *receiver*, and its listener keeps one cursor for all the paths of a workflow. So a parked
delivery holds back more in RI-2. The standard holds back later events about the record on the same path. RI-2
holds them back on every path of that workflow.

### When it is done

The work succeeds when it gives a table of the 122 rules with the support for each promise, and a second checked
proof whose premises RI-2 checks in every release. It fails usefully if the proof cannot be connected to
the running platform, because that shows what the platform must declare.

**What it leaves alone.** The work waits until RI-2 is public. It adds no kind, no requirement and no
runtime machinery. The standard changes only where the work finds a gap in it.

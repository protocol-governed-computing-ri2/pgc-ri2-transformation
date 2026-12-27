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

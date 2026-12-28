# Proofs

A test shows the cases it ran. This folder holds what RI-2 can say about every case: one checked proof, and two
models that a search covers up to a stated size.

| File | What it shows | How far it reaches |
|---|---|---|
| `OneOrder.lean` | At most one live record holds a unique value, however runs overlap. A value that nobody holds can be taken again | Any number of records, values and commits |
| `OneOrder.tla` | The same rule, for a shop whose orders hold units | 2 units, 3 orders and 3 overlapping runs |
| `TwoChanges.tla` | A request that makes two outside changes makes each at most once, hides none, and names each one in its outcome | 3 attempts and 3 values of the fact that the run decides on |
| `PREMISES.md` | What the proof takes as true, and the law or the test that establishes each premise in RI-2 | Every release |

## What the proof means for RI-2

A proof speaks about a model. It speaks about RI-2 only while its premises hold there. `PREMISES.md` names seven. Three are
facts about a domain's declarations, and construction checks them in every release (law S11). The other four are facts about the
platform's commit. Tests of the runtime show them, and law K2 stands behind one of them too.

**What stays open.** The proof leaves out a condition that joins several records. No proof yet covers the delivery or the order of events: tests alone support those rules.

## Check it again

**The proof.** Install Lean 4.37.1 and run this in the folder:

```sh
lean OneOrder.lean
```

Lean accepts the file when it reports no error. It then prints the axioms that three of the theorems rest on. The file also plants two
defects, and shows that each one breaks a premise and lets two orders share a unit.

**The models.** Get Java and the TLA+ tools (`tla2tools.jar`, 1.8.0), and choose a work folder outside the repository:

```sh
bash search.sh <java> <tla2tools.jar> <work folder>
```

The script searches twelve cases. Three are sound, and the search must find no error in them. Nine have a planted defect, and
the search must break each one. The names of the sound cases end in `_sound`.

**The premises.** From the workspace root:

```sh
python3 -I pgc-ri2-transformation/tools/lanes/check_premises.py . pgc-ri2-transformation/catalogs/COHERENCE_LAWS.md
```

Add `--lean <lean>` to run the proof through Lean in the same step. The regression runs this check. It runs neither Lean nor the search. It refuses a changed proof until someone checks the proof with
Lean and records its new digest in `PREMISES.md`.

# The premises of each proof

A proof speaks about the model. It covers a release only while each of its premises holds there. This
list names, for each premise, the law or the test that establishes it. `check_premises.py` refuses the
list when a law or a test it names is gone, when the proof takes a premise the list leaves out, or when the
proof's file has changed since Lean checked it.

After a change to the proof, run `lean OneOrder.lean` with the version named here, then write the new digest.

```yaml
proofs:
  - proof: OneOrder.lean
    claim: "At most one live record holds a value, in every history of overlapping runs, deletes included. A value nobody holds can be taken again"
    serves: invariants_hold
    checked_with: "Lean 4.37.1"
    sha256: "75674630da890a4dd2c0bc34fcd4779822f982119814adb7cb84d1588a3c8b76"
    left_open: "A condition that joins several records"
    premises:
      - {premise: starts_holding, says: "A new record starts in a state that holds its value", laws: [S11]}
      - {premise: live_holds, says: "Every state the rule calls live holds the value", laws: [S11]}
      - {premise: no_return, says: "No transition leads from a state that gave the value up to one that holds it", laws: [S11]}
      - {premise: declared_move, says: "A commit takes only a declared transition", laws: [K2], tests: ["runtime: a run makes only the changes its operation declares"]}
      - {premise: state_as_read, says: "A commit finds the record in the state the run read", tests: ["runtime: a commit after another runs commit writes nothing"]}
      - {premise: value_is_free, says: "A commit finds no other record that holds the value", tests: ["runtime: the database refuses two records that share a unique value"]}
      - {premise: value_is_freed, says: "A record that leaves its holding states, takes another value or goes frees the old value", tests: ["runtime: a record frees its unique value when it leaves the states that hold it", "runtime: a record that takes another value or goes frees the old one"]}
```

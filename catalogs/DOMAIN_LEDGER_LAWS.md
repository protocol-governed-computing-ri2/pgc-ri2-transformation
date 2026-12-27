# DOMAIN_LEDGER_LAWS

The laws a domain ledger's answers must meet across questions, where no kind definition can judge
them. A kind definition judges the model view: record types, relation types and the intent of each workflow. These laws judge
answers that never become a model: result classes, bindings, messages, and who C-1 says takes each
transition.

The ledger checker applies each law to the ledger's answers (`check_ledger.py check --laws`), and reports
a breach under `laws`, naming the questions to fix. Each law is a condition in the condition
language (`design/4c_design_condition_language.md`). Its subject `x` holds `answers`, a mapping from each
question to its answer, so `get(x, "answers.O-1")` reads O-1.

| Law | A ledger meets it when |
|---|---|
| K3 | Every outcome an operation declares has a result class in B-6 |
| K5 | Once the machine asks M-1, every operation that changes state, and every C-3 effect, has a capability bound in M-1 |
| K8 | An operation never refuses on a record whose identity holds the identity of another record it creates and refuses on, compared at least as loosely. The smaller identity always answers first, so the larger refusal is never reached |
| K11 | C-1 names the operation that takes each transition, and that operation's `affects` names the same two states. The two answers agree both ways: the record type then lists the move, and the workflow claims it |
| K7 | Each M-1 binding of an operation that keeps its state in the domain's records places it in `domain_records` |
| B-6 | Every sentence B-6 `says` belongs to one of its operation's result classes |
| P-3 | Every message a person sees has a source: a B-5, B-9 or O-2 `refuses_with`, or a B-6 `says`. A message may add words after its source |
| S1 | A change operation that keeps its record writes neither the key of the record it changes nor a field with the role identity. It writes each input named after a field, each field it copies and each field it erases. A change into a final state may erase the key, as forgetting a person does, and the record then leaves the view it keys |
| E1 | Each operation announces exactly one event in O-4 (D-77). An event that carries nothing takes the name of one of its operation's outcomes, the only outcome it announces on (D53) |

## Machine block

```yaml
ledger_laws:
  - condition: ledger_law_breached
    over: block
    question: O-1, B-6
    each: 'flatten(as_list(get(x, "answers.O-1")).map(op, as_list(get(op, "outcomes")).map(o, {"operation": op.operation, "outcome": o})))'
    check: 'as_list(get(x, "answers.B-6")).exists(b, b.operation == it.operation && it.outcome in keys(get(b, "result_classes")))'
    at: answers.O-1
    says: '"K3: " + it.operation + ": outcome " + it.outcome + " has no result class in B-6"'
  - condition: ledger_law_breached
    over: block
    question: M-1
    when: 'size(as_list(get(x, "answers.M-1"))) > 0'
    each: 'flatten([as_list(get(x, "answers.O-1")).filter(op, size(keys(get(op, "affects"))) > 0).map(op, op.operation), as_list(get(x, "answers.C-3")).map(e, get(e, "by"))])'
    check: 'as_list(get(x, "answers.M-1")).exists(m, get(m, "capability") == it)'
    at: answers.M-1
    says: '"K5: " + string(it) + " changes what the domain keeps, and M-1 binds no capability for it"'
  - condition: ledger_law_breached
    over: block
    question: O-1, C-1
    let:
      - name: states
        value: 'as_list(get(x, "answers.C-1"))'
      - name: refused
        value: 'flatten(as_list(get(x, "answers.O-1")).map(op, (get(op, "refuses") == null ? [] : keys(op.refuses)).filter(o, op.refuses[o] in states.map(s, get(s, "state")) && get(op, "affects." + op.refuses[o]) != null && get(op, "affects." + op.refuses[o] + ".from") == null && as_list(lookup(states, "state", op.refuses[o], "identity")) == lookup(states, "state", op.refuses[o], "identity")).map(o, {"operation": op.operation, "outcome": o, "ids": lookup(states, "state", op.refuses[o], "identity"), "loose": lookup(states, "state", op.refuses[o], "same_when") == "ignoring case and repeated spaces"})))'
    each: 'refused'
    check: '!refused.exists(e, e.operation == it.operation && e.outcome != it.outcome && e.ids.all(f, f in it.ids) && (e.loose || !it.loose))'
    at: answers.O-1
    says: '"K8: " + it.operation + ": " + it.outcome + " is never reached, because the identity it refuses on holds the identity of another refusal, which answers first"'
  - condition: ledger_law_breached
    over: block
    question: C-1, O-1
    each: 'flatten(as_list(get(x, "answers.C-1")).map(st, as_list(get(st, "lifecycle.transitions")).map(t, {"state": st.state, "from": get(t, "from"), "to": get(t, "to"), "by": get(t, "by")})))'
    check: 'as_list(get(x, "answers.O-1")).exists(op, get(op, "operation") == it.by && get(op, "affects." + it.state + ".to") == it.to && (it.from == get(op, "affects." + it.state + ".from") || it.from in as_list(get(op, "affects." + it.state + ".from"))))'
    at: answers.C-1
    says: '"K11: C-1 says " + string(it.by) + " takes " + it.state + " from " + (it.from == null ? "nothing" : string(it.from)) + " to " + string(it.to) + ", and the affects of that operation says otherwise"'
  - condition: ledger_law_breached
    over: block
    question: C-1, O-1
    let:
      - name: states
        value: 'as_list(get(x, "answers.C-1"))'
    each: 'flatten(as_list(get(x, "answers.O-1")).map(op, keys(get(op, "affects")).filter(n, n in states.map(s, get(s, "state")) && (get(op, "affects." + n + ".from") != null || get(op, "affects." + n + ".to") != null)).map(n, {"operation": op.operation, "state": n, "from": size(as_list(get(op, "affects." + n + ".from"))) > 0 ? as_list(get(op, "affects." + n + ".from")) : [get(op, "affects." + n + ".from")], "to": get(op, "affects." + n + ".to")})))'
    check: 'it.from.all(f, as_list(get(lookup(states, "state", it.state, "lifecycle"), "transitions")).exists(t, get(t, "by") == it.operation && get(t, "from") == f && get(t, "to") == it.to))'
    at: answers.O-1
    says: '"K11: " + it.operation + " moves " + it.state + " to " + string(it.to) + ", and C-1 names no such transition by it"'
  - condition: ledger_law_breached
    over: block
    question: M-1
    each: 'as_list(get(x, "answers.M-1")).filter(m, as_list(get(x, "answers.O-1")).exists(op, op.operation == get(m, "capability")) && !as_list(get(x, "answers.C-6")).exists(c, get(c, "operation") == get(m, "capability")))'
    check: 'get(it, "place") == "domain_records"'
    at: answers.M-1
    says: '"K7: " + string(get(it, "capability")) + " keeps its state in the domain records, and M-1 places it in " + string(get(it, "place"))'
  - condition: ledger_law_breached
    over: block
    question: B-6
    each: 'flatten(as_list(get(x, "answers.B-6")).map(b, keys(get(b, "says")).map(o, {"operation": b.operation, "outcome": o, "classes": keys(get(b, "result_classes"))})))'
    check: 'it.outcome in it.classes'
    at: answers.B-6
    says: '"B-6: " + it.operation + ": says " + it.outcome + ", which is not one of its result classes"'
  - condition: ledger_law_breached
    over: block
    question: P-3
    let:
      - name: sources
        value: 'flatten([as_list(get(x, "answers.B-5")).map(i, string(get(i, "refuses_with"))), as_list(get(x, "answers.B-9")).filter(i, get(i, "refuses_with") != null).map(i, i.refuses_with), as_list(get(x, "answers.O-2")).map(i, string(get(i, "refuses_with"))), flatten(as_list(get(x, "answers.B-6")).map(b, values(get(b, "says"))))])'
    each: 'flatten(as_list(get(x, "answers.P-3")).map(i, as_list(get(i, "messages"))))'
    check: 'sources.exists(s, it == s || starts_with(it, s + " "))'
    at: answers.P-3
    says: '"P-3: message " + it + " has no source: no B-5, B-9 or O-2 refuses_with and no B-6 says gives it"'
  - condition: ledger_law_breached
    over: block
    question: O-1, O-4
    each: 'as_list(get(x, "answers.O-1")).map(op, {"operation": op.operation, "events": size(as_list(get(x, "answers.O-4")).filter(e, get(e, "operation") == op.operation))})'
    check: 'it.events == 1'
    at: answers.O-4
    says: '"E1: " + it.operation + " announces " + string(it.events) + " events, and an operation announces exactly one"'
  - condition: ledger_law_breached
    over: block
    question: O-1, O-4
    each: 'as_list(get(x, "answers.O-4")).filter(e, size(as_list(get(e, "carries"))) == 0)'
    check: 'as_list(get(x, "answers.O-1")).exists(op, op.operation == it.operation && as_list(get(op, "outcomes")).exists(o, o == it.event))'
    at: answers.O-4
    says: '"E1: " + it.operation + " announces " + it.event + ", which carries nothing and takes the name of none of its outcomes, so it never announces"'
  - condition: ledger_law_breached
    over: block
    question: O-1, C-1
    let:
      - name: states
        value: 'as_list(get(x, "answers.C-1"))'
    each: 'flatten(as_list(get(x, "answers.O-1")).filter(op, get(op, "does") == "change" && get(op, "thing") in states.map(s, get(s, "state")) && get(op, "affects." + op.thing + ".change") != "deleted").map(op, flatten([keys(get(op, "inputs")), keys(get(op, "affects." + op.thing + ".copies")), as_list(get(op, "affects." + op.thing + ".erases")).filter(f, f != lookup(states, "state", op.thing, "key") || !(get(op, "affects." + op.thing + ".to") in as_list(get(lookup(states, "state", op.thing, "lifecycle"), "final"))))]).filter(f, f in keys(lookup(states, "state", op.thing, "fields"))).map(f, {"operation": op.operation, "state": op.thing, "field": f, "fixed": f == lookup(states, "state", op.thing, "key") || get(lookup(states, "state", op.thing, "fields"), f + ".role") == "identity"})))'
    check: '!it.fixed'
    at: answers.O-1
    says: '"S1: " + it.operation + " writes " + it.field + ", which keys or identifies " + it.state + " and never changes"'
```

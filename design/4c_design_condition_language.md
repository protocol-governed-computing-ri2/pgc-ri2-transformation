# Design 4c — The Condition Language

A constitution states each cross-artifact rule as a condition in its `conditions` field. The
checker evaluates each condition and refuses a check that fails. A kind contract states the laws
for its kind in the same way. It uses `block` conditions over each artifact of that kind. An atomic
workflow's guards use the same language (design 3a §3). This document defines a small subset of the
Common Expression Language (CEL). Every expression in the subset is valid CEL.

## A condition

| Field | Required | Holds |
|---|---|---|
| `condition` | Yes | The condition the checker reports. A row's `refuses_when` names it |
| `over` | Yes | The scope and timing: `block` runs on each block in every admission round, `closure` runs once over the admitted closure, and `candidates` runs once over the admitted candidates |
| `kind` | No | The kind of artifact it ranges over. Without it, a `block` condition ranges over every block |
| `let` | No | Named expressions, evaluated in order. Each may use the ones before it |
| `when` | No | A precondition. The condition applies only where it is true |
| `each` | No | A list. The check runs once for each item, bound to `it` |
| `check` | Yes | What must hold. A false result gives one finding for each subject or item |
| `blame` | No | The identities the finding refuses. When omitted, the finding refuses the subject |
| `at` | Yes | The field path the finding names |
| `says` | Yes | An expression that builds the finding's message |

## What an expression can read

| Name | Holds |
|---|---|
| `x` | The subject: the block or artifact the condition ranges over |
| `it` | The current item of `each` |
| `admitted` | The admitted artifacts, keyed by identity |
| `vocab` | The kind vocabulary's declaration |
| `vocabulary_id`, `profile_id` | The identities of the vocabulary and the claimed profile |
| `proposed` | Every candidate block the proposal lists, admitted or not |
| `proposer` | The principal the proposal names in `proposed_by` (SM-13) |
| `built_in` | The conditions that the reader's code reports: the field language and construction steps |

## The subset

- **Values:** whole numbers, strings in single or double quotes, `true`, `false`, `null`, lists
  `[a, b]` and maps `{"k": v}`.
- **Reading:** a field `x.declaration`, an entry `list[0]` or `map[key]`, and `has(x.field)` to
  test that a field is present.
- **Operators:** `!`, `&&`, `||`, `==`, `!=`, `<`, `<=`, `>`, `>=`, `in`, `+` on numbers, strings
  and lists, `-`, `*`, `/`, `%`, and `c ? a : b`.
- **Macros:** `list.all(v, e)`, `list.exists(v, e)`, `list.filter(v, e)` and `list.map(v, e)`.
- **Functions:** `size`, `string`, `get(v, "a.b")` reads a path and gives `null` where any step is
  absent, `lookup(list, key, value, field)` reads the last entry whose `key` equals `value`, `keys`,
  `values`, `as_list`, `join`, `sorted`, `distinct`, `duplicates`, `count`, `flatten`, `upper`,
  `starts_with`, `identity_name`, `identity_namespace`, `references(declaration, skip)`, `artifacts(kind)`, and
  `reachable(edges, starts)`, which gives every value reached from `starts` along a list of
  `[from, to]` pairs, the starts first.
- **Matching text:** `text.matches(pattern)`, with a pattern from the subset below.

## Three rules of its own

- **`&&` and `||` evaluate left to right and stop early.** CEL lets an error on one side be
  absorbed by the other. This subset never needs that.
- **Any other error stops the checker as a fault.** A missing field, a wrong type or an unknown
  name never passes a check. A condition reads a block that may be malformed through `get`, which
  gives `null` instead of an error.
- **One evaluation runs at most 1,000,000 steps.** Each part of an expression that the evaluator reaches
  is one step. An evaluation that uses all of its steps faults, so no rule can run forever. Construction counts
  afresh for each subject a condition ranges over.

## The pattern subset

**`matches` searches the text for the pattern, as RE2 does.** A pattern matches anywhere in the
text unless `^` anchors its start or `$` anchors its end. It holds:

| Part | Means |
|---|---|
| A character | That character |
| `.` | Any character but a new line |
| `[a-z0-9]`, `[^0-9]` | One character in, or not in, the listed characters and ranges |
| `*`, `+`, `?` after a part | Zero or more, one or more, or zero or one of it |

Every pattern in the subset is valid RE2 and keeps the same meaning. Other syntax, such as
groups, alternation, counts in braces, or a backslash, faults. Both readers implement the subset
themselves, with no regular expression library, so they cannot drift apart.

`matches` takes text on both sides. Anything else faults.

## Domain rules

**A domain's rules use the same language.** The worker writes each rule in the ledger's `rule`
question, and the ledger checker (`tools/ledger/check_ledger.py`) checks it before anything is generated:

- **Typed inputs.** A rule reads only inputs its operation declares, and calls `matches` only on an
  input whose type is text. An authorization reads only the actor.
- **One evaluator.** A domain rule runs at construction, against its cases, and later at run time,
  against each request. Both use one evaluator, `pgc-ri2-conditions` in
  `pgc-ri2-snapshot/crates/conditions`, which construction and the runtime share (D25). Recording
  the evaluator's identity in each snapshot is still to do.

## The shared cases

`pgc-ri2-construction/tests/cel_cases.txt` holds the cases both readers must agree on: the
Collatz rules, the pattern subset, faults and the budget. `cargo test` runs them through the Rust
reader, and `python3 -I tools/tests/cel_cases.py ../pgc-ri2-construction/tests/cel_cases.txt` through the
Python one.

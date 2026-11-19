# The condition language

A constitution states each rule that spans artifacts as a condition, in its `conditions` field. The
checker evaluates each condition, and refuses where its check fails. This page fixes the language:
a small subset of the Common Expression Language (CEL). Every expression it accepts is valid CEL.

## A condition

| Field | Required | Holds |
|---|---|---|
| `condition` | Yes | The condition the checker reports. An invariant's `refuses_when` names it |
| `over` | Yes | When it runs: `block` on each block in every round of admission, `closure` once over the admitted closure, `candidates` once over the admitted candidates |
| `kind` | No | The kind of artifact it ranges over. Without it, a `block` condition ranges over every block |
| `let` | No | Named expressions, evaluated in order. Each may use the ones before it |
| `when` | No | A guard. The condition applies only where it is true |
| `each` | No | A list. The check runs once for each item, bound to `it` |
| `check` | Yes | What must hold. Each subject, and each item, where it is false gives one finding |
| `blame` | No | The identities the finding refuses. Without it, the finding refuses the subject |
| `at` | Yes | The field path the finding names |
| `says` | Yes | An expression that builds the finding's message |

## What an expression can read

| Name | Holds |
|---|---|
| `x` | The subject: the block or artifact the condition ranges over |
| `it` | The current item of `each` |
| `admitted` | The admitted artifacts, by identity |
| `vocab` | The kind vocabulary's declaration |
| `vocabulary_id`, `profile_id` | The identities of the vocabulary and the claimed profile |
| `proposed` | Every candidate block the proposal lists, admitted or not |
| `built_in` | The conditions the reader's own code reports: the field language's and construction's own steps |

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
  `starts_with`, `identity_name`, `references(declaration, skip)` and `artifacts(kind)`.

## Two rules of its own

- **`&&` and `||` evaluate left to right, and stop early.** CEL lets an error on one side be
  absorbed by the other. This subset never needs that.
- **Any other error stops the checker as a fault.** A missing field, a wrong type or an unknown
  name never passes a check. A condition reads a block that may be malformed through `get`, which
  gives `null` instead of an error.

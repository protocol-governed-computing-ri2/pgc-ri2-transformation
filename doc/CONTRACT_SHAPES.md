# Shapes for the capability and read-operation contracts

This document sets out the declaration shape of three kind contracts for review: `PBCT` platform
capability transform, `PBCS` platform capability side effect, and `PBRO` read operation. Each shape
uses only the kind contracts' field language, plus one new value type, `digest`. Once the shapes are
accepted, each becomes a `PPKC` artifact in `lanes/platform-policy/`.

The shapes follow option A for governed environment inputs: each non-deterministic capability
declares what it captures, and the environment profile declares no inputs (EE-5).

## What drives the shapes

| Rule | Shape that keeps it |
|---|---|
| A contract closes inputs, outputs, outcomes, effect and determinism (CP-2) | Five required fields, each closed |
| The kind fixes the effect disposition (CP-7) | `PBCT` is non-effecting and `PBCS` is effecting. Neither declares it |
| A transform never reaches an effect (CP-7) | A transform's `calls` may point only at transforms |
| A non-deterministic result is a captured input (CP-12, EV-18) | `determinism` is either `deterministic` or a list of what the capability captures |
| A binding names the component by digest (CP-9) | `binding.component` holds a `digest` |
| A read operation declares read or query (IN-4) | `class` is either `read` or a query with what it follows |
| A read operation answers one of four questions (IN-11) | `answers` names the question |

## `PBCT` — platform capability transform

```yaml
inputs:      {required: true, holds: field_definitions}
outcomes:
  required: true
  holds: list
  min_items: 1
  of: mapping
  fields:
    outcome: {required: true, holds: word}
    failure: {required: true, holds: yes_no}
    outputs: {required: true, holds: field_definitions}
determinism:
  required: true
  holds: either
  options:
    - {holds: fixed, value: deterministic}
    - holds: mapping
      fields:
        captures: {required: true, holds: list, min_items: 1, of: one_of, values: [clock, random, region, tier]}
calls:       {required: true, holds: list, of: reference, to_kind: platform_capability_transform}
binding:
  required: true
  holds: mapping
  fields:
    component: {required: true, holds: digest}
provenance:  {seed and checklist items, as in every platform contract}
```

## `PBCS` — platform capability side effect

The same fields as `PBCT`, with two changes:

- **`calls` may point at transforms and side effects.** It holds `either` of the two reference kinds.
- **`touches` names the state it reaches**, so every side effect names its state:

```yaml
touches:
  required: true
  holds: list
  min_items: 1
  of: mapping
  fields:
    state:  {required: true, holds: reference, to_kind: state_and_storage}
    access: {required: true, holds: one_of, values: [read, write, read_and_write]}
```

## `PBRO` — read operation

A read operation holds no code. The read tool answers it from the projections it names.

```yaml
answers:  {required: true, holds: one_of, values: [what_it_contains, what_governs_what, what_it_determined, what_it_is]}
class:
  required: true
  holds: either
  options:
    - {holds: fixed, value: read}
    - holds: mapping
      fields:
        follows: {required: true, holds: list, min_items: 1, of: one_of, values: [references, governed_by, supersedes, constituted_by]}
reads:    {required: true, holds: list, min_items: 1, of: reference, to_kind: projection_contract}
evidence: {required: true, holds: yes_no}
inputs:   {required: true, holds: field_definitions}
answer:   {required: true, holds: field_definitions}
provenance: {seed and checklist items}
```

## What follows from the shapes

1. **`NON_EFFECTING_STAYS_PURE` becomes a direct check.** A transform calls only transforms, so no
   chain of calls can reach an effect. The checker refuses a transform's call to a side effect and
   names this invariant. Its mutation case changes to "accept any capability kind in `calls`".
2. **`READ_SURFACE_SUFFICIENT` can become a refusal.** Construction refuses a closure whose read
   operations leave one of the four questions unanswered.
3. **The field language gains `digest`**: a SHA-256 digest written as 64 lowercase hex characters.
   `PPKC_KIND_CONTRACT_V0` and the checker both gain it.
4. **`PBST` needs its contract first**, because `PBCS.touches` points at state and storage.
5. **No capability can be admitted before its component exists**, because `binding` is required.
   Slice 1 drafts the contracts first, then each `PBCT` and `PBCS` once its component is built.
6. **`PPAD` takes captured inputs from `determinism.captures`.** The environment profile declares
   no inputs, and checklist item B-10 now seeds `PBCT` and `PBCS`.

## Questions for review

1. Is `clock`, `random`, `region` and `tier` the right closed set for `captures`? B-10 allows region
   and tier, and the answers that need a clock or a random value imply them. Adding a value takes a
   new contract version.
2. Should a read operation also name who may call it, or does the profile's `read_surface.openness`
   decide that alone?

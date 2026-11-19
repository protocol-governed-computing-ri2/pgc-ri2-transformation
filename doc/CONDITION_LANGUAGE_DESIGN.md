# Condition language — design note

The invariant compiler generates every invariant from a decision table. Each row still names a
condition, and checker code decides each condition, written twice: once in the Python checker and
once in the Rust construction. This note asks whether a small language can state those conditions
as data, so that the code holds no rules.

## What the language must cover

The checkers report about 35 conditions, in three groups.

| Group | Conditions | Decided by | The language |
|---|---|---|---|
| **A. Shape** | 9, such as an unregistered kind, a misfitting value, an unresolved reference | The field language, through one generic check | Already covered. Nothing to do |
| **B. Construction's own procedure** | About 9, such as a candidate that differs from the proposal, two candidates with one identity, a policy artifact among the candidates, a version raised with no new meaning | Code, by design: these are the steps of construction the standard fixes (GC, SN, SU) | Stays out. Code implements the procedure |
| **C. Rules across artifacts** | 17 | Bespoke code: about 210 lines of Python and 250 of Rust | The language's job |

That gives the boundary: **code implements construction's procedure, and artifacts state every
rule the procedure applies.**

## What the 17 rules need

Every rule in group C is built from a few moves:

- **Bind:** each block being checked, each artifact of a kind, the claimed profile, the vocabulary.
- **Follow:** read an identity in one artifact, and continue in the artifact it names.
- **Look up:** find an entry in a list by a key, such as the vocabulary's entry for a kind.
- **Collect:** gather one field's values across every artifact of a kind.
- **Test:** membership, subset, equality, count, uniqueness or disjointness, existence, both ends
  agreeing, and a condition that applies only when another holds.
- **Report:** say which artifact to refuse, and the message, built from the values found.

Rules run at one of three points. Four rules run on every block in each round of admission. Eleven
run once over the admitted closure. Two run over the admitted candidates.

## The 17 rules, translated

The table writes each rule as one expression that must hold, in the style of the Common Expression
Language (CEL). `b` is the block being checked, `x` the artifact a rule ranges over, `at(i)` the
admitted artifact with identity `i`, `all(k)` every admitted artifact of kind `k`, `vocab` the
vocabulary's declaration and `profile` the claimed profile.

| # | Condition | Pattern | Rule, as an expression that must hold |
|---|---|---|---|
| 1 | `governance_assertion_missing_where_kind_requires` | look up, when | `entry(vocab.vocabulary, b.kind).governance_assertion != "required" \|\| b.governed_by != "genesis"` |
| 2 | `authority_lacks_jurisdiction_over_subject` | follow, member | `at(b.authority).kind != "authority" \|\| b.kind in at(b.authority).jurisdiction.subjects` |
| 3 | `reference_outside_category_contract` | follow, look up, member, per item | for each `r` in `references(b)`: `category(at(r).kind) in rule(category(b.kind)).may_reference` |
| 4 | `governed_by_names_an_element_without_authority` | follow, look up, per item | for each `g` in `b.governed_by`: `rule(category(at(g).kind)).grants_authority == "grants_authority"` |
| 5 | `selected_projection_has_no_contract` | collect, subset | `profile.projections.all(p, p in all("projection_contract").map(c, c.projection))` |
| 6a | `projection_contract_misnamed_or_shared` | name, equal | `identity_name(x.identity) == upper(x.projection)` |
| 6b | the same condition | collect, unique | `all("projection_contract").filter(c, c.projection == x.projection).size() == 1` |
| 7 | `read_surface_reach_unstated` | when | `"interaction_boundary" in x.facilities \|\| x.read_surface.reach != "not_applicable"` |
| 8 | `invariant_form_and_evidence_disagree` | when, fields present | a refusal has the four observational cases and `refuses_when`. A property has neither, and has structural, comparative or derivational evidence |
| 9 | `authority_not_constituted` | equal, count | `x.constituted_by != x.identity && (x.constituted_by != "genesis" \|\| all("authority").filter(a, a.constituted_by == "genesis").size() == 1)` |
| 10 | `two_authorities_claim_one_decision` | disjoint | every other authority `y`: `x.decisions.all(d, !(d in y.decisions))` |
| 11 | `profile_authority_governs_its_own_subjects` | collect, none | `!candidates.exists(c, c.authority == profile.authority)` |
| 12 | `vocabulary_and_registry_disagree` | unique, prefix, subset, count, follow | six expressions over `vocab`: kinds unique, codes unique, each code starts with its lane's prefix, every registry kind listed, every kind registered once, each registered contract is for its kind |
| 13 | `governing_relation_ends_disagree` | both ends agree | four pairs: constitution and invariant, environment profile and platform profile, kind contract and registry, kind contract and vocabulary |
| 14 | `classification_misses_the_evidence_floor` | keys, equal | four expressions comparing the classification's rows with the floor's field definitions |
| 15 | `obligation_without_assertion` | collect, subset | `x.obligations.all(o, o in all("platform_invariant").map(i, i.requirement).flatten())` |
| 16 | `read_surface_leaves_a_question_unanswered` | when, collect, exists | when the profile selects the inspection read surface, the read operations answer the four questions, and one answers about a named artifact |
| 17 | `placement_role_outside_environment` | follow, subset | for each governing environment profile `e`: `x.roles.all(r, r in e.allows_roles)` |

**No rule escapes.** Each one is a short expression over the admitted set. Three need a helper
the language must supply: `references(b)` lists the identities in a declaration outside its trace
fields, `category(kind)` and `rule(category)` read the vocabulary, and `identity_name` strips the
namespace, the code and the version from an identity.

**Two rules belong in the field language instead.** Rules 7 and 8 test one artifact's own fields:
when one field holds a value, another must or must not appear. A conditional definition in the
field language, "required when", states them where the shape is already stated.

## Two ways to build it

| | Our own data language | An existing expression language (CEL) |
|---|---|---|
| A rule reads as | YAML mappings, such as `subset: {items: x.roles, of: e.allows_roles}` | One expression, as in the table above |
| Evaluator code | About 250 lines in each reader, written by us | Close to none. CEL has maintained implementations for Python and Rust |
| Dependencies | None | One library in each reader |
| Agreement between readers | Ours to guarantee, as today | Rests on two third-party implementations of one specification |
| Determinism | Ours to guarantee | CEL is non-Turing-complete and side-effect free by design, and widely used for exactly this kind of policy rule |
| Reader for people | Verbose | Compact, readable by engineers |

The rule data adds about as many lines as the bespoke code it removes, either way. So the gain for
the platform alone is not line count. The gains are:

- **Rules leave the code.** The architecture's rule "code holds no rules" becomes true.
- **Both readers read one rule.** Today a rule is written twice and kept equal by parity tests.
- **A new rule costs no code**, while it fits the language. Domain rules make this the main gain.

## Where the rules live

A condition serves several rows, sometimes across constitutions, so it needs exactly one home. The
constitution whose requirement the condition serves first holds its definition, in a new
`conditions` field. A check then confirms that every row's `refuses_when` names either a built-in
condition from groups A and B, or a condition exactly one constitution defines.

## Step 2 results: the Python checker

The Python checker now reads all 17 rules as data. The rules live in 30 entries across ten
constitutions, each in the constitution whose invariant names its condition. The decision was a CEL
subset with our own small evaluator, `tools/condition_language.py`, defined in
`doc/CONDITION_LANGUAGE.md`.

| Measure | Result |
|---|---|
| Parity with the unchanged, hand-written Rust | 31 of 31 cases, byte for byte |
| A rule broken in data | Parity fails on exactly the case that rule refuses |
| Python rule code removed | 238 lines, with 47 lines of wiring added |
| Evaluator added | 366 lines, with no dependency |
| Rule data and prose added to constitutions | 414 lines |
| Rules a planted defect exercises | 11 of 17. Rules 2, 4, 5, 10, 11 and 12 refuse no planted case yet |

Two changes came with it. Both readers now print each file's findings sorted, so the order in which
rules run stops mattering. A rule that cannot be evaluated stops the checker as a fault.

The snapshot format caught one mistake. Three rules first wrote `check: 'false'`, so that every item
of `each` became a finding. The canonical form refuses the word `false`, because a YAML reader could
take it as a boolean, and sealing failed. Each of those rules now states a real check over every
item, which also reads better: `check: 'it in x.declaration.vocabulary.map(e, e.kind)'`.

## Step 3 results: both readers

Six new planted defects now exercise the six rules no case reached before, so every one of the 17
rules refuses a planted case. The Rust construction then gained the same evaluator,
`src/conditions.rs`, and lost its hand-written rules.

| Measure | Result |
|---|---|
| Parity, both readers evaluating the same rule data | 37 of 37 cases |
| A rule broken in data | Both readers stop refusing it, and the planted case fails |
| Rust rule code removed | 365 lines, with 46 lines of wiring added |
| Rust evaluator added | 742 lines, with no dependency |
| Genesis identity | Unchanged by the move: the rules are the same data |

**Code now holds no rule that spans artifacts.** Each reader keeps the field language, the steps of
construction, and one evaluator. A new rule is an entry in a constitution, and costs no code in
either reader.

**One consequence to know.** A snapshot is judged by its own policy. The two snapshots sealed
before this change hold constitutions without conditions, so acceptance and any change against them
apply none of the 17 rules. The branch's genesis carries the conditions, and replaces them once the
review closes.

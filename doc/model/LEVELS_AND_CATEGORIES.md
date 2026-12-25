# Levels and categories

This note gives each kind its level (design 1a §2.6), tests the six semantic categories against
every link the artifacts use, and rules on the seven kinds that break the lane rule (matrix §6). It
is stage A3 of wave 0 in `MODEL_REALIGNMENT_PLAN.md`. It reads the same 424 artifacts as the atom
census, and it changes no artifact. Each ruling is a proposal for the owner.

## 1. Levels

| Level | What it holds | Artifacts in RI-2 |
|---|---|---|
| 3. How kinds are defined | The field language, and the six categories | `PPKC_KIND_CONTRACT`, the kind contract for kind contracts, which alone declares the field language. The categories sit inside `PPKV` |
| 2. Kinds | One definition per kind | The other 44 kind contracts, and the list of kinds in `PPKV` |
| 1. Artifacts | The declarations of one system | The other 378 artifacts |
| 0. Records and evidence | What runs produce | No kind in the vocabulary |

**Findings.**

| # | Finding | Proposal |
|---|---|---|
| LV1 | `PPKV` holds two levels: the list of kinds, at level 2, and the six categories, at level 3 | Move the categories into the kind contract for kind contracts, beside the field language. `PPKV` then holds level 2 alone |
| LV2 | The kind contract kind spans two levels. One of its 45 artifacts describes kind contracts themselves | Keep it. A language that describes itself needs one such fixed point. Mark that one artifact as level 3 |
| LV3 | Level 0 has no kinds. The evidential category exists, and no kind belongs to it. Records, event occurrences, execution records and determination records all have formats, set by the snapshot format and the runtime, and the vocabulary names none of them | Name the level 0 kinds in the vocabulary, as kinds that runs produce and nobody authors. An evidence obligation, at level 1, can then link to the records that settle its claim (matrix Q1) |

With these, every kind declares its level: 43 kinds at level 1, the kind vocabulary at level 2,
the kind contract at level 2 with one level 3 artifact, and the new level 0 kinds.

## 2. The categories, tested on every link

Each category in `PPKV` says which categories it may refer to, whether it carries authority and
how it stands toward execution.

| Category | May refer to | Authority | Execution |
|---|---|---|---|
| Definitional | Definitional | None | Does not run |
| Normative | Definitional, normative | Carries authority | Does not run |
| Contractual | Definitional, normative, contractual | None | Runs only as part of something else |
| Operational | Definitional, normative, contractual, operational | None | Runs |
| Participatory | Definitional, normative | None | Acts through an operational kind |
| Evidential | Definitional, operational, participatory, evidential | None | Produced by execution |

The artifacts use 38 kinds of link between two kinds. **36 obey the category rules. Two break
them, and both are links that construction cannot check today:**

| Link | From | To | How it is written | Why construction misses it |
|---|---|---|---|---|
| `DBAC.signs_in_through` | Participatory | Contractual | Free text | Text is never resolved |
| `FPMF.requests[].contract` | Normative | Contractual | Untyped identity | An untyped identity resolves with no kind check |

So the loose typing found in stage A2 hides two breaches of the category rules. Typing those links
(A2 findings S3 and S5) would make construction refuse both, unless the rules change first.

**Rulings.**

| Link | Ruling | Reason |
|---|---|---|
| The manifest names the contracts it permits | **Let a normative kind refer to a contractual kind** | A permission must name what it permits, and a contract is an interface. The rule's real protection stays: no normative kind may refer to an operational kind, so a rule never names an implementation |
| An actor names the contract it signs in through | **Move the sign-in from the actor to the security binding** | How the platform identifies a person belongs to the security facet of binding (design 1a §2.5, matrix Q4). The actor keeps who it is, and the binding says how it is recognized |

## 3. The seven lane exceptions

The candidate rule (design 1a §2.6): policy lanes admit definitional and normative kinds, and
behavior lanes admit contractual, operational and participatory kinds.

| # | Kind | Lane, category | Ruling | Reason |
|---|---|---|---|---|
| L1 | `PPPJ` projection contract | Platform policy, contractual | **Normative**, stays in policy | Its core is what a reader sees and what it leaves out on purpose (`carries`, `omits`, `refuses_when`). That is a rule about disclosure, so it governs the status facet (design 1a §2.7). Its `derivation` steps are the mechanism the read operations meet |
| L2 | `PBBG` budget | Platform behavior, normative | **Operational**, stays in behavior | The rule on resources already lives in the environment profile (`PPEP.resource`). The budget kind says how the platform enforces limits: deterministic budgets with a routable `BUDGET_EXHAUSTED` outcome. That is a mechanism. It settles part of matrix Q5: the profile states the rule, the budget kind enforces it, the transform declares its default, and the runtime binding records what was measured |
| L3 | `DBEV` domain event | Domain behavior, definitional | **Contractual**, stays in behavior | The event is a port of its atomic workflow (design 1a §2.7), and design 1a already calls it the event contract. Every port is then contractual: ingress, egress, event and service contract |
| L4 to L7 | `PEIB`, `PERB`, `DERB`, `DESB` | Binding lanes, contractual or operational | **A new binding category** (Section 4) | Binding gives a specification's names their meaning in an environment. It neither states rules nor runs, so neither borrowed category fits |

## 4. A draft binding category

| Property | Value | Reason |
|---|---|---|
| May refer to | Definitional, normative, contractual, operational, participatory | A grant names a workflow, an event, a service contract, a record type for a deadline, a constitution's condition and actors. A runtime binding names a transform or side effect |
| Authority | Start authority, within policy, and no business authority | A grant decides who may start a workflow, and policy bounds every grant (I-20). No binding grants business authority |
| Execution | Does not run. It gives meaning to what runs | A binding selects and admits. The runtime enforces it at each start and each call |

`DESB`, `DERB`, `PERB` and `PEIB` take this category. It also answers matrix Q7: the security
binding no longer claims to be executable with no authority.

## 5. After the rulings

| Lane | Categories it admits | Kinds |
|---|---|---|
| Policy (platform, domain, federation) | Definitional, normative | All 17, with `PPPJ` now normative |
| Behavior (platform, domain) | Contractual, operational, participatory | All 24, with `PBBG` now operational and `DBEV` contractual |
| Binding (platform, domain) | Binding | All 4 |

**The lane rule then holds for all 45 kinds, and the categories line up with the ontology.**

| Ontology class (design 1a §2.7) | Category |
|---|---|
| Rule | Normative |
| State atom, subdomain | Definitional |
| Port: ingress, egress, event, service contract | Contractual |
| Component contract | Contractual |
| Atomic workflow, transform, side effect | Operational |
| Actor | Participatory |
| Binding, including each interaction atom's grant | Binding |
| Records and evidence | Evidential, at level 0 |

No ruling changes a kind code. Two change a link rule, three change a category, and one adds a
category.

## 6. Decisions for the owner

| # | Question | Recommendation |
|---|---|---|
| 1 | Does the vocabulary name level 0 kinds? | Yes. Evidence obligations need something to point at |
| 2 | Do the categories move from `PPKV` into the kind contract for kind contracts? | Yes. Each artifact then holds one level |
| 3 | May a normative kind refer to a contractual kind? | Yes. Keep the ban on referring to operational kinds |
| 4 | Does the sign-in move to the security binding? | Yes |
| 5 | Do `PPPJ`, `PBBG` and `DBEV` change category as Section 3 proposes? | Yes |
| 6 | Does binding get a category of its own? | Yes, as Section 4 drafts it |

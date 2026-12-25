# Kind-to-decision matrix

This note maps each of RI-2's 45 kinds to the decisions it carries. It is a named view of the kind
vocabulary, in the sense of design 1a §11. It changes no design and no artifact. It reads the kind
vocabulary (`PPKV`) and the 45 kind contracts in `pgc-ri2-platforms/registry/platform-policy/`, at
`pgc-ri2-platforms` revision `56d3ce2`.

## 1. How to read it

RI-2 already sorts its kinds twice. The **lane** says who governs a kind: platform, domain or
federation, and policy, behavior or binding. The **semantic category** in `PPKV` says what a kind
may refer to, whether it carries authority and how it stands toward execution. This note adds a
third sort: the **decision** each kind carries, in the model's terms.

**The alignment rule.** Each decision has one accountable kind at each scope. One decision may
still appear in two kinds with two different roles: a rule in a policy lane, and the mechanism that
meets it in a behavior or binding lane. The model expects that split. The matrix flags four
defects:

| Defect | Meaning |
|---|---|
| Duplicate home | Two kinds state the same decision in the same role |
| Packed kind | One kind carries two decisions that change independently |
| Missing home | A decision the model needs has no kind, or lives only in free text |
| Category mismatch | A kind's semantic category disagrees with the role it plays |

Section 2 lists the decisions and the kinds that carry each. Section 3 lists the kinds and the
decisions each carries. Section 4 lists the questionable ones. Section 5 lists what the matrix
already settles.

## 2. Decisions and the kinds that carry them

The verdict column says whether the decision has one home, a rule and a mechanism, or a question
from Section 4.

### Language and rules

| ID | Decision | Kinds, with the field where it helps | Verdict |
|---|---|---|---|
| D01 | Which kinds exist, and the shape of each | `PPKV`, `PPKC` | One home each |
| D02 | What may fill each role of a proposal, and what construction needs before it builds | `PPAD`; `PPNP.sufficiency` | One home each |
| D03 | The rules in force, and how each is enforced | `PPCN`, `DPCN` | One home per scope. See Q3 |
| D04 | Who governs what, and who may propose a change | `PPAU`, `DPAU`; `DPNP.authority_claim`, `PPNP.proposers`, `FPNP.steward` | A claim and its constitution. See Q6 for the scope pair |
| D05 | What a governed unit is, owns and depends on | `PPNP`, `DPNP`, `FPNP`; `DPSD.purpose` | One home per scope |

### Records and state

| ID | Decision | Kinds, with the field where it helps | Verdict |
|---|---|---|---|
| D06 | Record types: fields, identity, uniqueness, lifecycle and owning subdomain | `DPOT`, `DPLT` (each names its `subdomain`); `DPSD` | One home. It carries I-05's record ownership directly |
| D07 | Which workflow owns which change of state | `DBWF.intent.affects` | One home, worked out from the declaration |
| D08 | The record operations and what each checks | `PBSW` | One home |
| D09 | How a run commits, and in what order writes land | `PBST.commit`, `PBST.writers`; `PBSC.write_order_unit` | Q9 |
| D10 | How executions are scheduled, and whether steps run in parallel | `PBSC` | One home |

### Behavior

| ID | Decision | Kinds, with the field where it helps | Verdict |
|---|---|---|---|
| D11 | What the workflow does: steps, outcomes, computation order | `DBWF`, `DBCC` | One home each. The cardinality question stays open (design 1a §6.1) |
| D12 | A pure computation | `DBCT`, `PBCT` | One home per scope. The pair differs (Section 5) |
| D13 | An effect on the outside world: allowed, provided and used | `PBEF` (what the platform allows), `PBCS` (the door it provides), `DBCS.effect` (observes or mutates), `DBCS.idempotent` | A rule, a provider and a consumer |
| D21 | The business facts a workflow announces | `DBEV`; `DBWF.announces`, `DBEV.published` | One home |
| D22 | A request one domain makes of another | `DBSC` (the provider's contract); `DBWF.requests` (the caller's use) | Two sides of one contract |

### Binding

| ID | Decision | Kinds, with the field where it helps | Verdict |
|---|---|---|---|
| D14 | Which component realizes a capability | `PERB`, `DERB` | Q6 |
| D15 | Where work runs, and what keeps runs apart | `PPEP.placement`, `PPEP.isolation` (rules); `PBPL` (mechanism); `DERB.place` (choice) | A rule, a mechanism and a choice |
| D16 | How much a run may compute | `PBBG`, `PPEP.resource`, `DBCT.budget`, `DERB.base`, `DERB.per_record`, `DERB.per_byte` | Q5 |
| D17 | Who an actor is, and how the platform knows | `PEIB.actor_identity`, `DBAC.identified_by`, `PBAC.identified_by` | Q4 |
| D18 | Who may start a workflow, and through which trigger | `DESB.grants`, with conditions in `DPCN` | One home. See Q7 and Q8 |
| D19 | What the boundary exposes: protocols, reach, public names, result classes | `PEIB.protocols`, `PEIB.reach`; `DBTI` operation identity; `DBTE`; `PPNP.result_classes` | A rule and its declarations |
| D20 | Which routes may start a run, and how inputs are filled | `DBTI.paths` | One home. See Q8 |

### Interaction and composition

| ID | Decision | Kinds, with the field where it helps | Verdict |
|---|---|---|---|
| D23 | Which members compose, and which events and requests pass between them | `FPMF`; `DPNP.federations` (each member's acceptance) | One home, with acceptance on each side |
| D24 | How delivery retries and parks | `PBLS.attempts`, `PBLS.released_by`; `DBSC.delivery`; `PBCS.asks.repeats_safely`; `DBCS.idempotent` | Q10 |
| D25 | What happens after a crash or a partial change | `PBRC`; `PPNP.partial_application`; `PPEP.failure_model` | A rule and its mechanism |
| D30 | How the platform moves to a new snapshot, and what a schema change does to stored state | `PBUP` | One home |

### Evidence and inspection

| ID | Decision | Kinds, with the field where it helps | Verdict |
|---|---|---|---|
| D26 | Where evidence lives, what protects it, how long it stays and what a checker trusts | `PBEV`; `PPNP.evidence_retention`, `PPNP.trust_root` | A rule and its mechanism |
| D27 | What evidence records may hold | `PPEC`; `PPAD.fills_no_role` | One home. Supports I-23 |
| D28 | Diagnostic and request logs | `PBDL`; `DPNP.request_log` | One home per log |
| D29 | Who may read the governance, and what they see | `PPPJ`, `PBRO`, `PBAC`; `PPNP.read_surface` | Views, reads and readers |
| D31 | What the platform claims to conform to, and what proves it | `PPNP.claims`, `PPNP.genesis_discharge`, `PPEP.claims` | A claim per profile |

### Decisions the model needs and RI-2 lacks

| ID | Decision | Where design 1a asks for it | Verdict |
|---|---|---|---|
| D32 | Each evidence obligation: its claim, records, verifier and the consequence of missing proof | §10, I-22 | Q1 |
| D33 | Which call forms a platform supports, and how each resolves | §6.1, I-19 | Q12. The forms themselves have a home: rule S1 of the workflow kind contract |
| D34 | Every check of a requirement, each with its stage | §3, I-18 | Q3 |
| D35 | A federation's own obligations | §4.2, I-24 | Q2 |

## 3. The 45 kinds and their decisions

The model role says which part of the model a kind serves: the **language** itself, a **rule**, a
**declaration** of what the system does, a **binding** to the real world, or **inspection**. Every
kind is still part of the sealed specification (design 1a §2).

| Code | Kind | Lane | Category | Model role | Decisions |
|---|---|---|---|---|---|
| `PPNP` | Platform profile | Platform policy | Normative | Rule | D02, D04, D05, D19, D25, D26, D29, D31 |
| `PPEP` | Environment profile | Platform policy | Normative | Rule | D15, D16, D25, D31 |
| `PPKV` | Kind vocabulary | Platform policy | Definitional | Language | D01 |
| `PPKC` | Kind contract | Platform policy | Definitional | Language | D01 |
| `PPEC` | Record field classification | Platform policy | Definitional | Rule | D27 |
| `PPAD` | Admissibility table | Platform policy | Normative | Rule, about proposals | D02, D27 |
| `PPPJ` | Projection contract | Platform policy | Contractual | Inspection | D29 |
| `PPAU` | Authority | Platform policy | Normative | Rule | D04 |
| `PPCN` | Platform constitution | Platform policy | Normative | Rule | D03, D34 |
| `PBPL` | Placement | Platform behavior | Operational | Declaration | D15 |
| `PBSC` | Scheduling | Platform behavior | Operational | Declaration | D09, D10 |
| `PBST` | State and storage | Platform behavior | Operational | Declaration | D09 |
| `PBRC` | Recovery | Platform behavior | Operational | Declaration | D25 |
| `PBCT` | Platform capability transform | Platform behavior | Operational | Declaration | D12 |
| `PBCS` | Platform capability side effect | Platform behavior | Operational | Declaration | D13, D24 |
| `PBSW` | State workflow | Platform behavior | Operational | Declaration | D08 |
| `PBEF` | External effects | Platform behavior | Operational | Declaration | D13 |
| `PBDL` | Debug log | Platform behavior | Operational | Declaration | D28 |
| `PEIB` | Interaction binding | Platform binding | Contractual | Binding | D17, D19 |
| `PBRO` | Read operation | Platform behavior | Contractual | Inspection | D29 |
| `PBAC` | Platform actor | Platform behavior | Participatory | Inspection | D17, D29 |
| `PBEV` | Platform evidence | Platform behavior | Operational | Declaration | D26 |
| `PBBG` | Budget | Platform behavior | Normative | Rule | D16 |
| `PBLS` | Listener | Platform behavior | Operational | Declaration | D24 |
| `PBUP` | Change and versioning | Platform behavior | Operational | Declaration | D30 |
| `PERB` | Platform execution runtime binding | Platform binding | Operational | Binding | D14 |
| `DBAC` | Actor | Domain behavior | Participatory | Declaration | D17 |
| `DBWF` | Workflow | Domain behavior | Operational | Declaration | D07, D11, D21, D22 |
| `DBCC` | Capability contract | Domain behavior | Contractual | Declaration | D11 |
| `DBCT` | Domain capability transform | Domain behavior | Operational | Declaration | D12, D16 |
| `DBCS` | Domain capability side effect | Domain behavior | Operational | Declaration | D13, D24 |
| `DBEV` | Domain event | Domain behavior | Definitional | Declaration | D21 |
| `DBSC` | Service contract | Domain behavior | Contractual | Declaration | D22, D24 |
| `DBTI` | Transport ingress | Domain behavior | Contractual | Declaration | D19, D20 |
| `DBTE` | Transport egress | Domain behavior | Contractual | Declaration | D19 |
| `DPNP` | Domain profile | Domain policy | Normative | Rule | D04, D05, D23, D28 |
| `DPCN` | Domain constitution | Domain policy | Normative | Rule | D03, D18 |
| `DPAU` | Domain authority | Domain policy | Normative | Rule | D04 |
| `DPSD` | Subdomain | Domain policy | Definitional | Declaration | D05, D06 |
| `DPOT` | Object type | Domain policy | Definitional | Declaration | D06 |
| `DPLT` | Link type | Domain policy | Definitional | Declaration | D06 |
| `DERB` | Domain execution runtime binding | Domain binding | Operational | Binding | D14, D15, D16 |
| `DESB` | Domain security binding | Domain binding | Operational | Binding | D18 |
| `FPNP` | Federation profile | Federation policy | Normative | Rule | D04, D05 |
| `FPMF` | Federation manifest | Federation policy | Normative | Declaration | D23 |

## 4. The questionable ones

Ordered by how much each matters to the model. Each names the defect, the evidence in the kind
contracts and the test that settles it. Every test is a pair of well-formed specifications that
differ in one place (design 1a §11).

| # | Defect | Finding | Test |
|---|---|---|---|
| Q1 | Missing home | No kind holds an evidence obligation. `PBEV` says where evidence lives and what each event envelope carries. `PPEC` says which fields evidence may hold. Nothing names a claim, the records that settle it, its verifier or the consequence of missing proof | Write the obligations for the notice workflow (design 1a §10) as data. See whether existing fields can hold them, or a new kind is needed |
| Q2 | Missing home | The federation lane holds a profile and a manifest, and no constitution. Design 1a §4.2 has a federation state its own rules, such as a retention conflict between two members | Model the erasure-against-retention conflict. Find where construction could refuse it. If no field can say it, the lane needs a rule kind |
| Q3 | Missing home | A constitution row names one stage in `checked`, and one evidence class. Design 1a I-18 asks for every check of a requirement, each with its stage. The evidence classes, `structural`, `observational`, `comparative` and `derivational`, nearly match the four questions of design 1a §3 | Find a requirement checked at two stages, such as a deadline. See whether one row can record both. Align the evidence classes with §3, or state why `derivational` stands apart |
| Q4 | Duplicate home | Three kinds say how an actor is identified. `PEIB.actor_identity` sets it for the boundary, `DBAC.identified_by` for a domain's callers and `PBAC.identified_by` for readers of the governance. The scopes differ, and no rule appears to tie a domain's choice to its boundary's | Pair two platforms that differ only in `PEIB.actor_identity`, under one domain that declares `verified_credential`. If construction admits both, a cross-rule is missing |
| Q5 | Duplicate home and category mismatch | Four kinds limit computation: `PBBG`, `PPEP.resource`, `DBCT.budget` and `DERB`'s measured fuel. `PBBG` is the only normative kind outside a policy lane | Pair two releases that differ only in `DBCT.budget`, then only in `DERB` fuel. Record which limit a run meets. Decide whether `PBBG` is a rule or a mechanism, and place it in the matching lane |
| Q6 | Scope pair | `PERB` holds a capability and a component. `DERB` holds those two, plus a check record, a place and three fuel measures. A platform realization carries no check record. Design 1a I-20 asks every realization to meet its contract and its admission obligations | Translate `PERB` into `DERB`'s shape and back. If the round trip keeps ownership and admission, one shared definition can serve both. Decide what proves a platform component fits its contract |
| Q7 | Category mismatch | `DESB` is the only home of invocation grants, and its category is `operational`, which means "executable" and "grants no authority". A grant runs nothing, and it decides who may start a run | Compare the category contract with what `DESB` does. Either the category gains an authorizing role, or the model's "binding grants no business authority" needs a finer word for start authority |
| Q8 | Two homes for conditions | An event start can be refused in two places: `DBTI.paths[].event.when`, a state guard on the route, and `DESB.grants[].refuses_when`, a condition on the grant. Design 1a I-21 expects both a route condition and a grant. No rule says which condition belongs where | Move one condition from the route to the grant. If no check refuses the move, write the rule that places each kind of condition |
| Q9 | Split decision | `PBST` says how a run commits. `PBSC.write_order_unit` says in what unit writes are ordered. Both shape one guarantee, isolation | Find a profile where the two disagree, such as a write order finer than the commit. If construction admits it, a cross-rule is missing |
| Q10 | Split decision | Four kinds shape retry: `PBLS` for events, `DBSC.delivery` for service requests, and `PBCS.asks.repeats_safely` and `DBCS.idempotent` for effects | Trace one queued service request that fails twice. Name the kind that sets its attempt count and the kind that makes a repeat safe |
| Q11 | Packed kind | `PPNP` carries values for eight decisions. Most are rules that a behavior kind meets, which the model expects. Some, such as `evidence_retention` and `partial_application`, may be the only home of their decision | For each `PPNP` field, name the mechanism that meets it. A field with no mechanism is either a rule the runtime enforces directly, or a missing kind |
| Q12 | Missing home, narrower than it looks | Rule S1 of the workflow kind contract already fixes the three call forms: a step names exactly one of a capability `contract`, a `state` workflow, or an interactive service contract it `ask`s. The forms have a home in the language. What has no home is a profile's choice among them, which design 1a I-19 asks for. `PPNP.interaction_forms_governed` covers the boundary, not steps | Pair two profiles where one rules out `ask`. If no field can say so, the profile needs one. Otherwise S1 alone is the home, and I-19 should say the language fixes the forms |

## 5. What the matrix already settles

These findings correct or narrow earlier notes, and need no further test.

- **`DBCS` needs no split for reads and changes.** `DBCS.effect` already records whether an effect
  observes or mutates, with `idempotent` and `determinism` beside it. Design 1a §16 item 3 becomes
  a narrower check: the recovery rules read that field.
- **Two of the four "language kinds" are not language.** `PPKV` and `PPKC` describe the language.
  `PPAD` states rules about what may enter a proposal. `PPEC` classifies the fields of evidence
  records, so it serves privacy (D27). `PPPJ` defines views for readers of the governance, so it
  serves inspection (D29). Design 1a §2.1 and §16 item 6 should say so.
- **The scope pairs sort out from their contracts.**

  | Suffix | Codes | Finding |
  |---|---|---|
  | `AU` | `PPAU`, `DPAU` | Both hold `who`, `constituted_by` and `jurisdiction`. `PPAU` adds `relations`, and `DPAU` adds the domain's `owner`. A strong candidate for one definition |
  | `RB` | `PERB`, `DERB` | `PERB`'s fields are a subset of `DERB`'s. A strong candidate, pending Q6 |
  | `CN` | `PPCN`, `DPCN` | The same shape: a source it restates, the lanes it applies to and enforcement rows. A candidate |
  | `NP` | `PPNP`, `DPNP`, `FPNP` | Different fields. Three descriptions of three kinds of unit |
  | `AC` | `PBAC`, `DBAC` | Different decisions: reading the governance, against calling an operation |
  | `CT` | `PBCT`, `DBCT` | `DBCT` realizes a contract and `PBCT` realizes none. Different roles |
  | `CS` | `PBCS`, `DBCS` | `PBCS` provides a door and `DBCS` uses it. Two sides of one interface |
  | `SC` | `PBSC`, `DBSC` | Scheduling, against a service contract. Different concepts |
  | `EV` | `PBEV`, `DBEV` | Platform evidence, against a domain event. Different concepts |

- **Routes and grants already sit apart.** `DBTI` holds each start path, its input mapping and its
  guard, and `DESB` holds every grant. That is design 1a's split between route and grant (I-21).
- **Record ownership has its home.** `DPOT` and `DPLT` each name their `subdomain`, which carries
  I-05 directly.
- **A grant's restriction is already encoded.** `DESB.grants[].command` holds `actors` and an
  `authorization` condition, and `reason` explains them. Design 1a §16 item 4 narrows to a review
  that compares each reason with its encoded restriction.

## 6. Lanes and categories

Design 1a §2.6 asks whether each lane admits only certain categories, as a road's lane admits only
certain classes of vehicle. The kind vocabulary gives every kind both a lane and a category, so the
test reads them side by side.

| Lane | Definitional | Normative | Contractual | Operational | Participatory | Evidential |
|---|---|---|---|---|---|---|
| Platform policy | `PPKV`, `PPKC`, `PPEC` | `PPNP`, `PPEP`, `PPAD`, `PPAU`, `PPCN` | `PPPJ` | | | |
| Domain policy | `DPSD`, `DPOT`, `DPLT` | `DPNP`, `DPCN`, `DPAU` | | | | |
| Federation policy | | `FPNP`, `FPMF` | | | | |
| Platform behavior | | `PBBG` | `PBRO` | `PBPL`, `PBSC`, `PBST`, `PBRC`, `PBCT`, `PBCS`, `PBSW`, `PBEF`, `PBDL`, `PBEV`, `PBLS`, `PBUP` | `PBAC` | |
| Domain behavior | `DBEV` | | `DBCC`, `DBSC`, `DBTI`, `DBTE` | `DBWF`, `DBCT`, `DBCS` | `DBAC` | |
| Platform binding | | | `PEIB` | `PERB` | | |
| Domain binding | | | | `DERB`, `DESB` | | |

**The candidate rule.** Policy lanes admit definitional and normative kinds. Behavior lanes admit
contractual, operational and participatory kinds. 38 of the 45 kinds fit.

**Seven kinds do not fit.**

| # | Kind | Lane | Category | Question |
|---|---|---|---|---|
| L1 | `PPPJ` projection contract | Platform policy | Contractual | A view for readers sits in a policy lane. Is it a rule about what readers see, or a contract the read operations (`PBRO`) meet? |
| L2 | `PBBG` budget | Platform behavior | Normative | The only normative kind outside a policy lane (Q5). Is a budget a rule, or a mechanism? |
| L3 | `DBEV` domain event | Domain behavior | Definitional | Record types are definitional and sit in the policy lane. An event defines a fact, and sits in the behavior lane. Either definitional kinds may sit in both lanes, or the event's place needs a reason |
| L4 to L7 | `PEIB`, `PERB`, `DERB`, `DESB` | Both binding lanes | Contractual or operational | The six categories have none for binding. Each binding kind borrows another lane's category |

**No kind is evidential.** The evidential category describes what execution produces, at level 0
(design 1a §2.6), so no authored kind belongs to it. That fits the model, and it is also where an
evidence obligation, a level 1 declaration, has no category to take (Q1).

**The binding lanes may need a category of their own.** A binding category would say what a
binding may refer to (operational and participatory kinds), that it carries start authority within
policy and business authority never, and that it runs nothing by itself. That one change would
answer Q7 for `DESB` and L4 to L7 together.

## 7. Next steps

1. The owner reviews Sections 4 and 5.
2. Design 1a §2.1 and §16 take the corrections in Section 5.
3. `MODEL_REALIGNMENT_PLAN.md` takes the twelve questions as wave 0 tests, and drops or narrows the
   items Section 5 settles.
4. Each test in Section 4 runs on paper first, and changes no artifact until the owner decides.

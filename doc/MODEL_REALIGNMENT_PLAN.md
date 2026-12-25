# Model realignment — bringing RI-2 in line with the model

Design 1a states the model, and §16 of it lists ten changes the model asks of RI-2. This plan orders
those changes by cost and risk, and places them in the sequence RI-2 already follows: slice 4, the
owner's cleanups, the freeze, the rebaseline, a clean regression, the instance, then going public.

The owner approves this plan before any work starts. Nothing in it changes a file the regression
reads until slice 4 closes.

## 1. The strategy

**Think now, change once.** Most of the work is analysis: comparing kind contracts, reviewing grants
and writing rules down. That work touches only documents, so it runs beside slice 4 at no cost to
the regression. The changes that reseal the genesis wait for the rebaseline, which reseals the
genesis and rebases every domain anyway. RI-2 then pays that cost once, and goes public with kind
codes that nobody expects to change.

**Every change flows down one chain.** A model rule enters at the top and moves down one link at a
time.

| Link | Holds | Owner |
|---|---|---|
| 1. The model | Design 1a | The owner |
| 2. The standard | `PROPOSED_STANDARD_REVISION.md`, then `v2` when the owner cuts it | The owner |
| 3. The design | Designs 2a to 4d | The owner, with the design set |
| 4. The catalogs | Ledger templates, coherence laws, kind contracts | The platform designer |
| 5. The generators and checkers | `tools/`, construction, the runtime | The tools |
| 6. The artifacts | Generated lanes, contract CRs | Generated, or the domain's people |
| 7. The regression | `conform.sh --clean` | Claude runs it |

RI-2 changes a kind only after the standard proposal carries the rule behind the change. The `v2`
cut stays held. RI-2 already runs ahead of `v2` for several changes, and the proposal records each
one.

**Three timing rules.**

1. **Slice 4's target stays fixed.** Slice 4 proves 50 coherence laws. The model's new invariants,
   I-17 to I-26, become laws only after slice 4 closes.
2. **Platform changes ride the rebaseline.** Each platform policy change reseals the genesis and
   rebases every domain's CRs. The rebaseline does that once, so every such change lands there.
3. **The public baseline carries no open kind question.** A kind code that changes after RI-2 goes
   public costs every outside reader. Before the freeze, each kind question gets a decision: change
   it in the rebaseline, keep it, or defer it as a named open question.

## 2. The changes, by wave

The numbers in the first column are the items of design 1a §16.

### Wave 0 — now, beside slice 4: documents and analysis only

Wave 0 starts with layer 1, the vocabulary (design 1a §2.1, §2.6 and §2.7). The vocabulary is the
canonical model of what any specification can name. It comes first because the standard's changes
follow from it, and RI-2's changes follow from the standard's. The canonical vocabulary starts
from the model's ontology: atoms, ports, interactions, rules, links and levels. RI-2's 45 kind
codes then map onto it, and never the reverse. Every item is paper work.

**Stage A — the canonical vocabulary (layer 1).** Items 1 and 2 come first, because they test the
frame that the others depend on.

| # | Work | Question it answers | Produces |
|---|---|---|---|
| A1 | **Atom census.** Sort every RI-2 artifact into an atomic workflow, a state atom, a port, an interaction atom or a rule (1a §2.7) | Does the ontology cover everything a system declares? An artifact that fits nowhere is a finding | A census table, and the list of artifacts that fit nowhere |
| A2 | **Link shapes and aggregates.** For each of the 47 typed references in the kind contracts, work out its target kind, count and inverse. List every aggregate with its members and counts: the atomic workflow, the interaction atom, the subdomain, a domain release and a federation composition | What does the link half of the vocabulary look like (1a §2.6)? | A draft link table and aggregate table. Includes the open count of component contracts per workflow (1a §6.1) and the *realizes* link for check contracts (§16 items 1 and 2) |
| A3 | **Levels and categories.** Give each kind its level. Give each exception L1 to L7 a reason or a new home, and draft a binding category with its reference and authority rules (matrix §6) | Does each lane admit only certain categories? | A level for every kind, a ruling on each exception, and a draft binding category |
| A4 | **Concepts across scopes.** Translate both ways for authority (`AU`), runtime binding (`RB`) and constitutions (`CN`), keeping ownership and admission rules (matrix §5, Q6) | Which concepts share one definition across roads? | A ruling for each of the three pairs |
| A5 | **What the vocabulary cannot yet say.** Write the notice workflow's evidence obligations as data, attached to source ports (Q1). Find every constitution rule that spans two state atoms, the subdomain's missing home. Check whether a federation can state its own rules (Q2) | Which decisions the model needs have no kind to carry them? | One worked evidence example, a list of rules that span record types, and a ruling on each missing home |
| A6 | **The canonical vocabulary.** Write the vocabulary that stages A1 to A5 support, without RI-2's codes: its kinds, links, aggregates, levels and categories. Then map RI-2's 45 codes onto it | What is the canonical model of what a specification can name? | A draft canonical vocabulary, and a mapping from each RI-2 code to it |

**Stage B — the standard follows the vocabulary.**

| # | Work | Produces |
|---|---|---|
| B1 | Carry the canonical vocabulary and the model's rules into the standard proposal: the levels, the three atoms, link shapes and aggregates, step resolution, the *realizes* link, rule classes and stages, one-way narrowing, event activation by route and grant, evidence obligations, federation closure | Drafted changes in `PROPOSED_STANDARD_REVISION.md` |
| B2 | Draft a coherence law for each new invariant, I-17 to I-26, and note which existing law already covers it | Draft laws, kept out of `COHERENCE_LAWS.md` |

**Stage C — the questions about rules and bindings.**

| # | Work | Produces |
|---|---|---|
| C1 | Answer matrix Q3 to Q5 and Q8 to Q12: one stage per requirement, actor identity, computation limits, condition placement, commit and write order, retry, the profile's eight decisions and the profile's choice of call forms | A ruling for each question |
| C2 | Review the 16 workflows with several start paths. Compare each grant's reason with its encoded restriction, and sort each command grant: an intended manual alternative, such as the shopkeeper's in `EXPIRE_ORDER`, or a duplicate of a mediated start | A table of grants to keep and grants to retire |
| C3 | Apply the canonical vocabulary and the three atoms to an unfamiliar system: the health care case, with a provider leaving the federation while patient records stay available. Look there for uses of `PBCT` and `DPLT` | The first obligation the vocabulary cannot express, or none |

Wave 0 ends with a draft canonical vocabulary, drafted standard changes and a set of decisions for
the owner. It changes no artifact.

### Wave 1 — after slice 4 closes, before the freeze: checks, with no kind change

| §16 | Work | Touches |
|---|---|---|
| 1 | Apply the step rule that stage A2 settles wherever a check needs it | The workflow's kind contract text, construction and the Python checker together, so parity holds |
| 3 | Check that the retry and recovery rules read `DBCS.effect`, which already records whether an effect observes or mutates | Construction and the Python checker, if a rule is missing |
| 7 | Record each requirement's class in the census, and check that its home suits the class | `check_census.py` |
| 8 | Check that a domain's rules leave the platform's declarations unchanged | Construction and the Python checker |
| — | Add the approved new laws to `COHERENCE_LAWS.md`, each with a planted defect, so coverage stays complete | The catalog and the defect suites |

### Wave 2 — inside the rebaseline: one reseal for every platform change

| §16 | Work | Touches | Cost |
|---|---|---|---|
| — | Bring the kind vocabulary and the kind contracts in line with the canonical vocabulary of stage A6: levels, link shapes, aggregates and any new category | The kind vocabulary and kind contracts | Medium: genesis reseal |
| — | Recode platform evidence from `PBEV` to `PBED`, so that the suffix `EV` names only the domain event. Decide whether scheduling (`PBSC`) also takes a new suffix, since `DBSC` is a service contract. The standard names no kind code, so the change stays within RI-2's vocabulary | The kind vocabulary, the evidence kind contract, both platforms' seeds, ledgers, genesis proposals and evidence artifacts, and the design documents that name the code | Low, inside the reseal |
| 2 | Declare the condition evaluator as the realizer of check contracts | One platform declaration and the component contract's kind contract | Medium: genesis reseal |
| 4 | Retire the command grants that stage C2 marks, through the ledger | The affected domains' CRs, and the ledger template and generator only if C2 needs a new question | Depends on C2 |
| 5 | Give each pair that stage A4 rules one concept a shared kind contract, and keep both codes | Kind contracts | Medium |

The rebaseline already collapses each domain to one release, and `web_contacts` to two. Wave 2's
changes to domain artifacts go into those collapsed releases. No published release's CRs fold
(D150), so this needs the owner's ruling that the rebaseline counts as a new start.

### Wave 3 — after going public: work that needs a new member or a second platform

| §16 | Work | Needs |
|---|---|---|
| 9 | Make the runtime record what each evidence obligation requires | The wave 0 example, and a runtime change |
| 8 | Test conservative narrowing on `signed_federated` against `local_unsigned` | `signed_federated` sealing a release |
| 10 | Add members that use `PBCT` and `DPLT` | The examples stage C3 finds |

## 3. Risks

| Risk | Guard |
|---|---|
| An edit during a regression run breaks proposals | Wave 0 touches only `design/` and `doc/`, which no tool reads. Wave 1 starts after slice 4 closes |
| Wave 2 grows the freeze | The freeze covers functionality. Wave 2 changes meaning and adds no behavior. The owner decides whether that line holds |
| A kind change after going public | Every kind question gets its decision before the freeze (timing rule 3) |
| RI-2 runs ahead of a held standard | The standard proposal records each rule first, as it does today for the changes RI-2 already makes ahead of `v2` |
| The grant review removes a start someone needs | Wave 0 sorts every command grant, and the owner confirms each retirement |

## 4. Decisions for the owner

| # | Question | Recommendation |
|---|---|---|
| 1 | Does every model-driven change flow down the chain in §1, starting with the standard proposal? | Yes. The model leads, and the standard records what RI-2 follows |
| 2 | Does wave 0 run beside slice 4? | Yes. It changes only documents |
| 3 | Do the platform changes ride the rebaseline, or wait until after going public? | Ride the rebaseline. One reseal, and stable kind codes in public |
| 4 | When two scopes share a concept, do they keep separate codes? | Yes. Each lane keeps its owner, and the pair shares one kind contract |
| 5 | Does a mediated workflow keep a command path? | Only where the ledger says a manual alternative is intended |
| 6 | Does the rebaseline count as a new start, so wave 2 may change domain artifacts in the collapsed releases? | Yes. That is the reason to schedule wave 2 there |
| 7 | Does the canonical vocabulary start from the model's ontology, with RI-2's codes mapped onto it afterwards? | Yes. The vocabulary leads the standard, and the standard leads RI-2 |

## Done when

- Each item of design 1a §16 has a decision: changed, kept, or deferred as a named open question.
- The standard proposal carries every model rule RI-2 follows.
- The public baseline goes out with no kind question open.

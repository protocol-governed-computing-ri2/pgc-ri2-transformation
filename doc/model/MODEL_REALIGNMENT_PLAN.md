# Model realignment — bringing RI-2 in line with the model

Design 1a states the model, and §16 of it lists ten changes the model asks of RI-2. This plan orders
those changes by cost and risk, and places them in the sequence RI-2 already follows: slice 4, the
owner's cleanups, the freeze, the rebaseline, a clean regression, the instance, the standard's `v2`,
then going public.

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
| 2. The design | Designs 2a to 4d | The owner, with the design set |
| 3. The catalogs | Ledger templates, coherence laws, kind contracts | The platform designer |
| 4. The generators and checkers | `tools/`, construction, the runtime | The tools |
| 5. The artifacts | Generated lanes, contract CRs | Generated, or the domain's people |
| 6. The regression | `conform.sh --clean` | Claude runs it |
| 7. The standard | `PROPOSED_STANDARD_REVISION.md`, then `v2` when the owner cuts it | The owner |

**The standard comes last.** RI-2 implements the model first, and the standard then takes each rule in
the form RI-2 proved, so the standard changes once. Until then the proposal names each planned change,
and each RI-2 rule that runs ahead of the standard names its change.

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
canonical model of what any specification can name. It comes first because RI-2's changes follow
from it, and the standard's changes follow from RI-2's. The canonical vocabulary starts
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

**Stage B — what the standard and the laws will need.**

| # | Work | Produces |
|---|---|---|
| B1 | Name each change the model asks of the standard: a category for bindings, a grant for every start, and the rules no requirement covers | Planned Changes 20 to 22 in `PROPOSED_STANDARD_REVISION.md` |
| B2 | Draft a coherence law for each new invariant, I-17 to I-26, and note which existing law already covers it | Draft laws, kept out of `COHERENCE_LAWS.md` |

**Stage C — the questions about rules and bindings.**

| # | Work | Produces |
|---|---|---|
| C1 | Answer matrix Q3 to Q5 and Q8 to Q12: one stage per requirement, actor identity, computation limits, condition placement, commit and write order, retry, the profile's eight decisions and the profile's choice of call forms | A ruling for each question |
| C2 | Review the 16 workflows with several start paths. Compare each grant's reason with its encoded restriction, and sort each command grant: an intended manual alternative, such as the shopkeeper's in `EXPIRE_ORDER`, or a duplicate of a mediated start | A table of grants to keep and grants to retire |
| C3 | Apply the canonical vocabulary and the three atoms to an unfamiliar system: the health care case, with a provider leaving the federation while patient records stay available. Look there for uses of `PBCT` and `DPLT` | The first obligation the vocabulary cannot express, or none |

Wave 0 ends with a draft canonical vocabulary, planned standard changes and a set of decisions for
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
| — | Rename the kinds `capability_contract`, `capability_transform` and `capability_side_effect` to `component_contract`, `component_transform` and `component_side_effect`, on both roads where they occur. "Capability" then always means a business capability. The codes `CC`, `CT` and `CS` stay | The kind vocabulary and kind contracts, the registry folders named after these kinds, the generators and the Python checker, construction and the runtime, and every domain's regenerated lanes | Medium: genesis reseal |
| — | Decide again each of the 145 platform constitution rows marked `pending`. Many say "waits for execution", "waits for inspection" or "waits for the first domain", and RI-2 now has all three. Each row gains the condition that refuses a violation, the proof that the platform holds it, or a current reason to wait | The platform constitutions and `check_census.py` | Medium: genesis reseal. The work is the review, 145 rows |
| — | Give the condition `placement_role_outside_environment` a requirement row in `PPCN_EXECUTION_ENVIRONMENT_PROFILES`. No row names it today, so a refusal under it names no requirement. Let the census refuse any condition no row names | One constitution, and `check_census.py` | Low, inside the reseal |
| — | Mark row EX-11 `revised_in_v2`, with proposed Change 19 as its reason: an event starts a run only along a declared path, under a grant | `PPCN_EXECUTION_MODEL` | Low, inside the reseal |
| — | Give each model rule that restates no requirement a row marked `added_in_v2`, with planned Change 20, 21 or 22 as its reason. The standard's drafting starts from these rows | The platform constitutions | Medium: genesis reseal |
| — | Bring designs 1a to 4d in line with the vocabulary of list 1, in one pass, once the model design is complete. *Lane* becomes *track*, and a typed *link* becomes a *relation*. Design 1b lists every 1x document, and takes back *outside system* as a current name. Design 3a §2 lets a workflow have no component contract, while every transform and side effect still realizes exactly one | The design documents, `.github/ARCHITECTURE.md` and `CLAUDE.md` | Low: documents only |

The rebaseline already collapses each domain to one release, and `web_contacts` to two. Wave 2's
changes to domain artifacts go into those collapsed releases. No published release's CRs fold
(D150), so this needs the owner's ruling that the rebaseline counts as a new start.

### After wave 2, before going public: the proof as built, then the standard

**The paper tests checked the design. They prove nothing about RI-2 as built.** They judged declarations and
small models, and RI-2 breaks several of the design's rules today (`DESIGN_SCOPE.md` §8). RI-2 proves the
model as built when every row here holds.

| What | Proved when |
|---|---|
| A rule on a specification | Construction and the Python checker both refuse its planted defect |
| A rule on a run | The runtime refuses or reports its planted run. The planted runs repeat, arrive late, commit in another order and stop halfway |
| A rule that rests on a proof or a search | Each premise holds in the sealed release, shown by construction or by a test of the state operations |
| The whole system | `conform.sh --clean` passes |

A failure here reopens the design question it touches. A rule whose mechanism waits for wave 3, such as the
operator's stop, stays a named gap, and the proposal keeps it as planned. For every other rule, draft
Changes 20 to 22 of the proposal from what RI-2 then does. The owner then cuts `v2`.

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
| RI-2 runs ahead of the standard | The proposal names each planned change, and each RI-2 rule that runs ahead is a constitution row that names its change |
| The grant review removes a start someone needs | Wave 0 sorts every command grant, and the owner confirms each retirement |

## 4. Decisions for the owner

| # | Question | Recommendation |
|---|---|---|
| 1 | Does the standard lead RI-2, or follow it? | Decided: it follows. The standard is out of date on bindings, and drafting it before RI-2 implements the model would mean drafting it twice |
| 2 | Does wave 0 run beside slice 4? | Yes. It changes only documents |
| 3 | Do the platform changes ride the rebaseline, or wait until after going public? | Ride the rebaseline. One reseal, and stable kind codes in public |
| 4 | When two scopes share a concept, do they keep separate codes? | Yes. Each lane keeps its owner, and the pair shares one kind contract |
| 5 | Does a mediated workflow keep a command path? | Only where the ledger says a manual alternative is intended |
| 6 | Does the rebaseline count as a new start, so wave 2 may change domain artifacts in the collapsed releases? | Yes. That is the reason to schedule wave 2 there |
| 7 | Does the canonical vocabulary start from the model's ontology, with RI-2's codes mapped onto it afterwards? | Yes. The vocabulary leads RI-2, and RI-2 leads the standard |

## Done when

- Each item of design 1a §16 has a decision: changed, kept, or deferred as a named open question.
- RI-2 proves the model as built, by the table after wave 2, and names each rule that still waits for wave 3.
- The standard proposal carries every model rule RI-2 follows.
- The public baseline goes out with no kind question open.

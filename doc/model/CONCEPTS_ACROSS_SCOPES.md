# Concepts across scopes

This note tests three concepts that appear at both the platform and the domain scope: authority
(`PPAU`, `DPAU`), execution runtime binding (`PERB`, `DERB`) and constitution (`PPCN`, `DPCN`). It
is stage A4 of wave 0 in `MODEL_REALIGNMENT_PLAN.md`. It reads the same 424 artifacts as the atom
census, and it changes no artifact.

## 1. The test

For each pair, translate every artifact of one kind into the other kind's shape, and back again.
Keep each kind's ownership and admission rules. A pair is **one concept** when both round trips
keep every fact, and the remaining differences are scope settings: values that depend only on
which road the kind sits on. A pair is **two concepts** when a round trip loses a fact that no
setting explains.

## 2. Authority: one concept

| Field | Platform (`PPAU`, 4 artifacts) | Domain (`DPAU`, 5 artifacts) |
|---|---|---|
| `who` | Yes | Yes |
| `constituted_by` | Another authority, or `genesis` for the root | Another authority |
| `jurisdiction`: subjects and decisions | Yes | Yes |
| `relations`: authorities above and beside | Yes | None |
| `owner`: the principal who owns the domain | None | Yes |

**Platform to domain and back.** `relations` has no place in the domain shape. In every platform
authority, though, `relations.above` names exactly the authority in `constituted_by`, and
`relations.beside` is empty. So the data loses nothing, and `relations.above` is derivable from
`constituted_by` in every case RI-2 holds.

**Domain to platform and back.** `owner` has no place in the platform shape. The platform's owner
is itself an authority (`PPAU_OWNER`), so its owner is the authority's `who`.

**Verdict: one concept, with two scope settings.** Only a platform authority may be the root. Only a
domain authority names an owning principal. Both keep their codes.

**Two questions the test raises.**

| # | Question | Evidence |
|---|---|---|
| AU1 | Can an authority sit above one it did not constitute? If not, `relations.above` is redundant | In all three non-root platform authorities, `above` equals `constituted_by` |
| AU2 | When an authority constitutes another, does it keep the decisions it hands over? | `PPAU_DOMAINS` holds `accept_domain_policy_change` and `accept_domain_behavior_change`, and so does each of the five domain authorities it constituted. No field says whether that is delegation, which keeps the decision, or transfer, which gives it up |

## 3. Execution runtime binding: one concept, once the platform states its basis

| Field | Platform (`PERB`, 3 artifacts) | Domain (`DERB`, 7 artifacts) |
|---|---|---|
| `capability` | A platform transform or side effect | A domain transform or side effect |
| `component`: its digest | Yes | Yes |
| `check`: the passing component check record | None | Yes, as provenance |
| `place`: where it runs | None | Yes |
| `base`, `per_record`, `per_byte`: measured fuel | None | Yes |

**Platform to domain and back.** The domain shape needs a check record, a place and three fuel
measures. A platform binding holds none of them, so the translation would have to invent facts.

**Domain to platform and back.** The round trip loses the check record, the place and the fuel. The
fuel rule B1 has nothing left to judge.

**Verdict: two concepts as RI-2 states them, and one concept in the model.** The difference is real.
A domain component runs as a guest: the platform checks it, meters it and places it. The three
platform components (`keyed_hash`, `observe_external`, `mutate_external`) are host doors, which the
genesis seals and domain side effects import. Design 1a I-20 asks every realization to meet its
contract and its admission obligations. A domain binding names the check that shows it does. A
platform binding names nothing.

**Proposal.** One concept, a realization binding, which states its **basis of fitness**: a passing
check record for a guest component, or the genesis's trust for a host door. A guest also carries
its metering and its place. Both keep their codes.

## 4. Constitution: one concept for the rows, two for the conditions

| Part | Platform (`PPCN`, 23 artifacts) | Domain (`DPCN`, 5 artifacts) |
|---|---|---|
| What it restates | A part of the standard, at a pinned revision | The domain's ledger, at a pinned digest |
| `applies_to` | Any lane: all 23 judge domain lanes, and 22 also judge platform lanes | Domain lanes only. All five judge the behavior lane alone |
| `enforcement` rows | 334 rows, checked at 16 different stages, with four evidence classes | 46 rows, all checked at execution, all observational |
| `conditions`, what each judges | 34 conditions over a block, a closure or the candidates: parts of a specification | 18 conditions over a request or an event: a run |

**The enforcement rows round-trip both ways.** Requirement, stage, refusal, evidence class, gap,
title and reason mean the same at both scopes. What each constitution restates differs only in its
source: a part of the standard, or a ledger. That is a scope setting.

**The conditions do not round-trip.** A platform condition judges a specification, at construction.
A domain condition judges a request or an event, at run time. Neither shape can hold the other's
conditions. In design 1a's terms (§3), platform conditions are structural rules, and domain
conditions are step rules.

**Verdict: one concept, a constitution, whose conditions carry their rule class.** The rows, the
pinned source and the lanes are shared, with scope settings. Each condition then says what it
judges: a specification (structural) or a run (step).

**What the test exposes.** Each scope holds only one class of condition today. A domain can state
step rules about its runs, and it cannot state a structural rule about its own specification.
Every structural rule about domain artifacts lives in a platform constitution. So a rule that
spans two of a domain's record types, the subdomain's missing home (design 1a §2.7), has no place
to sit at the domain scope. Letting a domain constitution hold structural conditions would give it
one. Stage A5 picks this up.

## 5. Summary

| Pair | Verdict | Scope settings | What the concept needs |
|---|---|---|---|
| Authority | **One concept** | The root sits only on the platform road. A domain authority names its owner | A ruling on AU1 and AU2 |
| Execution runtime binding | **One concept, once the platform states its basis** | A guest carries a check, metering and a place. A host door carries the genesis's trust | A stated basis of fitness for every realization (I-20) |
| Constitution | **One concept, with conditions that carry their class** | A constitution restates the standard or a ledger, and applies to its scope's lanes | Structural conditions at the domain scope |

Every pair keeps both codes. Each shared concept gets one definition, with its scope settings.

## 6. Decisions for the owner

| # | Question | Recommendation |
|---|---|---|
| 1 | Is authority one concept across both roads? | Yes |
| 2 | Is `relations.above` derivable from `constituted_by` (AU1)? | Test one case where they differ before ruling. If none can arise, drop `above` |
| 3 | When an authority constitutes another, does it keep the decisions it hands over (AU2)? | State it in the authority's definition. RI-2 should pick one and say so |
| 4 | Does every realization state its basis of fitness? | Yes: a check record for a guest component, the genesis's trust for a host door |
| 5 | Does each condition say whether it judges a specification or a run? | Yes |
| 6 | May a domain constitution hold structural conditions? | Yes. It gives rules across record types a home |

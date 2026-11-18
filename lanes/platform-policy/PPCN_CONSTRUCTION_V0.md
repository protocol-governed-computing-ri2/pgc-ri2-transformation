# PPCN_CONSTRUCTION_V0 — Constitution: construction

identity: `platform::PPCN_CONSTRUCTION_V0`

This constitution sets how construction decides what may run. Construction takes a proposal, decides
whether its candidates may exist together, and builds what will be sealed. It decides; it never
authors, repairs or runs anything.

| | |
|---|---|
| **Kind** | `platform_constitution`, code `PPCN` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Restates** | Governed Construction (`4a`) |
| **Obligations** | GC-1 to GC-15, every requirement of `4a` |
| **Applies to** | Artifacts in all four lanes |

## What it holds

**Construction considers only what a proposal lists.** A proposal names each candidate by identity
and by the digest of its bytes. Construction never looks in a folder for more.

**Construction decides admissibility, and only that.** It decides from declarations and governance
alone. It never runs a component and never judges whether the system is good enough.

**Construction refuses and never repairs.** A refusal leaves nothing behind that anyone could
accept.

**The same proposal always builds the same snapshot.** Construction reads nothing the proposal and
its closure leave out.

**Construction checks what it wrote against what it decided**, and refuses if they differ.

## Two forms of invariant

Four invariants are **refusals**: each names a condition, and construction refuses every candidate
that shows it. Seven are **properties**: each says how construction itself behaves. Conformance
proves a property by examining construction's code, by varying what must not matter, or by
re-deriving its output. No candidate shows a property, so nothing is refused under one.

## Its invariants

| Invariant | Requirement | Form | Rule |
|---|---|---|---|
| `platform::PPIV_CANDIDATES_DECLARED_V0` | GC-4, AI-12, ID-11 | Refusal | Construction reads only the candidates the proposal lists |
| `platform::PPIV_COPIES_AGREE_V0` | GC-12 | Refusal | Every copy of one artifact matches |
| `platform::PPIV_OUTCOME_ANSWERED_V0` | GC-15, CP-13 | Refusal | Every reachable outcome has an answer |
| `platform::PPIV_CARRIED_MATCHES_DETERMINED_V0` | GC-13 | Refusal | What construction wrote matches what it decided |
| `platform::PPIV_NO_EXECUTION_V0` | GC-1, GC-2 | Property | Construction decides without running anything |
| `platform::PPIV_OBLIGATIONS_ORDERED_V0` | GC-3, GC-5 | Property | Each obligation relies only on earlier ones |
| `platform::PPIV_NO_PARTIAL_OUTPUT_V0` | GC-6, AI-8 | Property | A refused construction leaves nothing behind |
| `platform::PPIV_REFUSE_NEVER_REPAIR_V0` | GC-7 | Property | Construction refuses and never repairs |
| `platform::PPIV_NO_ORIGINATED_MEANING_V0` | GC-8, GC-14, MB-13, EV-11 | Property | Construction adds no meaning and no authority |
| `platform::PPIV_REPRODUCIBLE_V0` | GC-9, GC-10 | Property | The same proposal always builds the same snapshot |
| `platform::PPIV_WHOLE_OVER_WHOLE_V0` | GC-11 | Property | Rules about the whole are checked over the whole |

## Machine block

```yaml
envelope:
  identity: platform::PPCN_CONSTRUCTION_V0
  version: 0
  kind: platform_constitution
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  restates: 4a
  obligations: [GC-1, GC-2, GC-3, GC-4, GC-5, GC-6, GC-7, GC-8, GC-9, GC-10, GC-11, GC-12, GC-13, GC-14, GC-15]
  applies_to: [platform_policy, platform_behavior, domain_policy, domain_behavior]
  invariants:
    - platform::PPIV_CANDIDATES_DECLARED_V0
    - platform::PPIV_COPIES_AGREE_V0
    - platform::PPIV_OUTCOME_ANSWERED_V0
    - platform::PPIV_CARRIED_MATCHES_DETERMINED_V0
    - platform::PPIV_NO_EXECUTION_V0
    - platform::PPIV_OBLIGATIONS_ORDERED_V0
    - platform::PPIV_NO_PARTIAL_OUTPUT_V0
    - platform::PPIV_REFUSE_NEVER_REPAIR_V0
    - platform::PPIV_NO_ORIGINATED_MEANING_V0
    - platform::PPIV_REPRODUCIBLE_V0
    - platform::PPIV_WHOLE_OVER_WHOLE_V0
```

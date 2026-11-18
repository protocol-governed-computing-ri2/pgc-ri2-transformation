# Invariant compiler — survey of the standard

This survey asks one question: can RI-2 generate its invariants from the standard's requirements,
instead of writing them by hand? It reads the standard at revision `06749db` and changes nothing.

## Why ask

The invariants are the largest body of authored artifacts: 152 files, against 21 constitutions.
Each one restates a requirement in new words, then adds why, how, cases and discharge. Two rules
force the restatement. RI-2 never copies the standard, and every artifact must stand alone. The
result reads worse than the standard, because each invariant loses the context its requirement
had.

## What the survey found

### 1. The requirements are uniform and short

Every part of the standard but one ends in a section named "Normative invariants". Each entry
there has one format: `- **EX-11.** An event MUST NOT trigger execution (§8).` A tool can read all
347 of them. The median entry is 17 words long. 342 entries cite their own section, so a reader can
always reach the context. Part `1c` states its 17 architectural invariants as headings instead,
such as `### AI-1 — Behavior originates in declaration`. The standard holds 364 requirements in
all.

### 2. The standard separates the rule from its check

The standard sets out a chain of three elements (Enforcement and Refusal §2 and §3):

```
obligation   what a governing element requires of a subject   declared
assertion    the evaluable form of that obligation            derived
rule         predicate and consequence over (S, π)            evaluated
```

**The obligation governs. The assertion is derived from it.** Where the two differ, the obligation
wins and the assertion is defective (EN-4). Derived elements carry provenance, hold no authority,
and "MUST NOT be admitted as independent authoritative source declarations" (GO-9, Governance
Ontology §6). The ontology defines derived as "synthesized deterministically from one or more
declarations".

RI-2's invariants are assertions. RI-2 wrote them by hand and admits them as authored policy. So
generating them does more than simplify the work. It gives them the provenance the standard
requires.

### 3. A derived assertion needs an identity, and no supersession of its own

An assertion must name the obligation it enforces (EN-2). A refusal must say what refused it
(EN-8). So each assertion needs an identity that records can name. As a derived element, its
version follows its sources: the requirement, the decisions that render it, and the tool that
derives it. Nobody supersedes it on its own.

The standard allows the mapping to run both ways. Several assertions may enforce one obligation,
and one assertion may serve several (Enforcement and Refusal §3.1 and §3.2).

### 4. What a tool can derive, and what people must decide

| Fact an assertion holds | Where it comes from | Derivable |
|---|---|---|
| The requirement's identity, text and section | The requirement itself | Fully |
| Where the assertion is checked | Each part names its conformance subject (Conformance Model §3) | Mostly, part by part |
| The evidence class | The Conformance Model's selection rule (§7.5). 184 requirements state a prohibition, which points to structural or comparative evidence | Mostly by default. Some need judgment |
| Refusal or property | EN-1: every obligation needs an assertion that can refuse its violation | Not a choice. People decide only where it refuses |
| The predicate | Nothing in the standard | No. People write it, as code today |

### 5. The current invariants may fall short of EN-1

EN-1 requires every obligation to have "at least one assertion capable of refusing its violation".
The standard calls an assertion that cannot refuse "vacuous" (Enforcement and Refusal §2). 111 of
RI-2's 152 invariants are properties, and many of them refuse nowhere. RI-2's coverage check counts
an obligation as covered when any invariant cites it. The standard asks for more: an assertion that
refuses.

### 6. Some parts judge no platform

Parts 1a and 1b judge the standard's own documents. Parts 7a and 7b judge conformance claims. Their
54 requirements may need no platform assertion at all.

### 7. The standard has parked this exact question

The standard's working copy parks an open question: "Provenance of a generated declaration"
(`doc/parked_rulings.md`). The ontology gives each element exactly one provenance (GO-2), but it
does not say which one a generated declaration has when a person authored its source.

- **If the generated declaration counts as authored,** its provenance hides the generator.
- **If it counts as derived,** nobody may edit it, and it holds no authority (GO-9). That fits
  contracts and workflows. It does not fit a generated constitution or obligation.

The candidate answer admits exactly one authored layer. Every layer generated from it is derived,
carries provenance to its source, and is never edited. The standard parks the ruling until a
generator produces a governing element, and asks for validation against the reference
realization's transformation output first.

An invariant compiler stays clear of the hard case. It generates assertions, which the standard
already makes derived and without authority. The constitution and its decisions form the one
authored layer, and the generated invariants are derived, exactly as the candidate answer says.
So a working compiler is also the validation the parked ruling asks for. Its result can go back
to the standard as evidence for a ruling in `2b` §6.

## What follows

The authored layer can shrink to one small decision per requirement: where it refuses, and the
predicate that refuses it. A tool can generate everything else from the standard and those
decisions. The predicate stays the hard part. Today code holds it. A small condition language could
hold it later, so that a rule is readable and checkable in one place.

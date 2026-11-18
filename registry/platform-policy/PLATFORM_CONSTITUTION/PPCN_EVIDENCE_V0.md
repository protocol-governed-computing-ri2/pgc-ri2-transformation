# PPCN_EVIDENCE_V0 — Constitution: evidence, attestation and provenance

identity: `platform::PPCN_EVIDENCE_V0`

This constitution sets what the platform records about every decision, and what those records can
and cannot do. **Evidence** records a determination. An **attestation** is a party's claim about a
record or artifact. **Provenance** says where a produced element came from. None of the three grants
authority.

| | |
|---|---|
| **Kind** | `platform_constitution`, code `PPCN` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Restates** | Evidence, Attestation & Provenance (`3e`) |
| **Obligations** | EV-1 to EV-19, every requirement of `3e` |
| **Applies to** | Artifacts in all four lanes |

## What it holds

**Every determination writes a record a stranger can check.** The record shows which closure applied
and by what authority, which rules it supplied, what each found, the consequence, and the resulting
state. It names the snapshot, the subject and every captured input. An execution record also shows
the path.

**The record's shape is fixed here, and the profile classifies its fields.** This constitution's
`defines` holds the `determination_record`, split into determinative and observational fields. The
record field classification, `platform::PPEC_V0`, must list exactly these fields, and keep every
determinative field determinative. A profile may treat an observational field as determinative. It
may never do the reverse.

**Evidence is written as the decision is made**, and no decision ever reads it.

**An attestation is a claim, never a proof**, and its chain ends in the profile's trust root.

**Evidence, attestation and provenance grant no authority.**

## The determination record

| Field | Class | Holds |
|---|---|---|
| `record_type` | Determinative | Which activity decided |
| `consequence` | Determinative | Admitted, refused by a rule, or refused because no closure applied |
| `governing_ref` | Determinative | The snapshot or profile the closure came from (EV-17) |
| `subject_ref` | Determinative | What was decided about (EV-17) |
| `input_ref` | Determinative | What was proposed |
| `closure` | Determinative | Each governing element and its authority |
| `rules_supplied` | Determinative | Each invariant the closure supplied |
| `results` | Determinative | What each invariant found |
| `resulting_state` | Determinative | What the consequence allowed |
| `captured_inputs` | Determinative | Each captured input record the decision read (EV-18) |
| `path` | Determinative | Execution only: each step, its outcome, and the continuation it chose (EV-1, EV-19) |
| `occurred_at`, `duration`, `node`, `environment_readings`, `recorder` | Observational | When, how long, where, what the environment measured, and notes on the writing |

## Its invariants

| Invariant | Requirement | Form | Rule |
|---|---|---|---|
| `platform::PPIV_EVIDENCE_FIELDS_CLASSIFIED_V0` | EV-1, EV-5, EV-17, EV-18, EV-19, SM-8, EX-15 | Refusal | The record classification meets the evidence floor |
| `platform::PPIV_EVIDENCE_AT_DETERMINATION_V0` | EV-2, AI-14, RT-8 | Property | Evidence is written as the decision is made |
| `platform::PPIV_CONTENT_CLASSIFIED_V0` | EV-6, EV-7, SM-10 | Property | Only determinative content must repeat, and only it decides |
| `platform::PPIV_ATTESTATION_IDENTIFIED_V0` | EV-8, EV-10 | Property | An attestation names who, what and which property |
| `platform::PPIV_ATTESTATION_IS_CLAIM_V0` | EV-9 | Property | An attestation is a claim, never a proof |
| `platform::PPIV_ELEMENT_PROVENANCE_V0` | EV-12 | Property | Every produced element names its source |
| `platform::PPIV_RECORDS_GRANT_NO_AUTHORITY_V0` | EV-13, EV-14 | Property | Evidence, attestation and provenance grant nothing |
| `platform::PPIV_IDENTITIES_SEPARATE_V0` | EV-15 | Property | Four identities stay apart |
| `platform::PPIV_INDEPENDENTLY_CHECKABLE_V0` | EV-16, SM-12, AI-16 | Property | A stranger can check every record |
| `platform::PPIV_REPLAY_READS_CAPTURED_INPUTS_V0` | EV-18 | Property | Replay reads captured inputs, never evidence |
| `platform::PPIV_REFUSALS_EVIDENCED_V0` | EN-12, EN-13, EV-3, EV-4, AI-15 | Property | Refusals leave full evidence, and evidence decides nothing. Held by the enforcement constitution |
| `platform::PPIV_NO_ORIGINATED_MEANING_V0` | GC-8, GC-14, MB-13, EV-11 | Property | Construction adds no meaning and no authority. Held by the construction constitution |

## Conditions it defines

**This constitution states each rule below as a condition, in the condition language.**
The checker evaluates the condition, and refuses where it finds a violation.

| Condition | Refuses |
|---|---|
| `classification_misses_the_evidence_floor` | The record field classification misses the determination record's floor |

## Machine block

```yaml
envelope:
  identity: platform::PPCN_EVIDENCE_V0
  version: 0
  kind: platform_constitution
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  restates: 3e
  obligations: [EV-1, EV-2, EV-3, EV-4, EV-5, EV-6, EV-7, EV-8, EV-9, EV-10, EV-11, EV-12, EV-13, EV-14, EV-15, EV-16, EV-17, EV-18, EV-19]
  applies_to: [platform_policy, platform_behavior, domain_policy, domain_behavior]
  defines:
    determination_record:
      required: true
      holds: mapping
      fields:
        determinative:
          required: true
          holds: mapping
          fields:
            record_type: {required: true, holds: one_of, values: [transformation, construction, acceptance, execution, derivation]}
            consequence: {required: true, holds: one_of, values: [admitted, refused_by_rule, refused_closure_failure]}
            governing_ref: {required: true, holds: identity}
            subject_ref: {required: true, holds: word}
            input_ref: {required: true, holds: word}
            closure: {required: true, holds: list, of: mapping, fields: {element: {required: true, holds: identity}, authority: {required: true, holds: word}}}
            rules_supplied: {required: true, holds: list, of: identity}
            results: {required: true, holds: list, of: mapping, fields: {invariant: {required: true, holds: identity}, result: {required: true, holds: one_of, values: [holds, violated]}, violations: {required: true, holds: list, of: word}}}
            resulting_state: {required: true, holds: word}
            captured_inputs: {required: true, holds: list, of: identity}
            path: {required: false, holds: list, of: mapping, fields: {step: {required: true, holds: word}, outcome: {required: true, holds: word}, continuation: {required: true, holds: word}}}
        observational:
          required: true
          holds: mapping
          fields:
            occurred_at: {required: true, holds: word}
            duration: {required: true, holds: word}
            node: {required: true, holds: word}
            environment_readings: {required: false, holds: list, of: word}
            recorder: {required: true, holds: word}
  invariants:
    - platform::PPIV_EVIDENCE_FIELDS_CLASSIFIED_V0
    - platform::PPIV_EVIDENCE_AT_DETERMINATION_V0
    - platform::PPIV_CONTENT_CLASSIFIED_V0
    - platform::PPIV_ATTESTATION_IDENTIFIED_V0
    - platform::PPIV_ATTESTATION_IS_CLAIM_V0
    - platform::PPIV_ELEMENT_PROVENANCE_V0
    - platform::PPIV_RECORDS_GRANT_NO_AUTHORITY_V0
    - platform::PPIV_IDENTITIES_SEPARATE_V0
    - platform::PPIV_INDEPENDENTLY_CHECKABLE_V0
    - platform::PPIV_REPLAY_READS_CAPTURED_INPUTS_V0
  conditions:
    - condition: classification_misses_the_evidence_floor
      over: closure
      kind: record_field_classification
      let:
        - name: floors
          value: 'artifacts("platform_constitution").filter(c, "determination_record" in keys(get(c, "declaration.defines"))).map(c, c.declaration.defines.determination_record.fields)'
        - name: obs
          value: 'size(floors) > 0 ? keys(floors[0].observational.fields) : []'
        - name: names
          value: 'size(floors) > 0 ? distinct(keys(floors[0].determinative.fields) + obs) : []'
        - name: have
          value: 'x.declaration.fields.map(e, e.field)'
        - name: misses
          value: 'names.map(n, !(n in have) ? n + " left out" : (!(n in obs) && lookup(x.declaration.fields, "field", n, "class") != "determinative") ? n + " must stay determinative" : (get(floors[0], (n in obs ? "observational" : "determinative") + ".fields." + n + ".required") == true && lookup(x.declaration.fields, "field", n, "in") != "every_record") ? n + " belongs in every record" : "").filter(s, s != "") + distinct(have).filter(n, !(n in names)).map(n, n + " is not in the record")'
      when: 'size(floors) > 0'
      check: 'size(misses) == 0'
      at: declaration.fields
      says: 'join(misses, "; ")'
```

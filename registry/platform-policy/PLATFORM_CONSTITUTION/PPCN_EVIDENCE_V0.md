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
| **Standard revision** | `06749db` |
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

## How each requirement is enforced

**The machine block's `enforcement` holds one row for each requirement of part `3e`.** A row
names where the rule runs, and the condition the checker reports when it refuses. A row with no
condition names its gap instead: `pending` when a later activity or slice refuses it,
`by_construction` when construction's own code makes it hold, and `not_platform` when it binds
the standard. `tools/derive_assertions.py` turns each row into one invariant, named after its
requirement: the row for EV-1 gives `platform::PPIV_EV_1_V0`. Read each requirement
in part `3e` of the standard, at the revision this constitution names.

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
    - platform::PPIV_EV_1_V0
    - platform::PPIV_EV_2_V0
    - platform::PPIV_EV_3_V0
    - platform::PPIV_EV_4_V0
    - platform::PPIV_EV_5_V0
    - platform::PPIV_EV_6_V0
    - platform::PPIV_EV_7_V0
    - platform::PPIV_EV_8_V0
    - platform::PPIV_EV_9_V0
    - platform::PPIV_EV_10_V0
    - platform::PPIV_EV_11_V0
    - platform::PPIV_EV_12_V0
    - platform::PPIV_EV_13_V0
    - platform::PPIV_EV_14_V0
    - platform::PPIV_EV_15_V0
    - platform::PPIV_EV_16_V0
    - platform::PPIV_EV_17_V0
    - platform::PPIV_EV_18_V0
    - platform::PPIV_EV_19_V0
  standard_revision: "06749db"
  enforcement:
    - {requirement: EV-1, title: "the record classification meets the evidence floor", checked: construction.composition, refuses_when: classification_misses_the_evidence_floor, evidence: observational}
    - {requirement: EV-2, title: "evidence is written as the decision is made", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "parity: record checks", reason: "Construction writes the record in the same run that decides"}
    - {requirement: EV-3, title: "refusals leave full evidence, and evidence decides nothing", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "parity: record checks", reason: "Same as AI-14"}
    - {requirement: EV-4, title: "refusals leave full evidence, and evidence decides nothing", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "test to write", reason: "Same as AI-15"}
    - {requirement: EV-5, title: "the record classification meets the evidence floor", checked: construction.composition, refuses_when: classification_misses_the_evidence_floor, evidence: observational}
    - {requirement: EV-6, title: "only determinative content must repeat, and only it decides", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "parity: determinative field made observational", reason: "The record's time is observational. Its other fields are the same on every run"}
    - {requirement: EV-7, title: "only determinative content must repeat, and only it decides", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "test to write", reason: "Same as EV-6, from the reading side"}
    - {requirement: EV-8, title: "an attestation names who, what and which property", checked: acceptance, evidence: structural, gap: pending, reason: "Slice 1 has no attestation"}
    - {requirement: EV-9, title: "an attestation is a claim, never a proof", checked: acceptance, evidence: structural, gap: pending, reason: "Slice 1 has no attestation"}
    - {requirement: EV-10, title: "an attestation names who, what and which property", checked: acceptance, evidence: structural, gap: pending, reason: "Slice 1 has no attestation"}
    - {requirement: EV-11, title: "construction adds no meaning and no authority", checked: construction.throughout, evidence: derivational, gap: pending, reason: "Slice 1 has no attestation"}
    - {requirement: EV-12, title: "every produced element names its source", checked: construction.throughout, evidence: derivational, gap: pending, reason: "A condition is still to write. Refuse a generated invariant without provenance. The contract states this only in prose today"}
    - {requirement: EV-13, title: "evidence, attestation and provenance grant nothing", checked: construction.throughout, evidence: structural, gap: pending, reason: "A condition is still to write. Same as GC-8"}
    - {requirement: EV-14, title: "evidence, attestation and provenance grant nothing", checked: construction.throughout, evidence: structural, gap: pending, reason: "A condition is still to write. Same as GC-8"}
    - {requirement: EV-15, title: "four identities stay apart", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "test to write", reason: "Snapshot, record and actor identities take different forms"}
    - {requirement: EV-16, title: "a stranger can check every record", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "parity: record checks", reason: "Same as AI-16"}
    - {requirement: EV-17, title: "the record classification meets the evidence floor", checked: construction.composition, refuses_when: classification_misses_the_evidence_floor, evidence: observational}
    - {requirement: EV-18, title: "the record classification meets the evidence floor", checked: construction.composition, refuses_when: classification_misses_the_evidence_floor, evidence: observational}
    - {requirement: EV-19, title: "the record classification meets the evidence floor", checked: construction.composition, refuses_when: classification_misses_the_evidence_floor, evidence: observational}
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

# PPEC_V0 — Record field classification

identity: `platform::PPEC_V0`

Every activity that decides something returns a determination record. This artifact lists every
field such a record holds and gives each field one class. A **determinative** field must come out
the same every time the same decision runs again. An **observational** field may differ between
runs, and no decision may ever read it. The platform writes no field this artifact leaves out.

The evidence constitution, `platform::PPCN_EVIDENCE_V0`, defines the record's fields and the floor
this classification must meet. This artifact lists exactly those fields. It keeps every field the
floor calls determinative as determinative.

| | |
|---|---|
| **Kind** | `record_field_classification`, code `PPEC` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Requirement** | EV-5, EV-6, EV-7, EV-18 |
| **Checklist answer** | A-19: the determination contract's default classification |

## Why it is declared

A checker that replays a decision compares the determinative fields and ignores the rest. If the
platform let the checker guess which fields to compare, the checker would decide for itself what
governance meant. So the platform declares the split here, and the checker reads it (`3e` §5.2).

## Determinative fields

These fields must be identical whenever the same state, proposal and closure meet again (EV-6).

| Field | Records | In which records |
|---|---|---|
| `record_type` | Which activity decided | Every record |
| `consequence` | Admitted, refused under a rule, or refused because no closure applied | Every record |
| `governing_ref` | Where the closure came from | Every record |
| `subject_ref` | What the activity decided about | Every record |
| `input_ref` | What was proposed | Every record |
| `closure` | Each governing element that applied, and its authority | Every record |
| `rules_supplied` | Each rule the closure supplied | Every record |
| `results` | What each rule found, and any violations | Every record |
| `resulting_state` | What the consequence allowed, and that nothing else went ahead | Every record |
| `captured_inputs` | Each captured input the decision used. Each one lives in its own record (EV-18) | Every record |
| `path` | The steps execution took | Execution records only |

## Observational fields

These fields may differ between runs. No decision reads them (EV-7). They still count as evidence,
and the platform keeps them.

| Field | Records |
|---|---|
| `occurred_at` | When the decision happened |
| `duration` | How long it took |
| `node` | Which node ran it |
| `environment_readings` | What the environment measured at the time |
| `recorder` | What the platform noted about writing the record |

**A value that can change a consequence is a captured input, never an observational field.** If a
time or a node identity must affect a result, the platform captures it as an input first (`3e`
§5.3).

## Machine block

```yaml
envelope:
  identity: platform::PPEC_V0
  version: 0
  kind: record_field_classification
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  requirement: [EV-5, EV-6, EV-7, EV-18]
  record_types: [transformation, construction, acceptance, execution, derivation]
  fields:
    - {field: record_type, class: determinative, in: every_record}
    - {field: consequence, class: determinative, in: every_record}
    - {field: governing_ref, class: determinative, in: every_record}
    - {field: subject_ref, class: determinative, in: every_record}
    - {field: input_ref, class: determinative, in: every_record}
    - {field: closure, class: determinative, in: every_record}
    - {field: rules_supplied, class: determinative, in: every_record}
    - {field: results, class: determinative, in: every_record}
    - {field: resulting_state, class: determinative, in: every_record}
    - {field: captured_inputs, class: determinative, in: every_record}
    - {field: path, class: determinative, in: [execution]}
    - {field: occurred_at, class: observational, in: every_record}
    - {field: duration, class: observational, in: every_record}
    - {field: node, class: observational, in: every_record}
    - {field: environment_readings, class: observational, in: every_record}
    - {field: recorder, class: observational, in: every_record}
  unlisted_field: never_written
  observational_read_by: nothing
  provenance:
    seed: platform::SEED_POLICY_LOCAL_UNSIGNED_V0
    items: [A-19]
```

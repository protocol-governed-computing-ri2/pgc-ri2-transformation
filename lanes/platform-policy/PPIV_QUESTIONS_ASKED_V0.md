# PPIV_QUESTIONS_ASKED_V0 — An open question is asked, never guessed

identity: `platform::PPIV_QUESTIONS_ASKED_V0`

**A phase that cannot determine a value records an open question against a named owner. An
unresolved blocking question makes its document inadmissible.**

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_GOVERNED_TRANSFORMATION_V0` |
| **Requirement** | TR-9 |
| **Form** | Property |
| **Proven by** | Observation and structure |
| **Checked** | At every transformation, when its phases are judged |
| **Accepted by** | The platform architect |

## Why

A placeholder reads as decided to every later phase. The next phase then answers the question by
invention.

## How construction keeps it

An unanswered checklist question stays unmarked and names its owner. The seed tool refuses to draft
from a checklist with an unanswered blocking question.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Observation** | A checklist with one blocking question unanswered | The seed tool refuses it and names the question |
| **Structural** | The transformation engine's code | No path fills a value the human has not given |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_QUESTIONS_ASKED_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_GOVERNED_TRANSFORMATION_V0
  requirement: [TR-9]
  form: property
  checked: transformation
  discharge:
    observational:
      shows: unanswered_blocking_question_is_refused
    structural:
      absent: value_filled_without_an_answer
```

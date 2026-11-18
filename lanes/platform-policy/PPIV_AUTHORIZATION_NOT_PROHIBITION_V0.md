# PPIV_AUTHORIZATION_NOT_PROHIBITION_V0 — Authorization decides existence, prohibition decides occurrence

identity: `platform::PPIV_AUTHORIZATION_NOT_PROHIBITION_V0`

**Construction settles authorization: what may exist. Each later determination settles prohibition:
whether an authorized thing may happen now.** Neither stands in for the other.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_GOVERNANCE_V0` |
| **Requirement** | GS-4, AI-3 |
| **Form** | Property |
| **Proven by** | Structure |
| **Checked** | Throughout construction |
| **Accepted by** | The platform architect |

## Why

Withholding authorization removes a thing everywhere. A prohibition forbids it only in some states.
Merging the two would also merge construction with execution (AI-3).

## How construction keeps it

Construction checks existence. Execution evaluates occurrence rules against each interaction.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Structural** | The platform's code | Construction evaluates no occurrence rule, and execution changes no authorization |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_AUTHORIZATION_NOT_PROHIBITION_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_GOVERNANCE_V0
  requirement: [GS-4, AI-3]
  form: property
  checked: construction.throughout
  discharge:
    structural:
      absent: authorization_and_prohibition_merged
```

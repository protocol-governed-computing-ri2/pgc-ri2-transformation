# CAPABILITY_MAP — What each answer implies

identity: `platform::CAPABILITY_MAP`

Nobody chooses a platform's capabilities or read operations. This map works them out from a
platform ledger's answers. Every platform ledger shares it. The transformation reads the map with
one platform ledger and drafts each artifact the answers imply. The tool below names the questions
behind each artifact.

## How a row applies

- **A row applies when its answer is chosen** in the ledger. For a value question, the row names the
  value, such as `days: a number`.
- **Each need of an applying row must hold too.** A need is another chosen answer, or one of several
  joined by `or`. When a need fails, the answers contradict each other, and the tool refuses the
  ledger.
- **The platform's set is every artifact that some applying row implies.** An artifact that two rows
  imply appears once.

## Read operations

A platform with an inspection read surface answers the four questions of `5b` §10. Each read
operation reads the projections its needs name. A platform whose capabilities carry deterministic budgets also answers how
much fuel each component's runs used against the fuel each run earned.

| When | Implies | Needs |
|---|---|---|
| A-1 · inspection read surface | `platform::PBRO_ARTIFACT_BY_IDENTITY` | A-5 · identity index; A-5 · canonical form |
| A-1 · inspection read surface | `platform::PBRO_ARTIFACTS_BY_KIND` | A-5 · kind index |
| A-1 · inspection read surface | `platform::PBRO_GOVERNANCE_OF` | A-5 · identity index; A-5 · canonical form |
| A-1 · inspection read surface | `platform::PBRO_DETERMINATIONS_ABOUT` | A-5 · identity index |
| A-1 · inspection read surface | `platform::PBRO_SNAPSHOT_SELF` | A-5 · store index; A-5 · identity index |
| A-1 · inspection read surface | `platform::PBRO_WRITERS_OF` | A-5 · identity index; A-5 · kind index; A-5 · canonical form |
| A-1 · inspection read surface | `platform::PBRO_TRANSITIONS_OF` | A-5 · identity index; A-5 · kind index; A-5 · canonical form |
| A-1 · inspection read surface | `platform::PBRO_OPERATIONS` | A-5 · kind index; A-5 · canonical form |
| C10-1 · yes, with a routable BUDGET_EXHAUSTED outcome | `platform::PBRO_PROFILE` | A-5 · kind index; A-5 · canonical form |

## Capabilities

A platform capability serves a platform workflow. A domain declares its own capabilities, including
those that write the stores it uses (Architecture §15). A platform capability may also be a door: the
one way a domain's own side effect reaches something the platform keeps. The mutable record class
implies the door to a domain's records, as mutating external effects imply the door to the outside
world. Keyed hashing implies the door to the domain's secret. Every other store class implies no platform capability.

| When | Implies | Needs |
|---|---|---|
| A-8 · days: a number | `platform::PBCT_EVIDENCE_EXPIRY_DUE` | — |
| A-8 · days: a number | `platform::PBCS_EXPIRE_EVIDENCE` | — |
| C3-1 · mutable record | `platform::PBCS_STORE_RECORDS` | C3-3 · one transaction per execution |
| C4-1 · yes | `platform::PBCS_RECORD_ATTEMPT` | B-8 · crash-recovery or crash-recovery with partitions |
| C6-1 · observing | `platform::PBCS_OBSERVE_EXTERNAL` | — |
| C6-1 · mutating | `platform::PBCS_MUTATE_EXTERNAL` | C6-2 · intent, receipt and reconcile |
| C14-1 · yes | `platform::PBCS_KEYED_HASH` | C14-2 · a local secrets file for each domain |

## Checking a platform against the map

`tools/ledger/check_capabilities.py` applies this map to one platform ledger. It compares the result with the read
operations and capabilities a proposal lists, and reports each one missing and each one the
answers do not imply.

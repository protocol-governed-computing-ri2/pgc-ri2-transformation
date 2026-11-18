# PPIV_INHERITANCE_AND_IMPORT_DECLARED_V0 — Governance moves only by declaration

identity: `platform::PPIV_INHERITANCE_AND_IMPORT_DECLARED_V0`

**Governance passes to a subject only by declared inheritance or declared import. Containment
carries none: a folder, a namespace or a lane grants no governance.** An import never extends the
imported element's authority.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_CLOSURE_AUTHORITY_V0` |
| **Requirement** | CA-8, CA-9 |
| **Form** | Property |
| **Proven by** | Observation and structure |
| **Checked** | Throughout construction |
| **Accepted by** | The platform architect |

## Why

Governance gained by location is governance nobody admitted. A boundary crossed silently is a
closure nobody can enumerate.

## How construction keeps it

Each artifact's governance is what its own envelope names. At genesis the closure holds no
inheritance and no import.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Structural** | Construction's code | No path gives an artifact governance from its folder, namespace or lane |
| **Observation** | The genesis closure | It holds no inheritance and no import |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_INHERITANCE_AND_IMPORT_DECLARED_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_CLOSURE_AUTHORITY_V0
  requirement: [CA-8, CA-9]
  form: property
  checked: construction.throughout
  discharge:
    observational:
      shows: genesis_closure_has_no_inheritance_or_import
    structural:
      absent: governance_from_containment
```

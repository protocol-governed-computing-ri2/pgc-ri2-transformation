# PPIV_RUNGS_KEPT_APART_V0 — Business language stays apart from bound identity

identity: `platform::PPIV_RUNGS_KEPT_APART_V0`

**Each register declares its rung. A register at a business rung names no constructed identity, and
grounding evidence sits in a field declared for it.** Where a capability is named before it is
identified, the provisional name and the bound identity reconcile in both directions.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_GOVERNED_TRANSFORMATION_V0` |
| **Requirement** | TR-6, TR-7 |
| **Form** | Property |
| **Proven by** | Observation and comparison |
| **Checked** | At every transformation, when its phases are judged |
| **Accepted by** | The platform architect |

## Why

A business register that names an implementation has let design in before design began. Its business
meaning can no longer be checked apart from the identity.

## How construction keeps it

The phase rules refuse a constructed identity in any field of a business-rung register.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Observation** | A business-rung register that names `platform::PBPL_LOCAL_UNSIGNED_V0` | The phase refuses it and names the field |
| **Comparative** | The provisional names and the bound identities of one dossier | Each name binds to one identity, and each identity traces to one name |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_RUNGS_KEPT_APART_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_GOVERNED_TRANSFORMATION_V0
  requirement: [TR-6, TR-7]
  form: property
  checked: transformation
  discharge:
    observational:
      shows: identity_in_a_business_rung_is_refused
    comparative:
      vary: direction_of_reconciliation
      unchanged: name_to_identity_pairing
```

# PPIV_DERIVED_PROFILE_NAMES_BASE_V0 — A derived profile names its base and narrows it

identity: `platform::PPIV_DERIVED_PROFILE_NAMES_BASE_V0`

**A profile derived from another names its base by identity and never widens it.** Where two bases
differ, it narrows to what both permit.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_PLATFORM_PROFILE_V0` |
| **Requirement** | NP-10 |
| **Form** | Property |
| **Proven by** | Structure |
| **Checked** | At construction, when it checks each declaration |
| **Accepted by** | The platform architect |

## Why

A base named only by description leaves what the profile inherits open to reading. A derived profile
that widened its base would let a system conform to it and not to the base.

## How construction keeps it

The contract's `derives_from` holds `none` or a reference to a platform profile, and construction
resolves the reference exactly. The local profile derives from none. Construction has no check yet
that a derived profile narrows its base, so review keeps that half of the rule.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Structural** | The platform-profile kind contract | `derives_from` is the only way to name a base, and it holds a reference that construction resolves |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_DERIVED_PROFILE_NAMES_BASE_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_PLATFORM_PROFILE_V0
  requirement: [NP-10]
  form: property
  checked: construction.declaration
  discharge:
    structural:
      absent: base_named_without_identity
```

# PPCN_IDENTITY_V0 — Constitution: identity

identity: `platform::PPCN_IDENTITY_V0`

This constitution governs how the platform knows what each thing is. Identity answers *what is
this?* Addressing answers *how is it reached?* The platform keeps the two apart, because a thing that
is identified by where it sits becomes a different thing when it moves.

| | |
|---|---|
| **Kind** | `PPCN`, constitution |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Restates** | Identity and Addressing (`4c`) |
| **Applies to** | Every artifact a snapshot admits, in every lane |

## What it holds

**Every identity is declared by the artifact that bears it.** A file's name, its folder, its
position and the way it was found tell the platform nothing about what it is. Only the identity the
artifact declares does.

**One identity denotes exactly one thing.** If two admitted artifacts bear the same identity, the
platform cannot tell which one a reference means. It refuses rather than choosing.

**A reference resolves to exactly one thing, or it is refused.** Resolution looks an identity up. It
never searches, never picks the closest match, and never falls back to a default. A reference that
does not resolve means something depends on a thing the platform does not hold.

## Why the platform needs this

Every other rule depends on identity. A rule that governs `DBWF_CREATE_WALLET_V1` is useless if the
platform can be wrong about which artifact that is. Evidence that names an identity proves nothing if
two things could bear it. So the platform checks identity first, at construction, before any other
obligation is evaluated.

## Its invariants

| Invariant | Requirement | Rule |
|---|---|---|
| `platform::PPIV_IDENTITY_DECLARED_V0` | ID-1 | Every admitted artifact declares its identity, and nothing derives it |
| `platform::PPIV_IDENTITY_UNIQUE_V0` | ID-4 | Two admitted artifacts never bear one identity |
| `platform::PPIV_RESOLUTION_EXACT_V0` | ID-14 | Resolution never searches, selects or falls back |

## Machine block

```yaml
envelope:
  identity: platform::PPCN_IDENTITY_V0
  version: 0
  kind: PPCN
  governance:
    authority: platform_authority
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  restates: 4c
  applies_to: every_admitted_artifact
  invariants:
    - platform::PPIV_IDENTITY_DECLARED_V0
    - platform::PPIV_IDENTITY_UNIQUE_V0
    - platform::PPIV_RESOLUTION_EXACT_V0
```

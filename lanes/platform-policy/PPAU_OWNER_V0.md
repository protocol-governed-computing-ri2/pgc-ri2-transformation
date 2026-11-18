# PPAU_OWNER_V0 — Authority: the owner

identity: `platform::PPAU_OWNER_V0`

The owner is the root authority. It comes into being at genesis, and it decides what the platform
must guarantee: it accepts every change to the platform profile and the environment profile, and it
constitutes every other authority. The platform authority builds the platform. The owner judges
what the platform claims. Keeping the two apart makes the profile external to the platform that
claims it (`6a` §6).

| | |
|---|---|
| **Kind** | `authority`, code `PPAU` |
| **Lane** | Platform policy |
| **Authority** | Itself. The root authority governs its own constituting act |
| **Proposed by** | The platform architect |
| **Accepted by** | The domain-side party: the owner, until a domain exists |

## The five answers

| Question (`2e` §3.2) | Answer |
|---|---|
| **Who** | The owner |
| **Constituted by** | The genesis act. It is the one root authority |
| **Subjects** | Platform profiles, environment profiles and authorities |
| **Decisions only it may make** | Accepting a profile change, and constituting an authority |
| **Relations** | Nothing above it. Nothing beside it at genesis |

## Machine block

```yaml
envelope:
  identity: platform::PPAU_OWNER_V0
  version: 0
  kind: authority
  governance:
    authority: platform::PPAU_OWNER_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [domain_side_party]
declaration:
  who: owner
  constituted_by: genesis
  jurisdiction:
    subjects: [platform_profile, environment_profile, authority]
    decisions: [accept_profile_change, constitute_authority]
  relations:
    above: []
    beside: []
```

# PPAU_DOMAINS_V0 — Authority: the domains

identity: `platform::PPAU_DOMAINS_V0`

The domains authority decides each domain's policy and behavior: its profile, constitution and
invariants, and every artifact its ledger generates. The owner constitutes it at genesis. It stands
beside the platform authority and governs nothing on the platform side, so platform rules and
domain rules each have one authority.

| | |
|---|---|
| **Kind** | `authority`, code `PPAU` |
| **Lane** | Platform policy |
| **Authority** | The owner, `platform::PPAU_OWNER_V0`, which constitutes it |
| **Proposed by** | The platform architect |
| **Accepted by** | The domain-side party: the owner, until a domain exists |

## The five answers

| Question (`2e` §3.2) | Answer |
|---|---|
| **Who** | The domains authority |
| **Constituted by** | The owner, `platform::PPAU_OWNER_V0` |
| **Subjects** | Every domain policy kind, and every domain behavior kind |
| **Decisions only it may make** | Accepting a change to a domain's policy, and accepting a change to a domain's behavior |
| **Relations** | The owner above it |

A domain that is a concern names this authority in its profile. A domain that claims authority of
its own constitutes a domain authority (`DPAU`) under it.

## Machine block

```yaml
envelope:
  identity: platform::PPAU_DOMAINS_V0
  version: 0
  kind: authority
  governance:
    authority: platform::PPAU_OWNER_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [domain_side_party]
declaration:
  who: domains
  constituted_by: platform::PPAU_OWNER_V0
  jurisdiction:
    subjects:
      - domain_profile
      - domain_constitution
      - domain_invariant
      - domain_authority
      - actor
      - intent
      - workflow
      - capability_contract
      - domain_capability_transform
      - domain_capability_side_effect
      - domain_event
      - runtime_binding
      - transport_ingress
      - transport_egress
    decisions: [accept_domain_policy_change, accept_domain_behavior_change]
  relations:
    above: [platform::PPAU_OWNER_V0]
    beside: []
```

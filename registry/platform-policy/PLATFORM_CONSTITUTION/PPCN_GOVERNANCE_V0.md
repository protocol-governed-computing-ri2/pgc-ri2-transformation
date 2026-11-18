# PPCN_GOVERNANCE_V0 — Constitution: governance

identity: `platform::PPCN_GOVERNANCE_V0`

This constitution sets what governance is on this platform. Governance is a declared relation
between a governing element and a subject. Both ends must agree. Only what is authorized exists, and
the rules are ordinary artifacts, governed like everything else.

| | |
|---|---|
| **Kind** | `platform_constitution`, code `PPCN` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Restates** | Governance Standard (`2a`) |
| **Obligations** | GS-1 to GS-9, every requirement of `2a` |
| **Applies to** | Artifacts in all four lanes |

## What it holds

**A governing relation exists only by declaration**, and both of its ends must agree.

**Nothing exists that was not authorized.** Construction settles what may exist. Later
determinations settle what may happen now.

**Every rule is an ordinary artifact**: admitted, identified, superseded and governed like any other.

**Rules compose by dominance, in any order.** Refuse dominates constrain, and constrain dominates
admit.

## Its invariants

| Invariant | Requirement | Form | Rule |
|---|---|---|---|
| `platform::PPIV_BOTH_ENDS_AGREE_V0` | GS-2 | Refusal | Both ends of a governing relation agree |
| `platform::PPIV_RELATION_DECLARED_V0` | GS-1, AI-2 | Property | A governing relation exists only by declaration |
| `platform::PPIV_POSITIVE_AUTHORIZATION_V0` | GS-3 | Property | Nothing exists that was not authorized |
| `platform::PPIV_AUTHORIZATION_NOT_PROHIBITION_V0` | GS-4, AI-3 | Property | Authorization decides existence, prohibition decides occurrence |
| `platform::PPIV_GOVERNANCE_IS_ARTIFACT_V0` | GS-5, GS-6, GS-7 | Property | Every governing element is an ordinary, governed artifact |
| `platform::PPIV_DOMINANCE_COMPOSITION_V0` | GS-8, SM-5, SM-5a, AI-7 | Property | Rules compose by dominance, in any order |
| `platform::PPIV_CONCEPTS_SEPARATE_V0` | CA-1, CA-6, GS-9, GO-10 | Property | Authority, ownership, scope and concern stay apart. Held by the closure-and-authority constitution |

## Conditions it defines

**This constitution states each rule below as a condition, in the condition language.**
The checker evaluates the condition, and refuses where it finds a violation.

| Condition | Refuses |
|---|---|
| `governing_relation_ends_disagree` | A constitution lists an invariant that names another constitution |
| `governing_relation_ends_disagree` | An invariant names a constitution that does not list it |
| `governing_relation_ends_disagree` | An environment profile serves a profile that refers to another |
| `governing_relation_ends_disagree` | A profile refers to an environment profile that serves another |
| `governing_relation_ends_disagree` | A kind contract is for a kind the registry binds to another contract |
| `governing_relation_ends_disagree` | A kind contract and the vocabulary disagree on the governance assertion |

## Machine block

```yaml
envelope:
  identity: platform::PPCN_GOVERNANCE_V0
  version: 0
  kind: platform_constitution
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  restates: 2a
  obligations: [GS-1, GS-2, GS-3, GS-4, GS-5, GS-6, GS-7, GS-8, GS-9]
  applies_to: [platform_policy, platform_behavior, domain_policy, domain_behavior]
  invariants:
    - platform::PPIV_BOTH_ENDS_AGREE_V0
    - platform::PPIV_RELATION_DECLARED_V0
    - platform::PPIV_POSITIVE_AUTHORIZATION_V0
    - platform::PPIV_AUTHORIZATION_NOT_PROHIBITION_V0
    - platform::PPIV_GOVERNANCE_IS_ARTIFACT_V0
    - platform::PPIV_DOMINANCE_COMPOSITION_V0
  conditions:
    - condition: governing_relation_ends_disagree
      over: closure
      kind: platform_constitution
      each: 'x.declaration.invariants.filter(i, i in admitted)'
      check: 'get(admitted[it], "declaration.constitution") == x.envelope.identity'
      blame: '[x.envelope.identity, it]'
      at: declaration
      says: 'x.envelope.identity + " lists " + it + ", which names " + string(get(admitted[it], "declaration.constitution"))'
    - condition: governing_relation_ends_disagree
      over: closure
      kind: platform_invariant
      when: 'x.declaration.constitution in admitted'
      check: 'x.envelope.identity in admitted[x.declaration.constitution].declaration.invariants'
      blame: '[x.declaration.constitution, x.envelope.identity]'
      at: declaration
      says: 'x.envelope.identity + " names " + x.declaration.constitution + ", which does not list it"'
    - condition: governing_relation_ends_disagree
      over: closure
      kind: environment_profile
      let:
        - name: served
          value: 'x.declaration.serves'
        - name: back
          value: 'served in admitted ? get(admitted[served], "declaration.refers_to.environment_profile") : null'
      when: 'served in admitted'
      check: 'back == x.envelope.identity'
      blame: '[x.envelope.identity, served]'
      at: declaration
      says: 'x.envelope.identity + " serves " + served + ", which refers to " + string(back)'
    - condition: governing_relation_ends_disagree
      over: closure
      kind: platform_profile
      let:
        - name: env
          value: 'x.declaration.refers_to.environment_profile'
      when: 'env in admitted'
      check: 'admitted[env].declaration.serves == x.envelope.identity'
      blame: '[x.envelope.identity, env]'
      at: declaration
      says: 'x.envelope.identity + " refers to " + env + ", which serves " + admitted[env].declaration.serves'
    - condition: governing_relation_ends_disagree
      over: closure
      kind: kind_contract
      let:
        - name: reg
          value: 'lookup(vocab.registry, "kind", x.declaration.contract_for, "contract")'
      when: 'vocabulary_id in admitted'
      check: 'reg == x.envelope.identity'
      blame: '[x.envelope.identity, vocabulary_id]'
      at: declaration
      says: 'x.envelope.identity + " is for " + x.declaration.contract_for + ", but the registry names " + string(reg)'
    - condition: governing_relation_ends_disagree
      over: closure
      kind: kind_contract
      let:
        - name: said
          value: 'lookup(vocab.vocabulary, "kind", x.declaration.contract_for, "governance_assertion")'
      when: 'vocabulary_id in admitted'
      check: 'said == x.declaration.governance_assertion'
      blame: '[x.envelope.identity, vocabulary_id]'
      at: declaration
      says: 'x.envelope.identity + " says " + x.declaration.governance_assertion + " for " + x.declaration.contract_for + ", the vocabulary says " + string(said)'
```

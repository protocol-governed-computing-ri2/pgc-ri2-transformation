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
| **Standard revision** | `06749db` |
| **Applies to** | Artifacts in all four lanes |

## What it holds

**A governing relation exists only by declaration**, and both of its ends must agree.

**Nothing exists that was not authorized.** Construction settles what may exist. Later
determinations settle what may happen now.

**Every rule is an ordinary artifact**: admitted, identified, superseded and governed like any other.

**Rules compose by dominance, in any order.** Refuse dominates constrain, and constrain dominates
admit.

## How each requirement is enforced

**The machine block's `enforcement` holds one row for each requirement of part `2a`.** A row
names where the rule runs, and the condition the checker reports when it refuses. A row with no
condition names its gap instead: `pending` when a later activity or slice refuses it,
`by_construction` when construction's own code makes it hold, and `not_platform` when it binds
the standard. `tools/derive_assertions.py` turns each row into one invariant, named after its
requirement: the row for GS-1 gives `platform::PPIV_GS_1_V0`. Read each requirement
in part `2a` of the standard, at the revision this constitution names.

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
    - platform::PPIV_GS_1_V0
    - platform::PPIV_GS_2_V0
    - platform::PPIV_GS_3_V0
    - platform::PPIV_GS_4_V0
    - platform::PPIV_GS_5_V0
    - platform::PPIV_GS_6_V0
    - platform::PPIV_GS_7_V0
    - platform::PPIV_GS_8_V0
    - platform::PPIV_GS_9_V0
  standard_revision: "06749db"
  enforcement:
    - {requirement: GS-1, title: "a governing relation exists only by declaration", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "parity: governed by an operational artifact", reason: "Construction reads governance only from the governance fields"}
    - {requirement: GS-2, title: "both ends of a governing relation agree", checked: construction.composition, refuses_when: governing_relation_ends_disagree, evidence: observational}
    - {requirement: GS-3, title: "nothing exists that was not authorized", checked: construction.throughout, refuses_when: kind_absent_or_unregistered, evidence: observational, reason: "Same as AI-6"}
    - {requirement: GS-4, title: "authorization decides existence, prohibition decides occurrence", checked: construction.throughout, evidence: structural, gap: pending, reason: "Slice 1 declares no prohibition"}
    - {requirement: GS-5, title: "every governing element is an ordinary, governed artifact", checked: construction.throughout, refuses_when: reference_has_no_exact_match_in_index, evidence: observational, reason: "A governance reference must resolve to an admitted artifact"}
    - {requirement: GS-6, title: "every governing element is an ordinary, governed artifact", checked: construction.throughout, refuses_when: envelope_field_missing_or_unlisted, evidence: observational, reason: "Every governing artifact carries its own governance envelope"}
    - {requirement: GS-7, title: "every governing element is an ordinary, governed artifact", checked: construction.throughout, refuses_when: proposal_carries_policy_artifact, evidence: observational, reason: "Baseline case: a policy artifact after genesis"}
    - {requirement: GS-8, title: "rules compose by dominance, in any order", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "test to write", reason: "Findings are sorted, and any finding refuses. Test: shuffle the candidates and get the same report"}
    - {requirement: GS-9, title: "authority, ownership, scope and concern stay apart", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "test to write", reason: "Same as GO-10"}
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

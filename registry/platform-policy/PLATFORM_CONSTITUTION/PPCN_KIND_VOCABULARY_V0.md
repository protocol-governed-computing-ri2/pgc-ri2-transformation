# PPCN_KIND_VOCABULARY_V0 — Constitution: the kind vocabulary

identity: `platform::PPCN_KIND_VOCABULARY_V0`

This constitution sets how the platform decides which kinds of artifact exist. The profile names one
vocabulary. The vocabulary lists the kinds, and its registry names each kind's contract. Nothing
else admits a kind.

| | |
|---|---|
| **Kind** | `platform_constitution`, code `PPCN` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Restates** | Kind Vocabulary (`2d`) |
| **Obligations** | KV-1 to KV-10, every requirement of `2d` |
| **Standard revision** | `06749db` |
| **Applies to** | Artifacts in all four lanes |

## What it holds

**The profile names the one vocabulary in force.** Construction finds the vocabulary through the
profile, never by a fixed name.

**Only the vocabulary admits a kind.** The registry binds each admitted kind to its contract, and
invents none. The vocabulary and its registry must agree.

**A kind has one name**, and the envelope writes it in full. Construction never works one out from a
code or a convention.

**Kinds change only through a new vocabulary**, accepted like any other governed change. The
standard requires no particular kind. The profile chooses them.

**A new version needs a new meaning.** Rewriting how an artifact is written keeps its version.

## How each requirement is enforced

**Construction refuses a violation of nine of the ten requirements.** Each row names where the
rule runs and the condition the checker reports. `tools/derive_assertions.py` turns each row into
one invariant, named after its requirement: the row for KV-8 gives `platform::PPIV_KV_8_V0`. Read
each requirement in part `2d` of the standard, at the revision this constitution names.

| Requirement | Title | Checked | Refused when | Evidence |
|---|---|---|---|---|
| KV-1 | The profile names the vocabulary | `construction.composition` | `vocabulary_not_named_by_profile` | observational |
| KV-2 | The vocabulary is closed | `construction.classification` | `kind_absent_or_unregistered` | observational |
| KV-3 | Only the vocabulary admits a kind | `construction.composition` | `vocabulary_and_registry_disagree` | observational |
| KV-4 | One kind name per machine block | `construction.classification` | `kind_absent_or_unregistered` | observational |
| KV-5 | No kind read from a name or place | `construction.classification` | `kind_absent_or_unregistered` | observational |
| KV-6 | Vocabulary revisions are governed | `construction.admission` | `proposal_carries_policy_artifact` | observational |
| KV-7 | Aliases never classify | `construction.classification` | `kind_absent_or_unregistered` | observational |
| KV-8 | A new version needs a new meaning | `construction.admission` | `version_raised_without_semantic_change` | observational |
| KV-9 | No kind is required | `construction.throughout` | Nothing. It binds the standard | structural |
| KV-10 | The vocabulary says which kinds need governance | `construction.classification` | `governance_assertion_missing_where_kind_requires` | observational |

Four rows share the unknown-kind condition. An alias, a kind read from a prefix and a missing
discriminator all leave the envelope without a registered kind. KV-6 shares the condition that
refuses a policy artifact among the candidates, because a vocabulary revision arrives only through
a governed change of policy. KV-9 binds the standard itself, not a platform, so nothing refuses it.
The tool reports it as a coverage finding.

## Conditions it defines

**This constitution states each rule below as a condition, in the condition language.**
The checker evaluates the condition, and refuses where it finds a violation.

| Condition | Refuses |
|---|---|
| `vocabulary_and_registry_disagree` | The vocabulary lists a kind twice |
| `vocabulary_and_registry_disagree` | The vocabulary lists a code twice |
| `vocabulary_and_registry_disagree` | A code lacks its lane's prefix |
| `vocabulary_and_registry_disagree` | The registry names a kind the vocabulary lacks |
| `vocabulary_and_registry_disagree` | The registry lists a kind other than once |
| `vocabulary_and_registry_disagree` | The registry names a contract for another kind |

## Machine block

```yaml
envelope:
  identity: platform::PPCN_KIND_VOCABULARY_V0
  version: 0
  kind: platform_constitution
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  restates: 2d
  obligations: [KV-1, KV-2, KV-3, KV-4, KV-5, KV-6, KV-7, KV-8, KV-9, KV-10]
  applies_to: [platform_policy, platform_behavior, domain_policy, domain_behavior]
  invariants:
    - platform::PPIV_KV_1_V0
    - platform::PPIV_KV_2_V0
    - platform::PPIV_KV_3_V0
    - platform::PPIV_KV_4_V0
    - platform::PPIV_KV_5_V0
    - platform::PPIV_KV_6_V0
    - platform::PPIV_KV_7_V0
    - platform::PPIV_KV_8_V0
    - platform::PPIV_KV_9_V0
    - platform::PPIV_KV_10_V0
  standard_revision: "06749db"
  enforcement:
    - {requirement: KV-1, title: "the profile names the vocabulary", checked: construction.composition, refuses_when: vocabulary_not_named_by_profile, evidence: observational}
    - {requirement: KV-2, title: "the vocabulary is closed", checked: construction.classification, refuses_when: kind_absent_or_unregistered, evidence: observational}
    - {requirement: KV-3, title: "only the vocabulary admits a kind", checked: construction.composition, refuses_when: vocabulary_and_registry_disagree, evidence: observational}
    - {requirement: KV-4, title: "one kind name per machine block", checked: construction.classification, refuses_when: kind_absent_or_unregistered, evidence: observational}
    - {requirement: KV-5, title: "no kind read from a name or place", checked: construction.classification, refuses_when: kind_absent_or_unregistered, evidence: observational}
    - {requirement: KV-6, title: "vocabulary revisions are governed", checked: construction.admission, refuses_when: proposal_carries_policy_artifact, evidence: observational}
    - {requirement: KV-7, title: "aliases never classify", checked: construction.classification, refuses_when: kind_absent_or_unregistered, evidence: observational}
    - {requirement: KV-8, title: "a new version needs a new meaning", checked: construction.admission, refuses_when: version_raised_without_semantic_change, evidence: observational}
    - {requirement: KV-9, title: "no kind is required", checked: construction.throughout, evidence: structural, gap: not_platform}
    - {requirement: KV-10, title: "the vocabulary says which kinds need governance", checked: construction.classification, refuses_when: governance_assertion_missing_where_kind_requires, evidence: observational}
  conditions:
    - condition: vocabulary_and_registry_disagree
      over: closure
      kind: kind_vocabulary
      when: 'x.envelope.identity == vocabulary_id'
      each: 'duplicates(x.declaration.vocabulary.map(e, e.kind))'
      check: 'count(x.declaration.vocabulary.map(e, e.kind), it) < 2'
      at: declaration.registry
      says: '"kind " + it + " listed twice"'
    - condition: vocabulary_and_registry_disagree
      over: closure
      kind: kind_vocabulary
      when: 'x.envelope.identity == vocabulary_id'
      each: 'duplicates(x.declaration.vocabulary.map(e, e.code))'
      check: 'count(x.declaration.vocabulary.map(e, e.code), it) < 2'
      at: declaration.registry
      says: '"code " + it + " listed twice"'
    - condition: vocabulary_and_registry_disagree
      over: closure
      kind: kind_vocabulary
      let:
        - name: prefix
          value: '{"platform_policy": "PP", "platform_behavior": "PB", "domain_policy": "DP", "domain_behavior": "DB"}'
      when: 'x.envelope.identity == vocabulary_id'
      each: 'x.declaration.vocabulary'
      check: 'starts_with(it.code, prefix[it.lane])'
      at: declaration.registry
      says: '"code " + it.code + " lacks the " + prefix[it.lane] + " prefix of " + it.lane'
    - condition: vocabulary_and_registry_disagree
      over: closure
      kind: kind_vocabulary
      when: 'x.envelope.identity == vocabulary_id'
      each: 'x.declaration.registry.map(e, e.kind)'
      check: 'it in x.declaration.vocabulary.map(e, e.kind)'
      at: declaration.registry
      says: '"registry names " + it + ", which the vocabulary lacks"'
    - condition: vocabulary_and_registry_disagree
      over: closure
      kind: kind_vocabulary
      when: 'x.envelope.identity == vocabulary_id'
      each: 'sorted(distinct(x.declaration.vocabulary.map(e, e.kind)))'
      check: 'count(x.declaration.registry.map(e, e.kind), it) == 1'
      at: declaration.registry
      says: '"registry lists " + it + " " + string(count(x.declaration.registry.map(e, e.kind), it)) + " times"'
    - condition: vocabulary_and_registry_disagree
      over: closure
      kind: kind_vocabulary
      when: 'x.envelope.identity == vocabulary_id'
      each: 'x.declaration.registry.filter(e, e.contract in admitted)'
      check: 'get(admitted[it.contract], "declaration.contract_for") == it.kind'
      at: declaration.registry
      says: 'it.contract + " is for " + string(get(admitted[it.contract], "declaration.contract_for")) + ", not " + it.kind'
```

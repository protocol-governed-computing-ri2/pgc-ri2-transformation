# PPCN_CLOSURE_AUTHORITY_V0 — Constitution: governance closure and authority

identity: `platform::PPCN_CLOSURE_AUTHORITY_V0`

This constitution sets who may decide, and what governs each artifact. An authority exists only by
a declared act. Each artifact names the authority that governs it, and that authority must govern
its kind. Construction settles the whole closure before it judges anything.

| | |
|---|---|
| **Kind** | `platform_constitution`, code `PPCN` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Restates** | Governance Closure & Authority (`2e`) |
| **Obligations** | CA-1 to CA-12, every requirement of `2e` |
| **Standard revision** | `06749db` |
| **Applies to** | Artifacts in all four lanes |

## What it holds

**An authority exists only by a declared act.** Each `authority` artifact answers the five questions
of `2e` §3.2. At genesis, the owner is the one root authority. It constitutes the platform authority.

**Each authority has decisions of its own**, and governs only the kinds in its jurisdiction.

**The profile's authority is not the platform's.** The owner accepts the profiles. The platform
authority builds the platform the profiles judge.

**A scope is a stated set**, and governance moves only by declaration: never by folder, namespace
or lane.

**A closure is complete before anything is judged.** When it cannot be established, construction
refuses, and says so differently from a rule refusal.

## How each requirement is enforced

**The machine block's `enforcement` holds one row for each requirement of part `2e`.** A row
names where the rule runs, and the condition the checker reports when it refuses. A row with no
condition names its gap instead: `pending` when a later activity or slice refuses it,
`by_construction` when construction's own code makes it hold, and `not_platform` when it binds
the standard. `tools/derive_assertions.py` turns each row into one invariant, named after its
requirement: the row for CA-1 gives `platform::PPIV_CA_1_V0`. Read each requirement
in part `2e` of the standard, at the revision this constitution names.

## Conditions it defines

**This constitution states each rule below as a condition, in the condition language.**
The checker evaluates the condition, and refuses where it finds a violation.

| Condition | Refuses |
|---|---|
| `authority_lacks_jurisdiction_over_subject` | An artifact names an authority whose jurisdiction leaves out its kind |
| `authority_not_constituted` | An authority constitutes itself |
| `authority_not_constituted` | There is not exactly one genesis authority |
| `two_authorities_claim_one_decision` | Two authorities claim one decision |
| `profile_authority_governs_its_own_subjects` | The claimed profile's authority also governs a candidate |

## Machine block

```yaml
envelope:
  identity: platform::PPCN_CLOSURE_AUTHORITY_V0
  version: 0
  kind: platform_constitution
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  restates: 2e
  obligations: [CA-1, CA-2, CA-3, CA-4, CA-5, CA-6, CA-7, CA-8, CA-9, CA-10, CA-11, CA-12]
  applies_to: [platform_policy, platform_behavior, domain_policy, domain_behavior]
  invariants:
    - platform::PPIV_CA_1_V0
    - platform::PPIV_CA_2_V0
    - platform::PPIV_CA_3_V0
    - platform::PPIV_CA_4_V0
    - platform::PPIV_CA_5_V0
    - platform::PPIV_CA_6_V0
    - platform::PPIV_CA_7_V0
    - platform::PPIV_CA_8_V0
    - platform::PPIV_CA_9_V0
    - platform::PPIV_CA_10_V0
    - platform::PPIV_CA_11_V0
    - platform::PPIV_CA_12_V0
  standard_revision: "06749db"
  enforcement:
    - {requirement: CA-1, title: "authority, ownership, scope and concern stay apart", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "test to write", reason: "The envelope keeps authority, scope and the rest in separate fields. Construction reads each only from its own field"}
    - {requirement: CA-2, title: "every authority comes from a declared act", checked: construction.composition, refuses_when: authority_not_constituted, evidence: observational, reason: "chose `authority_not_constituted` of `authority_lacks_jurisdiction_over_subject`, `authority_not_constituted"}
    - {requirement: CA-3, title: "every authority comes from a declared act", checked: construction.composition, refuses_when: two_authorities_claim_one_decision, evidence: observational, reason: "chose `two_authorities_claim_one_decision` of `authority_not_constituted`, `two_authorities_claim_one_decision"}
    - {requirement: CA-4, title: "the profile's authority is not the platform's", checked: construction.composition, refuses_when: profile_authority_governs_its_own_subjects, evidence: observational}
    - {requirement: CA-5, title: "no delegation exceeds its source", checked: construction.throughout, evidence: structural, gap: pending, reason: "Slice 1 has no delegation"}
    - {requirement: CA-6, title: "authority, ownership, scope and concern stay apart", checked: construction.throughout, refuses_when: authority_not_constituted, evidence: observational, reason: "Check: an authority must be constituted. A concern classification never is"}
    - {requirement: CA-7, title: "a scope is a stated set", checked: construction.throughout, evidence: structural, gap: pending, reason: "A condition is still to write. Refuse a scope that is empty or a wildcard"}
    - {requirement: CA-8, title: "governance moves only by declaration", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "parity: every case refiles", reason: "Construction ignores folders. Inheritance arrives in a later slice"}
    - {requirement: CA-9, title: "governance moves only by declaration", checked: construction.throughout, evidence: structural, gap: pending, reason: "Slice 1 has no import"}
    - {requirement: CA-10, title: "a closure is complete before anything is judged", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "parity: unresolved reference", reason: "Construction builds the whole closure before it applies any rule"}
    - {requirement: CA-11, title: "an artifact's authority governs its kind", checked: construction.classification, refuses_when: authority_lacks_jurisdiction_over_subject, evidence: observational}
    - {requirement: CA-12, title: "a rule refusal and a closure failure look different", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "test to write", reason: "Check: the record must mark a closure failure apart from a rule violation"}
  conditions:
    - condition: authority_lacks_jurisdiction_over_subject
      over: block
      let:
        - name: a
          value: 'get(x, "envelope.governance.authority")'
      when: 'a in admitted && admitted[a].envelope.kind == "authority"'
      check: 'get(x, "envelope.kind") in admitted[a].declaration.jurisdiction.subjects'
      at: block.envelope.governance.authority
      says: 'a + " does not govern " + string(get(x, "envelope.kind"))'
    - condition: authority_not_constituted
      over: closure
      kind: authority
      check: 'x.declaration.constituted_by != x.envelope.identity'
      at: declaration.constituted_by
      says: 'x.envelope.identity + " constitutes itself"'
    - condition: authority_not_constituted
      over: closure
      kind: authority
      let:
        - name: roots
          value: 'artifacts("authority").filter(r, r.declaration.constituted_by == "genesis").map(r, r.envelope.identity)'
      when: 'x.declaration.constituted_by == "genesis"'
      check: 'size(roots) == 1'
      at: declaration.constituted_by
      says: 'string(size(roots)) + " genesis roots: " + join(roots, ", ")'
    - condition: two_authorities_claim_one_decision
      over: closure
      kind: authority
      each: 'artifacts("authority").filter(r, r.envelope.identity != x.envelope.identity)'
      check: '!x.declaration.jurisdiction.decisions.exists(d, d in it.declaration.jurisdiction.decisions)'
      at: declaration.jurisdiction.decisions
      says: 'join(sorted(distinct(x.declaration.jurisdiction.decisions.filter(d, d in it.declaration.jurisdiction.decisions))), ", ") + " also claimed by " + it.envelope.identity'
    - condition: profile_authority_governs_its_own_subjects
      over: closure
      kind: platform_profile
      let:
        - name: under
          value: 'proposed.filter(c, get(c, "envelope.governance.authority") == x.envelope.governance.authority).map(c, get(c, "envelope.identity"))'
      when: 'x.envelope.identity == profile_id'
      check: 'size(under) == 0'
      at: block.envelope.governance.authority
      says: 'x.envelope.governance.authority + " also governs " + join(under, ", ")'
```

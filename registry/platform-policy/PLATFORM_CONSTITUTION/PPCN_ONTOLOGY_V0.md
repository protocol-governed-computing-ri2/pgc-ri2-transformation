# PPCN_ONTOLOGY_V0 — Constitution: the governance ontology

identity: `platform::PPCN_ONTOLOGY_V0`

This constitution sets how the platform classifies what it governs. Every kind belongs to one of
six semantic categories, and every element has one provenance. Each category carries a contract:
what its members may refer to, and whether they can govern. Only normative elements govern.

| | |
|---|---|
| **Kind** | `platform_constitution`, code `PPCN` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Restates** | Governance Semantic Ontology (`2b`) |
| **Obligations** | GO-1 to GO-12, every requirement of `2b` |
| **Standard revision** | `06749db` |
| **Applies to** | Artifacts in all four lanes |

## What it holds

**Every kind belongs to one category**: definitional, normative, contractual, operational,
participatory or evidential. The vocabulary `platform::PPKV_V0` states each kind's category, the
provenance values it permits, and each category's contract.

**An artifact refers only where its category allows.**

**Only normative elements govern.** Evidence, behavior and identity never do.

**An element's provenance is fixed when it comes to exist**, and relationships never change a
category.

**Adding a kind names a category.** It never changes the categories themselves.

## How each requirement is enforced

**The machine block's `enforcement` holds one row for each requirement of part `2b`.** A row
names where the rule runs, and the condition the checker reports when it refuses. A row with no
condition names its gap instead: `pending` when a later activity or slice refuses it,
`by_construction` when construction's own code makes it hold, and `not_platform` when it binds
the standard. `tools/derive_assertions.py` turns each row into one invariant, named after its
requirement: the row for GO-1 gives `platform::PPIV_GO_1_V0`. Read each requirement
in part `2b` of the standard, at the revision this constitution names.

## Conditions it defines

**This constitution states each rule below as a condition, in the condition language.**
The checker evaluates the condition, and refuses where it finds a violation.

| Condition | Refuses |
|---|---|
| `reference_outside_category_contract` | A declaration refers to an artifact of a category its own category may not reference |
| `governed_by_names_an_element_without_authority` | An artifact is governed by an element that grants no authority |

## Machine block

```yaml
envelope:
  identity: platform::PPCN_ONTOLOGY_V0
  version: 0
  kind: platform_constitution
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  restates: 2b
  obligations: [GO-1, GO-2, GO-3, GO-4, GO-5, GO-6, GO-7, GO-8, GO-9, GO-10, GO-11, GO-12]
  applies_to: [platform_policy, platform_behavior, domain_policy, domain_behavior]
  invariants:
    - platform::PPIV_GO_1_V0
    - platform::PPIV_GO_2_V0
    - platform::PPIV_GO_3_V0
    - platform::PPIV_GO_4_V0
    - platform::PPIV_GO_5_V0
    - platform::PPIV_GO_6_V0
    - platform::PPIV_GO_7_V0
    - platform::PPIV_GO_8_V0
    - platform::PPIV_GO_9_V0
    - platform::PPIV_GO_10_V0
    - platform::PPIV_GO_11_V0
    - platform::PPIV_GO_12_V0
  standard_revision: "06749db"
  enforcement:
    - {requirement: GO-1, title: "every kind declares one category and its provenance", checked: construction.throughout, evidence: structural, gap: pending, reason: "A condition is still to write. Check that the vocabulary gives each kind exactly one category"}
    - {requirement: GO-2, title: "an element's provenance is fixed when it comes to exist", checked: construction.throughout, evidence: structural, gap: pending, reason: "A condition is still to write. Same as EV-12"}
    - {requirement: GO-3, title: "every kind declares one category and its provenance", checked: construction.throughout, evidence: structural, gap: pending, reason: "A condition is still to write. Same as GO-1, with the provenance constraint"}
    - {requirement: GO-4, title: "relationships never change a category", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "none needed", reason: "Construction reads the category only from the vocabulary"}
    - {requirement: GO-5, title: "an artifact refers only where its category allows", checked: construction.composition, refuses_when: reference_outside_category_contract, evidence: observational}
    - {requirement: GO-6, title: "only normative elements govern", checked: construction.composition, refuses_when: governed_by_names_an_element_without_authority, evidence: observational}
    - {requirement: GO-7, title: "only normative elements govern", checked: construction.composition, refuses_when: governed_by_names_an_element_without_authority, evidence: observational}
    - {requirement: GO-8, title: "only normative elements govern", checked: construction.composition, refuses_when: governed_by_names_an_element_without_authority, evidence: observational}
    - {requirement: GO-9, title: "an element's provenance is fixed when it comes to exist", checked: construction.throughout, evidence: structural, gap: pending, reason: "A condition is still to write. Same as GC-8"}
    - {requirement: GO-10, title: "authority, ownership, scope and concern stay apart", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "none needed", reason: "Construction reads jurisdiction from authorities, never from a category"}
    - {requirement: GO-11, title: "a namespace names, and grants nothing", checked: construction.throughout, refuses_when: envelope_field_missing_or_unlisted, evidence: observational, reason: "Same as MB-7"}
    - {requirement: GO-12, title: "adding a kind leaves the machine block alone", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "experiment B", reason: "A new kind needs a vocabulary entry and a contract, and nothing else"}
  conditions:
    - condition: reference_outside_category_contract
      over: block
      let:
        - name: kind
          value: 'get(x, "envelope.kind")'
        - name: contract
          value: 'lookup(vocab.registry, "kind", kind, "contract")'
        - name: own
          value: 'lookup(vocab.vocabulary, "kind", kind, "category")'
        - name: may
          value: 'lookup(vocab.categories, "category", own, "may_reference")'
      when: 'kind in vocab.vocabulary.map(e, e.kind) && contract in admitted && has(x.declaration) && may != null'
      each: 'references(x.declaration, admitted[contract].declaration.trace_fields).filter(r, r in admitted)'
      check: 'lookup(vocab.vocabulary, "kind", admitted[it].envelope.kind, "category") in may'
      at: declaration
      says: 'string(own) + " " + kind + " refers to " + it + ", which is " + string(lookup(vocab.vocabulary, "kind", admitted[it].envelope.kind, "category"))'
    - condition: governed_by_names_an_element_without_authority
      over: block
      let:
        - name: kind
          value: 'get(x, "envelope.kind")'
        - name: contract
          value: 'lookup(vocab.registry, "kind", kind, "contract")'
      when: 'kind in vocab.vocabulary.map(e, e.kind) && contract in admitted && has(x.declaration)'
      each: 'as_list(get(x, "envelope.governance.governed_by")).filter(g, g in admitted)'
      check: 'lookup(vocab.categories, "category", lookup(vocab.vocabulary, "kind", admitted[it].envelope.kind, "category"), "grants_authority") == "grants_authority"'
      at: block.envelope.governance.governed_by
      says: 'it + " is " + string(lookup(vocab.vocabulary, "kind", admitted[it].envelope.kind, "category")) + ", and only normative elements govern"'
```

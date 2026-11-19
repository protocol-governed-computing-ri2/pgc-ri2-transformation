# PPCN_INSPECTION_V0 — Constitution: governed inspection

identity: `platform::PPCN_INSPECTION_V0`

This constitution sets how anyone reads the platform. Inspection is a governed boundary with the
same standing as the interaction boundary. A caller asks only declared questions. Inspection
answers from the sealed system, changes nothing, runs nothing, and refuses what it cannot answer.

| | |
|---|---|
| **Kind** | `platform_constitution`, code `PPCN` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Restates** | Governed Inspection (`5b`) |
| **Obligations** | IN-1 to IN-16, every requirement of `5b` |
| **Standard revision** | `06749db` |
| **Applies to** | Artifacts in all four lanes |

## What it holds

**Answering a question changes nothing and runs nothing.**

**Every question is a declared read operation**, and no other read path exists. Each one says
whether it reads or queries.

**The system answers; the caller does not assemble.** An unanswerable question is refused, never
answered empty.

**Inspection reads the sealed system, never its machinery**, and can answer what the system
contains, what governs what, what it determined and what it is.

**Every read proceeds by a determination.** Reaching a read operation is not permission.

**Inspection is its own boundary**, apart from the interaction boundary.

## How each requirement is enforced

**The machine block's `enforcement` holds one row for each requirement of part `5b`.** A row
names where the rule runs, and the condition the checker reports when it refuses. A row with no
condition names its gap instead: `pending` when a later activity or slice refuses it,
`by_construction` when construction's own code makes it hold, and `not_platform` when it binds
the standard. `tools/derive_assertions.py` turns each row into one invariant, named after its
requirement: the row for IN-1 gives `platform::PPIV_IN_1_V0`. Read each requirement
in part `5b` of the standard, at the revision this constitution names.

## Conditions it defines

**This constitution states each rule below as a condition, in the condition language.**
The checker evaluates the condition, and refuses where it finds a violation.

| Condition | Refuses |
|---|---|
| `read_surface_reach_unstated` | A profile without an interaction boundary leaves its read surface's reach unstated |
| `read_surface_leaves_a_question_unanswered` | The read operations leave one of the four questions unanswered |

## Machine block

```yaml
envelope:
  identity: platform::PPCN_INSPECTION_V0
  version: 0
  kind: platform_constitution
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  restates: 5b
  obligations: [IN-1, IN-2, IN-3, IN-4, IN-5, IN-6, IN-7, IN-8, IN-9, IN-10, IN-11, IN-12, IN-13, IN-14, IN-15, IN-16]
  applies_to: [platform_policy, platform_behavior, domain_policy, domain_behavior]
  invariants:
    - platform::PPIV_IN_1_V0
    - platform::PPIV_IN_2_V0
    - platform::PPIV_IN_3_V0
    - platform::PPIV_IN_4_V0
    - platform::PPIV_IN_5_V0
    - platform::PPIV_IN_6_V0
    - platform::PPIV_IN_7_V0
    - platform::PPIV_IN_8_V0
    - platform::PPIV_IN_9_V0
    - platform::PPIV_IN_10_V0
    - platform::PPIV_IN_11_V0
    - platform::PPIV_IN_12_V0
    - platform::PPIV_IN_13_V0
    - platform::PPIV_IN_14_V0
    - platform::PPIV_IN_15_V0
    - platform::PPIV_IN_16_V0
  standard_revision: "06749db"
  enforcement:
    - {requirement: IN-1, title: "answering a question changes nothing and runs nothing", checked: inspection, evidence: structural, gap: pending, reason: "waits for inspection"}
    - {requirement: IN-2, title: "answering a question changes nothing and runs nothing", checked: inspection, evidence: structural, gap: pending, reason: "waits for inspection"}
    - {requirement: IN-3, title: "every question is a declared read operation", checked: inspection, evidence: structural, gap: pending, reason: "waits for inspection"}
    - {requirement: IN-4, title: "a read operation says whether it reads or queries", checked: inspection, evidence: structural, gap: pending, reason: "waits for inspection"}
    - {requirement: IN-5, title: "a read operation says whether it reads or queries", checked: inspection, evidence: structural, gap: pending, reason: "waits for inspection"}
    - {requirement: IN-6, title: "the system can answer what it contains, governs, determined and is", checked: construction.composition, refuses_when: read_surface_leaves_a_question_unanswered, evidence: observational}
    - {requirement: IN-7, title: "inspection reads the sealed system, never its machinery", checked: inspection, evidence: structural, gap: pending, reason: "waits for inspection"}
    - {requirement: IN-8, title: "the system answers; the caller does not assemble", checked: inspection, evidence: comparative, gap: pending, reason: "waits for inspection"}
    - {requirement: IN-9, title: "an unanswerable question is refused, never answered empty", checked: inspection, evidence: structural, gap: pending, reason: "Inspection arrives in a later slice. It claimed `question_unanswerable_or_material_unreadable`, which nothing evaluates"}
    - {requirement: IN-10, title: "an unanswerable question is refused, never answered empty", checked: inspection, evidence: structural, gap: pending, reason: "Inspection arrives in a later slice. It claimed `question_unanswerable_or_material_unreadable`, which nothing evaluates"}
    - {requirement: IN-11, title: "the system can answer what it contains, governs, determined and is", checked: construction.composition, refuses_when: read_surface_leaves_a_question_unanswered, evidence: observational}
    - {requirement: IN-12, title: "every read proceeds by a determination", checked: construction.composition, refuses_when: governed_by_names_an_element_without_authority, evidence: observational}
    - {requirement: IN-13, title: "every question is a declared read operation", checked: inspection, evidence: structural, gap: pending, reason: "waits for inspection"}
    - {requirement: IN-14, title: "inspection reads the sealed system, never its machinery", checked: inspection, evidence: structural, gap: pending, reason: "waits for inspection"}
    - {requirement: IN-15, title: "inspection is its own boundary", checked: construction.declaration, refuses_when: read_surface_reach_unstated, evidence: observational}
    - {requirement: IN-16, title: "every read proceeds by a determination", checked: inspection, evidence: structural, gap: pending, reason: "waits for inspection"}
  conditions:
    - condition: read_surface_reach_unstated
      over: closure
      kind: platform_profile
      check: '"interaction_boundary" in x.declaration.facilities || x.declaration.read_surface.reach != "not_applicable"'
      at: declaration.read_surface.reach
      says: '"facilities leave out interaction_boundary, and reach is not_applicable"'
    - condition: read_surface_leaves_a_question_unanswered
      over: candidates
      kind: platform_profile
      let:
        - name: reads
          value: 'artifacts("read_operation").map(r, r.declaration)'
        - name: open
          value: '["what_it_contains", "what_governs_what", "what_it_determined", "what_it_is"].filter(q, !(q in reads.map(r, r.answers)))'
        - name: named
          value: 'reads.exists(r, r.answers == "what_it_contains" && values(r.inputs).exists(d, get(d, "holds") == "identity"))'
        - name: gaps
          value: 'open + (named ? [] : ["what it contains, about one named artifact"])'
        - name: ro
          value: 'proposed.filter(c, get(c, "envelope.kind") == "read_operation").map(c, get(c, "envelope.identity"))'
      when: 'x.envelope.identity == profile_id && "inspection_read_surface" in x.declaration.facilities'
      check: 'size(gaps) == 0'
      blame: 'size(ro) > 0 ? ro : proposed.map(c, get(c, "envelope.identity"))'
      at: declaration.answers
      says: '"no admitted read operation answers " + join(gaps, ", ")'
```

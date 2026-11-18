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

## Its invariants

| Invariant | Requirement | Form | Rule |
|---|---|---|---|
| `platform::PPIV_INSPECTION_CHANGES_NOTHING_V0` | IN-1, IN-2 | Property | Answering a question changes nothing and runs nothing |
| `platform::PPIV_READ_OPERATIONS_DECLARED_V0` | IN-3, IN-13 | Property | Every question is a declared read operation |
| `platform::PPIV_READ_AND_QUERY_APART_V0` | IN-4, IN-5 | Property | A read operation says whether it reads or queries |
| `platform::PPIV_ANSWER_NOT_MATERIAL_V0` | IN-8 | Property | The system answers; the caller does not assemble |
| `platform::PPIV_UNANSWERABLE_REFUSED_V0` | IN-9, IN-10 | Refusal | An unanswerable question is refused, never answered empty |
| `platform::PPIV_READ_SURFACE_SUFFICIENT_V0` | IN-6, IN-11 | Refusal | The system can answer what it contains, governs, determined and is |
| `platform::PPIV_READS_SEALED_PROJECTIONS_V0` | IN-7, IN-14 | Property | Inspection reads the sealed system, never its machinery |
| `platform::PPIV_READ_DETERMINED_V0` | IN-12, IN-16 | Property | Every read proceeds by a determination |
| `platform::PPIV_INSPECTION_APART_FROM_INTERACTION_V0` | IN-15 | Property | Inspection is its own boundary |
| `platform::PPIV_READ_SURFACE_REACH_STATED_V0` | IN-15 | Refusal | A profile says how its read surface is reached |
| `platform::PPIV_AUTHORITY_FROM_NORMS_ONLY_V0` | GO-6, GO-7, GO-8, CP-11, IN-12 | Refusal | Only normative elements govern. Held by `PPCN_ONTOLOGY_V0` |
| `platform::PPIV_CLAIMS_GROUNDED_V0` | TR-16, IN-6 | Property | A claim about the system is read, never asserted. Held by `PPCN_GOVERNED_TRANSFORMATION_V0` |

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
    - platform::PPIV_INSPECTION_CHANGES_NOTHING_V0
    - platform::PPIV_READ_OPERATIONS_DECLARED_V0
    - platform::PPIV_READ_AND_QUERY_APART_V0
    - platform::PPIV_ANSWER_NOT_MATERIAL_V0
    - platform::PPIV_UNANSWERABLE_REFUSED_V0
    - platform::PPIV_READ_SURFACE_SUFFICIENT_V0
    - platform::PPIV_READS_SEALED_PROJECTIONS_V0
    - platform::PPIV_READ_DETERMINED_V0
    - platform::PPIV_INSPECTION_APART_FROM_INTERACTION_V0
    - platform::PPIV_READ_SURFACE_REACH_STATED_V0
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

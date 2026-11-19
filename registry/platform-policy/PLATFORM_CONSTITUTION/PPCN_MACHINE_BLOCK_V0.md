# PPCN_MACHINE_BLOCK_V0 — Constitution: the machine block

identity: `platform::PPCN_MACHINE_BLOCK_V0`

This constitution sets the rules for the one part of an artifact the platform reads. People read the
prose. The platform reads only the machine block. Every fact the platform uses comes from that
block, so the block must be complete, clear and closed.

| | |
|---|---|
| **Kind** | `platform_constitution`, code `PPCN` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Restates** | Machine Block (`2c`) |
| **Obligations** | MB-1 to MB-15, every requirement of `2c` |
| **Standard revision** | `06749db` |
| **Applies to** | Artifacts in all four lanes |

## What it holds

**Each artifact has one machine block, and the platform reads only that block.** The platform ignores
the title, the prose, the tables, the file name and the folder. People can reword the prose freely,
and the platform does exactly the same thing.

**Each machine block has two parts: an envelope and a declaration.** The envelope looks the same in
every artifact. It carries the identity, the version, the kind and the governance. The declaration
carries what this artifact says, in the shape its kind sets.

**The envelope holds a fixed list of fields.** No kind adds a field to it or gives a field a new
meaning. This constitution's `defines` field spells out the whole machine block, envelope included,
in the same field language that kind contracts use. Construction checks every block against it.

**The envelope names the kind once, and the kind vocabulary `platform::PPKV_V0` must list it.** The
platform refuses an unlisted kind. It never works out a kind from a name, a prefix, a folder or the
shape of the declaration. The envelope writes the kind as its full name, such as
`platform_invariant`. The four-letter code that starts an identity, such as `PPIV`, is a naming
pattern, not the kind.

**Each field has one owner.** This constitution owns the envelope fields. Each kind owns its
declaration fields. The platform refuses a field without an owner. It never ignores the field or
passes it along.

## The shape of every machine block

```text
envelope:
  identity: <namespace>::<IDENTITY>       # written, never worked out
  version: <whole number>                 # written; a _V0 at the end of the name is only a pattern
  kind: <canonical kind name>             # the only place the kind appears
  governance:
    authority: <identity>                 # the authority artifact that governs it
    governed_by: genesis | [<identity>, ...]
    proposed_by: <role>
    accepted_by: [<role>, ...]
    externality: <state>                  # only where an acceptance records one
    supersedes: <identity>                # only on a successor; names its predecessor
declaration:
  <fields the kind defines>
```

Only the kinds that form the platform at genesis may write `governed_by: genesis`. At genesis, no
earlier snapshot exists to govern them. Every other artifact names what governs it.

**A successor names its predecessor in `supersedes`.** Supersession is a governed relation, so it
sits in the governance part of the envelope, next to `governed_by`. Only the successor records it.
The supersession constitution, `platform::PPCN_SUPERSESSION_V0`, holds its rules.

## Why the platform needs this

A rule governs only what the platform can see. If the platform read a heading, a file name or a
second block, someone could change a result by editing prose or moving a file, and nobody would have
accepted that change. With one closed block and an owner for every field, every result traces back
to a field someone accepted.

The identity constitution, `platform::PPCN_IDENTITY_V0`, holds the identity rules. This constitution
only places identity in the envelope.

## How each requirement is enforced

**The machine block's `enforcement` holds one row for each requirement of part `2c`.** A row
names where the rule runs, and the condition the checker reports when it refuses. A row with no
condition names its gap instead: `pending` when a later activity or slice refuses it,
`by_construction` when construction's own code makes it hold, and `not_platform` when it binds
the standard. `tools/derive_assertions.py` turns each row into one invariant, named after its
requirement: the row for MB-1 gives `platform::PPIV_MB_1_V0`. Read each requirement
in part `2c` of the standard, at the revision this constitution names.

## Conditions it defines

**This constitution states each rule below as a condition, in the condition language.**
The checker evaluates the condition, and refuses where it finds a violation.

| Condition | Refuses |
|---|---|
| `governance_assertion_missing_where_kind_requires` | A kind that needs a governance assertion writes genesis |

## Machine block

```yaml
envelope:
  identity: platform::PPCN_MACHINE_BLOCK_V0
  version: 0
  kind: platform_constitution
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  restates: 2c
  obligations: [MB-1, MB-2, MB-3, MB-4, MB-5, MB-6, MB-7, MB-8, MB-9, MB-10, MB-11, MB-12, MB-13, MB-14, MB-15]
  applies_to: [platform_policy, platform_behavior, domain_policy, domain_behavior]
  defines:
    machine_block:
      required: true
      holds: mapping
      fields:
        envelope:
          required: true
          holds: mapping
          fields:
            identity: {required: true, holds: identity}
            version: {required: true, holds: number}
            kind: {required: true, holds: kind}
            governance:
              required: true
              holds: mapping
              fields:
                authority: {required: true, holds: reference, to_kind: authority}
                governed_by:
                  required: true
                  holds: either
                  options:
                    - {holds: fixed, value: genesis}
                    - {holds: list, of: reference, to_kind: any, min_items: 1}
                proposed_by: {required: true, holds: word}
                accepted_by: {required: true, holds: list, of: word, min_items: 1}
                externality: {required: false, holds: word}
                supersedes: {required: false, holds: reference, to_kind: any}
        declaration:
          required: true
          holds: kind_declaration
  invariants:
    - platform::PPIV_MB_1_V0
    - platform::PPIV_MB_2_V0
    - platform::PPIV_MB_3_V0
    - platform::PPIV_MB_4_V0
    - platform::PPIV_MB_5_V0
    - platform::PPIV_MB_6_V0
    - platform::PPIV_MB_7_V0
    - platform::PPIV_MB_8_V0
    - platform::PPIV_MB_9_V0
    - platform::PPIV_MB_10_V0
    - platform::PPIV_MB_11_V0
    - platform::PPIV_MB_12_V0
    - platform::PPIV_MB_13_V0
    - platform::PPIV_MB_14_V0
    - platform::PPIV_MB_15_V0
  standard_revision: "06749db"
  enforcement:
    - {requirement: MB-1, title: "each artifact has one machine block, and only the block counts", checked: construction.reading, refuses_when: candidate_has_no_block_or_more_than_one, evidence: observational}
    - {requirement: MB-2, title: "each artifact has one machine block, and only the block counts", checked: construction.reading, refuses_when: candidate_has_no_block_or_more_than_one, evidence: observational}
    - {requirement: MB-3, title: "identity and digests follow meaning, not form", checked: construction.normalization, evidence: structural, gap: by_construction, proof: "format tests", reason: "Same as ID-3"}
    - {requirement: MB-4, title: "the kind defines every declaration field", checked: construction.declaration, refuses_when: declaration_field_not_defined_by_kind, evidence: observational}
    - {requirement: MB-5, title: "the envelope holds exactly its listed fields", checked: construction.reading, refuses_when: envelope_field_missing_or_unlisted, evidence: observational}
    - {requirement: MB-6, title: "moving an artifact changes nothing about it", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "test to write", reason: "Same as ID-7"}
    - {requirement: MB-7, title: "a namespace names, and grants nothing", checked: construction.throughout, refuses_when: envelope_field_missing_or_unlisted, evidence: observational, reason: "The envelope requires each one in its own field"}
    - {requirement: MB-8, title: "the envelope names one listed kind", checked: construction.classification, refuses_when: kind_absent_or_unregistered, evidence: observational}
    - {requirement: MB-9, title: "the envelope names one listed kind", checked: construction.classification, refuses_when: kind_absent_or_unregistered, evidence: observational}
    - {requirement: MB-10, title: "a kind that must name its governance always does", checked: construction.classification, refuses_when: governance_assertion_missing_where_kind_requires, evidence: observational}
    - {requirement: MB-11, title: "the declaration fits its kind contract", checked: construction.declaration, refuses_when: declaration_field_not_defined_by_kind, evidence: observational, reason: "chose `declaration_field_not_defined_by_kind` of `declaration_field_not_defined_by_kind`, `declaration_value_misfits_contract`, `envelope_field_missing_or_unlisted"}
    - {requirement: MB-12, title: "every declaration field has a role and a disposition", checked: construction.declaration, evidence: structural, gap: pending, reason: "A condition is still to write. Check whether the kind contracts give each declaration field a role and a disposition"}
    - {requirement: MB-13, title: "construction adds no meaning and no authority", checked: construction.throughout, evidence: derivational, gap: by_construction, proof: "acceptance: the sealed genesis", reason: "Sealing writes only leaves that come from admitted machine blocks"}
    - {requirement: MB-14, title: "adding a kind leaves the machine block alone", checked: construction.throughout, evidence: structural, gap: not_platform, reason: "the text binds the standard"}
    - {requirement: MB-15, title: "only artifacts carry a kind", checked: construction.declaration, refuses_when: declaration_field_not_defined_by_kind, evidence: observational, reason: "A kind field inside a declaration is refused unless its contract defines it"}
  conditions:
    - condition: governance_assertion_missing_where_kind_requires
      over: block
      check: 'lookup(vocab.vocabulary, "kind", get(x, "envelope.kind"), "governance_assertion") != "required" || get(x, "envelope.governance.governed_by") != "genesis"'
      at: block.envelope.governance.governed_by
      says: 'string(get(x, "envelope.kind")) + " must name what governs it, and may not write genesis"'
```

# PPIV_SINGLE_BLOCK_V0 — Each artifact has one machine block, and only the block counts

identity: `platform::PPIV_SINGLE_BLOCK_V0`

**Each artifact has exactly one machine block. Construction reads that block and ignores the rest of
the artifact.** Titles, headings, prose, tables, file names and folders change nothing the platform
does.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_MACHINE_BLOCK_V0` |
| **Requirement** | MB-1, MB-2 |
| **Obligation class** | Logical: construction checks each artifact on its own |
| **Checked** | At construction, first, when it reads an artifact |
| **Accepted by** | The platform architect |

## Why

People should be free to edit prose. If construction read anything outside the block, rewording a
paragraph could change what the platform does, and nobody would have accepted that change. With two
blocks, nothing shows which one the artifact means.

## How it refuses

Construction refuses an artifact with no machine block or with more than one. The refusal record
names this invariant and the artifact. Construction never reads the text outside the block, so that
text can neither cause a refusal nor prevent one.

## Evidence that it can refuse

| Case | Input | Expected |
|---|---|---|
| **Admitted** | An artifact with one block that declares kind `placement`, under a heading that calls it a profile | Construction admits it as `placement`. The heading changes nothing |
| **Refused** | An artifact with two machine blocks that declare different versions | Construction refuses it. It never picks the first block or the last |
| **Mutation** | We change construction to read the first block and skip the rest | Construction now admits the refused case. This shows the invariant does the refusing |
| **Attribution** | The refused case's refusal record | It names `platform::PPIV_SINGLE_BLOCK_V0`, and no other invariant |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_SINGLE_BLOCK_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform_authority
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_MACHINE_BLOCK_V0
  requirement: [MB-1, MB-2]
  obligation_class: logical
  checked: construction.reading
  refuses_when: candidate_has_no_block_or_more_than_one
  evidence:
    admitted: one_block_with_misleading_heading
    refused:
      - two_blocks_with_different_versions
    mutation: read_first_block_only
    attribution: refusal_record_names_this_invariant
```

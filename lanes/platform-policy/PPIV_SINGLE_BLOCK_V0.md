# PPIV_SINGLE_BLOCK_V0 — One machine block, and nothing else counts

identity: `platform::PPIV_SINGLE_BLOCK_V0`

**Every artifact construction admits has exactly one machine block. Construction reads that block
and nothing else in the artifact.** A title, a heading, prose, a table, the filename and the folder
never supply or change anything the platform determines.

| | |
|---|---|
| **Kind** | `PPIV`, invariant |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_MACHINE_BLOCK_V0` |
| **Requirement** | MB-1, MB-2 |
| **Obligation class** | Logical: a check on each candidate |
| **Checked** | At construction, first, when a candidate is read |
| **Accepted by** | The platform architect |

## Why

People edit prose freely, and they should be able to. If construction read anything outside the
block, rewording a paragraph could change what the platform does, and nobody would have accepted
that change. With two blocks, nothing could show which one the artifact means.

## How it refuses

Construction refuses a candidate with no machine block or with more than one. The refusal record
names this invariant and the candidate. Text outside the block is never read, so it can never cause
or prevent a refusal.

## Evidence that it can refuse

| Case | Input | Expected |
|---|---|---|
| **Admitted** | An artifact with one block declaring kind `PBPL`, under a heading that calls it a profile | Admitted as `PBPL`. The heading changes nothing |
| **Refused** | An artifact with two machine blocks, each declaring a different `version` | Refused. Construction never picks the first or the last |
| **Mutation** | Construction changed to read the first block and skip the rest | The refused case is admitted. So this invariant is what refuses it |
| **Attribution** | The refused case's refusal record | Names `platform::PPIV_SINGLE_BLOCK_V0`, not another invariant |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_SINGLE_BLOCK_V0
  version: 0
  kind: PPIV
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
    refused: two_blocks_with_different_versions
    mutation: read_first_block_only
    attribution: refusal_record_names_this_invariant
```

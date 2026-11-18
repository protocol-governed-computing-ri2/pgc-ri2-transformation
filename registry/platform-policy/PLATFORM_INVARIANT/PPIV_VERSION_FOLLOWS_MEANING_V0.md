# PPIV_VERSION_FOLLOWS_MEANING_V0 — A new version needs a new meaning

identity: `platform::PPIV_VERSION_FOLLOWS_MEANING_V0`

**A new version of an artifact changes what it declares. Construction refuses a candidate that
raises the version of a baseline artifact while its declaration stays the same.** Rewriting how an
artifact is written keeps its version.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_KIND_VOCABULARY_V0` |
| **Requirement** | KV-8 |
| **Form** | Refusal |
| **Proven by** | Observation |
| **Checked** | At construction, when it admits the candidates |
| **Accepted by** | The platform architect |

## Why

A version names a meaning. If a reformat raised the version, two versions would mean the same thing,
and every reference to the older one would look stale for no reason.

## How it refuses

Construction compares the candidate's declaration in canonical form with the baseline artifact it
follows, and refuses an identical one. The record names both identities.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Admitted** | `PPIV_X_V1`, which changes a declaration field of `PPIV_X_V0` in the baseline | Construction admits it |
| **Refused** | `PPIV_X_V1` with the same declaration as `PPIV_X_V0`, and only its prose reworded | Construction refuses it. The record names both identities |
| **Mutation** | We change construction to accept any higher version | Construction now admits the refused case. This shows the invariant does the refusing |
| **Attribution** | The refused case's refusal record | It names `platform::PPIV_VERSION_FOLLOWS_MEANING_V0`, and no other invariant |

## Machine block

```yaml
envelope:
  identity: platform::PPIV_VERSION_FOLLOWS_MEANING_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_KIND_VOCABULARY_V0
  requirement: [KV-8]
  form: refusal
  checked: construction.admission
  refuses_when: version_raised_without_semantic_change
  discharge:
    observational:
      admitted: new_version_changes_the_declaration
      refused:
        - new_version_with_unchanged_declaration
      mutation: accept_any_higher_version
      attribution: refusal_record_names_this_invariant
```

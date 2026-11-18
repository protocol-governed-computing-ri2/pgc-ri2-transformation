# PPIV_KIND_DECLARED_V0 — The envelope names one listed kind

identity: `platform::PPIV_KIND_DECLARED_V0`

**Each envelope names exactly one kind, by its full name, and the kind vocabulary
`platform::PPKV_V0` must list that kind.** Construction never works out a kind from the identity's
code, the file name, the folder or the shape of the declaration. It refuses an unlisted kind.

| | |
|---|---|
| **Kind** | `platform_invariant`, code `PPIV` |
| **Lane** | Platform policy |
| **Constitution** | `platform::PPCN_MACHINE_BLOCK_V0` |
| **Requirement** | MB-8, MB-9, KV-2, KV-4, KV-5 |
| **Form** | Refusal |
| **Proven by** | Observation and structure |
| **Checked** | At construction, after it reads the envelope and before it checks the declaration |
| **Accepted by** | The platform architect |

## Why

The kind decides everything else: which fields the declaration may hold, which rules apply, and how
the platform projects the artifact. A kind guessed from a name could be wrong, and every later check
would then apply the wrong rules without anyone noticing. An unlisted kind has no contract, so
nothing defines what its fields mean.

## How it refuses

Construction refuses an envelope that names no kind, or a kind the vocabulary does not list. The
refusal record shows the kind exactly as written.

## How conformance proves it

| Case | Input | Expected |
|---|---|---|
| **Admitted** | A block that declares `kind: environment_profile`, with identity `platform::PPEP_LOCAL_UNSIGNED_V0` | Construction admits it as `environment_profile` |
| **Refused, unlisted** | A block that declares `kind: platform_priority` | Construction refuses it. The vocabulary does not list `platform_priority` |
| **Refused, no kind** | A block with no `kind`, with identity `platform::PPEP_LOCAL_UNSIGNED_V0` | Construction refuses it. The `PPEP` in the identity does not supply the kind |
| **Refused, code as kind** | A block that declares `kind: PPEP` | Construction refuses it. `PPEP` is a code, and the vocabulary lists only full names |
| **Mutation** | We change construction to take the kind from the identity's first four letters | Construction now admits the no-kind case. This shows the invariant does the refusing |
| **Attribution** | Each refused case's refusal record | It names `platform::PPIV_KIND_DECLARED_V0`, and no other invariant |
| **Structural** | Construction's classification code | It reads the kind only from the envelope's `kind` field. No code turns an identity, file name or folder into a kind |

`platform::PPIV_ENVELOPE_CLOSED_V0` also refuses the no-kind case, because `kind` is a required
envelope field. This invariant must refuse it too. An envelope can include `kind` with a blank value
and pass the envelope check. Only this invariant catches that.

## Machine block

```yaml
envelope:
  identity: platform::PPIV_KIND_DECLARED_V0
  version: 0
  kind: platform_invariant
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  constitution: platform::PPCN_MACHINE_BLOCK_V0
  requirement: [MB-8, MB-9, KV-2, KV-4, KV-5]
  form: refusal
  checked: construction.classification
  refuses_when: kind_absent_or_unregistered
  discharge:
    observational:
      admitted: registered_kind_declared
      refused:
        - unregistered_kind
        - kind_absent_identity_prefix_present
        - code_given_as_kind
      mutation: take_kind_from_identity_prefix
      attribution: refusal_record_names_this_invariant
    structural:
      absent: path_from_identity_file_name_or_folder_to_kind
```

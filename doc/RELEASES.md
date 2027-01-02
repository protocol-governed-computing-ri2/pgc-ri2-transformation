# Releases

A Git instance records the engineering baseline. A platform, a domain and a federation each have
their own release sequence. Publishing an instance leaves those sequences alone.

| Name | What it means |
|---|---|
| `instance-14` | A set of published source trees, one per repository. Development continues on `dev/15` |
| `pgc-ri2` 12.0.0 | The PyPI packages built from `instance-12`. Instances 13 and 14 have none |
| `signed_federated.0` | Platform release 0, which permits development rebuilds |
| `web_contacts.1@signed_federated.0:binding` | `web_contacts`' `CR_1` on that platform. The binding seal is the snapshot that runs, and it includes the policy and behavior parts below it |
| `web.1@signed_federated.0:manifest` | Version 1 of the federation `web`, judged on that platform |

The manifest pins each member by release name and seal digest. Version 1 of `web` selects
`web_contacts` release 1, and release 0 of `web_mail_client`, `web_wallet` and `web_shop`. A change to
`web_wallet` makes its release 1, and version 1 keeps selecting release 0 until a later version selects
release 1. The server loads the selected binding seals together.
Store readiness and activation decide which release may use the records a store already holds.

## Rules the tools enforce

- A domain begins with a full `CR_0`. Each later `CR_<n>` builds on release `n-1`, and holds only
  what it changes.
- A record type changes only in ways that every stored record already meets (S14).
- A published release's change requests never fold (D150). Every new requirement goes into a later
  change, so a store upgrades along the chain that built it.
- A platform change reseals genesis, so every domain release seals again, and the federation's later diffs are rebased onto it.
  The rules stay the same, and so do their approvals.
- Each seal has a root digest. A later seal may reuse leaves from the seals before it, so a kept
  release keeps its whole chain.
- `conform.sh --clean` rebuilds every numbered release from its dossier, and compares every generated file with its committed
  bytes.

## What the tools leave open

On platform release 0 the store may replace a development name. On a released platform a name
identifies one seal for good (D42). The [builder](../tools/build.py) still selects platform
release 0 alone, and a Git tag or a clean rebuild leaves it there. The first published platform
release needs both: the builder selects the release, and the store refuses to replace a released
name.

See decisions D42, D43, D57 and D150 in [DECISIONS.md](DECISIONS.md).

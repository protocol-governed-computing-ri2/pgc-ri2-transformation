# Releases and rebaselining

A Git instance records the engineering baseline. A platform, a domain and a
federation each have their own release sequence. Publishing an instance leaves
those sequences alone.

| Example from instance 7 | What the number means |
|---|---|
| `instance-7` | The published source trees. Development continues on `dev/8`. |
| `local_unsigned.0` | Platform release 0 permits development rebuilds. |
| `web_contacts.6@local_unsigned.0:behavior` | Contacts CR_6 on that platform. The seal includes inherited parts. |
| `conformance.6@local_unsigned.0:manifest` | Federation CR_6 on the platform that judged its manifest. |

The manifest pins each member by release name and seal digest. Federation R6
selects Contacts R6, Mail R3, Wallet R3 and Shop R1. A Wallet change could
produce Wallet R4. The current manifest would still select R3 until a new
manifest selected R4. The server loads the selected domain seals together.
Store readiness and activation govern which release can use existing records.

## What the tools enforce today

- A domain begins with a full `CR_0` ledger. Each later `CR_n` builds on
  release `n-1`. A change of the platform baseline can require rebasing
  those diffs even when the business rules stay the same.
- Each seal has a root digest. A later seal can reuse leaves from its
  baseline chain. Keep that chain available when retaining a release.
- On platform R0 the store can replace an existing development name.
  On a released platform a name permanently identifies one seal (D42).
  The current [builder](../tools/build.py) still selects platform R0.
  A Git tag or a clean rebuild does not enable platform R1.
- `conform.sh --clean` rebuilds the same numbered releases from their
  dossiers. It moves the previous snapshots, evidence and data aside.

## Proposed first stable baseline

The planned federation rename to `web` can keep the existing release numbers.
The owner can decide separately whether to consolidate development history
before first publication. RI-2 has no automatic reset command.

1. Preserve the original dossiers, release packages, seal chains, pin sets
   and evidence. Record the source instance and old identities.
2. Add platform release selection to the builder and verify that the store
   refuses to replace a released name. Use a fresh store for the new lineage.
3. If the owner chooses consolidation, capture each domain's accepted behavior
   in a new full `CR_0`. Review and approve it, rebuild the seals, then pin
   the chosen members in a new `web.0` manifest. Keep `web_fun` standalone.
4. Compare the incremental and consolidated builds using the same owner cases,
   refusals, effects and federation scenarios. Expect new digests. Record the
   old-to-new identity mapping and keep the incremental upgrade tests.
5. Before moving live data, verify readiness, migration and recovery on a
   copy. Retain the prior stores and evidence. Never renumber a published seal
   in place or reuse an existing release tag.

See the [Slice 2 plan](SLICE_2_PLAN.md) and design decisions D42, D43 and D57
in [DESIGN.md](../design/DESIGN.md).

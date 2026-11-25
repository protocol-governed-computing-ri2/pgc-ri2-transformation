# Plan: the platform lanes from the seeds

Today a worker writes all 92 artifacts of the `local_unsigned` registry by hand. This plan moves
every artifact that a seed determines to a generator. It moves every artifact that all platforms
share to one shared registry. Only the two platform capability side effects stay authored for one
platform, because each binds that platform's own built module.

## 1. What the 92 artifacts are

An artifact's name already shows whether it belongs to one platform or to all of them.

| Set | Count | Named | What decides it |
|---|---|---|---|
| Platform behavior: `PBPL`, `PBSC`, `PBST`, `PBRC`, `PBEF`, `PBBD`, `PBEV` (two versions, which become one), `PBBG`, `PBUP`, `PBDL` | 11 | After the platform | The C answers. Each field is an option the designer chose, written as a word, or a value the answers imply |
| Platform profile and environment profile: `PPNP`, `PPEP` | 2 | After the platform | The A and B answers, plus constants every platform shares, such as the standard revision the profile cites |
| Kind contracts and projection contracts | 43 | Shared | The standard and the type system. A-2 selects the kinds a platform admits |
| Platform constitutions | 23 | Shared | The standard. Each row's rule is a judgment, and the census proves its coverage |
| Read operations `PBRO`, `PPAD`, `PPEC`, `PPKV`, authorities `PPAU` | 11 | Shared | Defaults the answers select: A-19, A-20, C8-2 and A-2 |
| Platform capability side effects `PBCS` | 2 | Shared name, platform module | The capability map, and the digest of the module the platform builds |

## 2. What changes

### A. One shared platform registry

- **The 77 shared artifacts move to `pgc-ri2-platforms/registry/`,** in the same lane and kind
  folders. No tool records a folder, so the genesis must seal to the same identity. That proves the
  move changes nothing.
- **The draft tool takes the shared registry as a second root.** A platform's proposals cite the
  shared artifacts through `../../registry/`.
- **The 12 constitution reasons that describe slice 1 are rewritten** to say what construction
  checks, never one platform's state. This change reseals the genesis.
- **A check compares the genesis with A-2.** The genesis lists exactly the kind contracts that the
  platform's A-2 answer admits.
- `PBCS` and its component source stay in each platform's folder.

### B. The lane map and the generator

- **A shared catalog, `catalogs/PLATFORM_LANE_MAP_V0.md`, holds the transformation rules.** For each
  of the 12 per-platform kinds, it says how each declaration field comes from the seed items:
  - an option-to-value table, such as "Wasm instance per execution" to
    `wasm_instance_per_execution`;
  - a constant, such as the debug log's `lines_at`;
  - a list that other answers imply, such as each store in `PBST`.

  Every platform answers the same questions with the same options, so one map serves every
  platform.
- **`tools/generator/platform_lanes.py` writes the 12 artifacts** from a platform's seeds and the
  map. It writes each artifact's prose from the map too, and holds no content of its own.
- **Accepted when the regenerated `local_unsigned` lanes seal the genesis to the same identity.**
  Prose never enters the identity. `regression.sh --clean` deletes the 12 files and regenerates
  them.
- **`signed_federated` runs the same generator.** It refuses, naming each answer its lanes need and
  its designer has not decided.

### C. One evidence artifact

`PBEV_LOCAL_UNSIGNED_V0` (no protection) and the change proposal that seals `V1` (a hash chain)
show a baseline change from slice 1. Under the dev-mode rule, the genesis takes the current answer,
a hash chain, directly. `V0` and the evidence change proposal retire. The domain proposals and
`tools/tests/baseline_cases.py` keep testing baseline changes.

## 3. Order of work

| Step | Delivers | Proves |
|---|---|---|
| 1 | The shared registry and the second root (A) | The genesis seals to the same identity |
| 2 | The lane map and the generator (B) | The regenerated lanes seal to the same identity |
| 3 | One evidence artifact (C), the rewritten reasons and the A-2 check (A) | The genesis reseals. Collatz and webmail pass on it |
| 4 | `signed_federated` through the generator | It refuses, naming each undecided answer |

Each step ends with `regression.sh --clean` run twice, and a SOTU entry. Closing `CR_0` follows.

## 4. What it leaves out

- **Generating the constitutions.** Each row stays authored.
- **The constitution renames and the end of artifact versions.** They need a declared revision of
  the standard.
- **Answering `signed_federated`'s open questions.** That belongs to its designer.

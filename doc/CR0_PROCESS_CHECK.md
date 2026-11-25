# CR_0 process check

This check looks back over the building of `CR_0` for the platform `local_unsigned` and the domains
`collatz_conjecture` and `webmail`. It answers two questions: how the dossier process held up, and
how much of the sealed snapshot people still write by hand.

## 1. How the process held up

### What worked

- **The ledger drives the domain.** Webmail's 94 lane artifacts and its 12 store modules
  regenerate byte for byte from one ledger and its decision log. Each change to webmail in M6 and
  M7 began as a ledger answer, never as an edit to an artifact.
- **The clean regression keeps everyone honest.** `regression.sh --clean` deletes every generated
  file, rebuilds it from what people write, and requires the same bytes. It caught every slip in
  M6 and M7, including a tool file that was overwritten by mistake.
- **Each rule proves itself with a defect.** A planted defect must fail for each runtime rule, and
  a ledger defect must stop at the ledger for each law. A check that cannot fail does not count.
- **The owner decided at each fork.** The worker asked about each real choice and wrote it down:
  who the caller is, where the request log lives, how a link is granted, and which cases to add.
  KISS settled the rest.

### What cost the most

- **Every contract change reseals the genesis.** The genesis changed identity four times in M6 and
  M7. Each change redrafted Collatz and webmail. The cost is mechanical, but it hides real changes
  among routine ones.
- **Generators read prose.** Five rules in the generators decide by reading the designer's words:
  - a link change "adds" or "ends";
  - an operation's `thing` names a state, as in "the contacts the caller's account owns";
  - a refusal outcome matches a unique field by the field's name;
  - a person's message matches an outcome only by meaning (R10);
  - an apostrophe in a request once broke the ledger reader.

  Each rule works for webmail, and each one breaks for a designer who phrases things differently.
- **Change requests during development added ceremony.** Platform CR_1 and CR_2 and webmail CR_1
  folded back into `CR_0`. In development, a fix or an enhancement now changes `CR_0` in place.
- **Confirmations weakened under speed.** In the M7 sweep, the worker logged webmail's two new
  operations and cases 20 and 21 under the owner's approval of the plan. The process asks the
  designer to confirm each answer.
- **The task list fell behind.** `TODO_REFACTOR_CONSTRUCTION.md` lists M6 and M7 items as open
  after both milestones closed.

## 2. What people still write by hand

| Set | Artifacts | Written by |
|---|---|---|
| `local_unsigned` registry | 14 | Generator, from its seeds (12), and hand (2 capability side effects) |
| Shared platform registry | 77 | Hand: the contracts, constitutions and defaults every platform shares |
| `signed_federated` registry | 0 | Not built |
| `collatz_conjecture` registry | 14 | Generator, from its ledger |
| `webmail` registry | 94 | Generator, from its ledger |
| Webmail store modules | 12 | Generator, from its ledger |
| Collatz components, platform store and effect modules | 4 | Hand: real computation |
| Webmail case requests, 21 cases | 1 file | The worker restates, and the owner confirms |
| Webmail component input sets | 12 files, 24 sets | The worker, unconfirmed |
| Planted defects and ledger defects | 9 files | The worker |

**The domain side is close to worker neutral.** Another worker who answers the same ledger the same
way produces the same webmail snapshot. Worker judgment remains in three places: the case requests,
the input sets and the planted defects.

**The platform side now follows its seeds too.** A worker first wrote all 92 platform artifacts by
hand, from seeds that already held every answer as data. The 92 fall into four groups:

| Group | Count | Where it lives now |
|---|---|---|
| The platform's own lane artifacts: its profile, environment profile, placement, scheduling, state and storage, recovery, external effects, interaction binding, evidence, budget, change and versioning, and debug log | 12 | Generated. `tools/generator/platform_lanes.py` applies the rules of `catalogs/PLATFORM_LANE_MAP_V0.md` to the seeds. The 12 it wrote matched the hand-written machine blocks exactly |
| Kind contracts and projection contracts | 43 | The shared registry, `pgc-ri2-platforms/registry/`. A platform's A-2 answer selects the kinds it admits, and a check holds the genesis to exactly those contracts |
| Read operations, authorities, kind vocabulary, record field classification, admissibility table | 11 | The shared registry. The capability map and the A answers select them |
| Platform constitutions | 23 | The shared registry, authored. Each row restates a requirement of the standard and states the rule that enforces it. That is judgment, so nothing generates it. The census proves every requirement sits in exactly one row |
| Capability side effects | 2 | The platform's folder, authored. Each binds the module the platform builds |

The shared registry moved without changing the genesis identity, which proves that no tool records a
folder. The evidence artifact now takes the platform's current answer, a hash chain, directly.

**The generator also shows what a second platform lacks.** Run on `signed_federated`, it refuses
with seven questions that platform's designer has not decided. It writes nothing until they are
answered.

**The five prose rules should become structured answers.** Each rule becomes an option or a
reference in the template:

| Today the generator reads | The template asks instead |
|---|---|
| "adds one link" or "ends one link" | `link`: adds · ends |
| "the contacts the caller's account owns" | `thing`: one C-1 state, or the C-5 record |
| A refusal outcome that names a unique field | `refuses`: the C-1 field whose rule the outcome reports |
| P-3 messages matched to outcomes by meaning | `says`: for each declared outcome, the sentence a person sees (R10) |

**Worker judgment in the verification files can shrink too.** A structured `given` in O-5 lets a
generator write the case requests. Input sets can come from the same structured states. Only the
planted defects stay authored, because a defect is an idea about what could go wrong.

## 3. What closing CR_0 takes

1. **The owner confirms the answers logged under the plan approval:** `list groups`,
   `review activity`, and cases 20 and 21.
2. **R10:** each domain outcome declares the sentence a person sees, so the page meets P-3.
3. **R9:** the component check and run case records fit the evidence record shape.
4. **R11:** rows EX-5 and EX-14 name the runtime's plan check as their proof, and EN-9 names the
   closure-failure probes.
5. **The remaining ledger laws:** K1, K3, K4, K5 and G2 stop their mistakes at the ledger.
6. **Freeze the genesis,** and name it in `CLAUDE.md`.

The structured template answers can close with `CR_0` or open the next milestone. They change the
domain template and the generators, not the runtime.

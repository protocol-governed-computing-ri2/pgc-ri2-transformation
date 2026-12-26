# RI-2 Field Guide

This guide helps people and AI agents work on RI-2. It gives the whole system on one page, the mistakes
to avoid, a recipe for each common task, and the fix for each common refusal.

The guide explains and decides nothing. The sealed snapshot says what a system does. The kind
definitions and constitutions hold the rules. When this guide disagrees with either, correct the guide.

| You want to | Read |
|---|---|
| Understand RI-2 quickly | Sections 1 and 2 |
| Change something | Sections 3 and 4 |
| Understand a refusal | Section 5 |
| Write or review an artifact's prose | Section 6 |
| Judge whether work is finished | Section 7 |

## 1. RI-2 on one page

RI-2 runs only what people declared and accepted. It leaves a record of every decision it makes.

```
people answer → tools generate → construction judges and seals → runtime runs → evidence records
   dossier         registry               snapshot                    run            record
```

| Step | Who acts | What happens |
|---|---|---|
| **Decide** | The owner and the designer | They state what the system must do, in a change request or a ledger |
| **Generate** | The tools | They write the declarations that follow from the answers |
| **Realize** | A developer | They write each component the declarations ask for, and the checks test it |
| **Judge** | Construction | It admits a proposal whole and seals a snapshot, or refuses the proposal and says why |
| **Run** | The runtime | It follows the sealed plan and judges each request by the sealed rules |
| **Record** | Construction, the runtime and the inspector | Each one records its own decisions, refusals included |

**Remember it in one line:** *people decide, tools generate, construction judges, the runtime runs, and
evidence records.*

**Three sets stay apart.** People write the **authored set**, which says what must hold. People write the
**implementation**, which does the work. Machines write the **produced set**: the snapshots and the
evidence.

**Three statements stay apart.** **Policy** says what must hold. **Behavior** says what to do. **Binding** says
who and what makes it real. Each one seals in its own step, in that order.

### What PGC resembles, and how it differs

| It resembles | The difference |
|---|---|
| A workflow engine | An engine runs the workflow it is given. RI-2 first proves that the workflow meets its policy, then seals it |
| A policy engine | A policy engine judges requests to a program that already exists. RI-2 also judges the program, before it can run |
| A permission system | Permissions guard actions that code can already take. In RI-2, a run starts only through a declared grant, and takes only declared steps |
| A code generator | A generator's output becomes code that people edit. In RI-2, people change the answers, and the tools generate again |

## 2. Eight rules to work by

1. **Change the source.** Edit the change request, the platform ledger, the shared policy or the component.
   Then build again.
2. **Declare everything.** The machines read only what they are handed. A missing declaration stops them.
3. **Let a refusal stand.** Fix its cause. A fallback or a default hides the decision someone still has to make.
4. **Keep business meaning in declarations.** The runtime, the tools and the web edge stay the same for every domain.
5. **Reach records through the eight state operations.** They are the only way to read or change a record.
6. **Reach the outside world through a door.** A side effect names each door it uses. A transform uses none.
7. **Name things by identity.** Each artifact states its own identity. A folder or file name proves nothing.
8. **Let a person accept.** An AI agent may draft and propose. The owner approves.

## 3. Mistakes to avoid

| Mistake | Why it hurts | Do this |
|---|---|---|
| Editing a generated artifact | The next build overwrites the edit, or refuses the difference | Change the answer it came from |
| Editing a snapshot or a record | Its digest stops matching its content | Build a new release |
| Adding a fallback or a default | It hides a missing decision | Refuse, and ask the designer |
| Putting a business rule in a component | Nobody can read or judge the rule in the declarations | State the rule in the contract. The platform evaluates it |
| Naming a domain in a tool or in the runtime | The machine now serves one domain | Move the fact into a declaration |
| Scanning a folder for input | A stray file can change the result | Pass each file as an argument |
| Changing another subdomain's records | The other subdomain loses control of its own rules | Announce an event, or ask through a service. The owner of the records decides |
| Letting the source of an event name its listeners | Each new listener then changes the source | Announce the fact. Each receiver declares what it listens to |
| Holding a run open while it waits | A run decides once and ends | Put the waiting in the record's state, with a deadline |
| Treating an uncertain outside change as a failure | The change may have happened, and a blind repeat may do it twice | Declare an uncertain outcome, and let the platform reconcile |
| Letting an AI model's answer choose a route | The answer may differ next time | Record the answer, then let a declared rule judge it |
| Reading evidence to make a decision | Evidence records what happened. It gives no authority | Read the governed record |
| Treating a proved identity as permission | Knowing who someone is says nothing about what they may do | Declare a grant |
| Folding a new requirement into a published release | A store that ran the release loses its upgrade path | Write the next change request |

## 4. How do I…?

`RUNBOOK.md` gives every command. These recipes give the order of work and the runbook section to
open.

### Change what a domain does

1. Write the next change request, `CR_<n+1>`. It holds only what changes.
2. Project it, draw its diagrams and check it (runbook §9a).
3. Ask the owner to approve it. Any later change to its binding text needs a new approval.
4. Build it on the release before it (runbook §8). Use a scratch store while you draft.
5. Run the clean regression (runbook §4).

### Add a domain

1. Copy the parent and child templates from `../catalogs/`. `CR_AUTHORING_GUIDELINES.md` explains them.
2. Find every workflow. Walk each person's journey, each record's life and each event's listeners.
3. Write one parent contract, one child contract per workflow, and the translation.
4. Project, check and approve the change request, then build the domain (runbook §9a and §3).
5. Add the domain to `conform.sh`, with its run cases and planted defects.

A new domain leaves construction and the runtime as they are. When a domain seems to need a change in
either, first look for the declaration that is missing.

### Add a component

1. State the need in the workflow's contract, as a computation or an outside effect.
2. Build through the behavior seal. The generated contract now says what the component takes and gives.
3. Write the Rust crate in the domain's `implementation/` folder, and import only the declared doors. A generator
   writes the mail side effects.
4. Give it input sets that state the exact results.
5. Build again. The build checks the component, then binds it by its digest (runbook §9f).

### Add a door or a read operation

This is a platform change, and every domain on the platform feels it.

1. Show that the need is general. More than one kind of business could use it.
2. Agree the change with the platform designer. The platform ledger and `CAPABILITY_MAP.md` decide what a
   platform offers.
3. Follow the next recipe.

### Change a platform

1. Change the platform ledger, or the shared policy in `pgc-ri2-platforms/registry/`.
2. Check the ledger and regenerate the seeds (runbook §9b).
3. Rebuild the genesis in a scratch store, then rebase every later change request onto it (runbook §9c).
4. Check the platform (runbook §5), then run the clean regression (runbook §4).

A platform change gives every snapshot a new identity. Combine several platform changes into one when you can.

### Add a member to a federation

1. Confirm that the domain's profile accepts the federation.
2. Write the federation's next change. Pin one sealed release of the member. List each event it may receive and
   each service it may call.
3. Build the federation (runbook §7).

### Find out why something is so

| Question | Look at |
|---|---|
| What does this system declare? | The inspector's web page (runbook §6) |
| Who may start a workflow? | The inspector's **Authorization** page |
| Why did a run end this way? | Its execution record in `evidence/`: the grant, each rule with its result, and the path |
| Why did construction refuse? | The refusal's row, `<constitution>#<requirement>`, then that row in the constitution |
| Why does the design say this? | `../design/DESIGN.md`, which gives each decision and its reason |

## 5. When something refuses

A refusal is an answer. Read the stage, the cause and the name of the rule before you change anything.

**First, find which kind of stop you have.**

| You see | It means |
|---|---|
| `refused at stage <n>` | The build stopped. The message names the cause: the ledger, a generator, the baseline, or construction and the checks |
| `refused by <rule>` | The runtime worked, and a declared rule refused this request |
| `stopped, a closure failure` | The run could not go on. A component or a declaration needs repair |

**Then find the message.**

| Message or symptom | Cause | Fix |
|---|---|---|
| `carries no approval` | The owner has yet to approve this change request | Ask the owner to approve it |
| `the owner approved package …`, and the request `now composes to …` | A contract or the translation changed after approval | Review the change, and ask the owner again |
| A ledger `differs from what … projects` | Someone edited a projected file, or changed the request and skipped the projection | Project the change request again |
| A change `builds on` one identity, and the release has another `head` | The platform changed, and the chain has new identities | Rebase the change request (runbook §9c) |
| `a second head` | The store already holds another draft of this release | Build the draft in an empty scratch store |
| `reference_to_superseded_identity` | An artifact still names one that the change replaces | Change that reference in the same proposal |
| `the store is not ready` | No activation has prepared this store for the release | Run `ready`, review its report, then run `activate` |
| `the operator approved revision …` | The store changed after the readiness check | Run `ready` again, and activate at the revision it reports |
| `UPDATE_RECORD_TYPE refuses …` | Stored records do not fit the new record type | Redesign the change so that every stored record fits, or declare a migration |
| `You do not hold the role …` | The caller asked to act in a role they lack | Act in a role they hold, or ask the domain's owner to assign it |
| `This request identity already names another request.` | Someone reused a request identity with other content | Send the request under a new identity |
| `ran out of fuel` | The run cost more than its binding allows | Read the inspector's **Profile** page. Fix the component, or build again to measure its cost |
| A component refuses to load or bind | Its bytes and its named digest differ | Build the domain again |
| The inspector says `no standing`, or sign-in fails | It cannot identify you as a reader the profile names | Pass the operator token, or open the full address it printed |
| The two checkers print `DIFFERENT` | The Python checker and construction disagree | Compare the two reports (runbook §5). One of the two has a defect |
| `another conform.sh runs` | A regression is already running | Wait for it to end |
| An identity changed, and you expected none | Some input to the build changed | Compare the two seals in the inspector, and find the first artifact that differs |

**Prefer the earliest catch.** When a run exposes a fault that construction could have caught, add the missing law and
a planted defect. The next fault of that kind then stops before it is sealed.

## 6. Writing the prose around an artifact

An artifact has a machine block and prose. The machines read only the block. The prose explains it to people.

1. **Explain the choice.** Say why the artifact has this shape. The block cannot say that.
2. **Cite a rule, and leave its text at the source.** Name the document and the requirement. A copied rule goes stale,
   and readers may trust the copy.
3. **Leave the block's values in the block.** A value written twice can disagree with itself.
4. **Say what the artifact does not prove.** For example, a mail server's receipt shows that the server took the message.
   It says nothing about whether anyone read it.
5. **Choose headings that explain.** Use *Why this shape* or *What this does not prove*. A heading such as *Requirements*
   makes an explanation look like a rule.

`draw_reading_views.py --compare` finds prose that names something its block lacks (runbook §5). A reviewer checks
the rest.

## 7. What a pass proves

**Admitted is different from good.** Construction shows that a design is complete and breaks no rule it checks. Only people can
say that it solves the right problem. So review the design even when every check passes.

**Faults hide on paths nobody has run.** A long quiet period may only mean that nobody took the path. Give every
outcome a run case, and give every law a planted defect that must be refused. A check that has never refused anything is
still unproved.

**A pass covers what it names.** Three measures report completeness, each on its own:

| Measure | Full when |
|---|---|
| **Declaration** | Every question has an answer, and nothing is open |
| **Derivation** | Every generated file matches its regeneration |
| **Verification** | Every component passes its checks, and every run case passes its run |

Report each measure separately, and report an open case as open.

## 8. Where to go next

| Question | Document |
|---|---|
| What is the model? | `../design/1c_design_model_layers.md`, told through one small shop |
| What does a word mean? | `../design/1b_design_terms.md` |
| How do the repositories fit together? | `.github/ARCHITECTURE.md` |
| Which command do I run? | `RUNBOOK.md` |
| Which rules does the model hold? | `../catalogs/MODEL_RULES.md` |
| Why was it decided this way? | `../design/DESIGN.md` |
| What must any realization do? | The Open PGC Standard |

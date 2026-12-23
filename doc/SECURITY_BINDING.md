# Security binding · design patch

An atomic workflow answers three questions. Its policy says what is permitted. Its behavior says
what it does. Its bindings say who or what may make it happen, how it is carried out, and what
evidence a run leaves. RI-2 binds realizations explicitly, through `DERB`. It has no binding for
authority. This patch adds one.

## 1. The gap

Every grant that lets a workflow start exists today, but in three lanes, and one of them twice.

| A run starts on | The grant lives in | Lane |
|---|---|---|
| A command | The ingress command path's `authorization`: a condition over the actor's name, such as `actor.name == 'wallet operator'`, a record guard and a sign-in account | Domain behavior |
| An event, a deadline or a reply | A row of the domain constitution with `authorizes`, which the ingress path names in `authorized_by` | Domain policy |
| A service request | A constitution row with `authorizes: {on_request, from}`, and the federation manifest's `requests` entry | Domain policy and federation policy |
| Identification and authentication | The platform's interaction binding, `PBBD_*`, field `actor_identity` | Platform binding |

Three consequences follow:

- **A grant changes the wrong lane.** Revoking an actor rewrites an ingress, so behavior and binding
  reseal. Changing an event grant rewrites the constitution, and a policy change re-lists every
  behavior artifact of the domain.
- **A command grant names no actor.** The condition compares `actor.name` with a word, and the
  ingress lists no actor it admits, so construction cannot check that the grant names a declared
  actor.
- **A request is granted twice.** The receiver's constitution and the federation manifest each
  permit the same caller and contract.

## 2. Decisions

1. **A new kind, the domain security binding,** with the code `DESB` and identities
   `<domain>::DESB_<WORKFLOW>`. It belongs to the domain binding part, beside `DERB`. Each atomic
   workflow has exactly one. Like every binding, it stands outside the workflow's membership, so the
   atom's cardinality stays as design 3a fixes it: one `WF`, one each of `TI`, `TE` and `EV`, one or
   more `CC`, and any number of `CT` and `CS`.

2. **The security binding holds one grant per way the workflow may start.** Each grant names its
   trigger and the authority behind it:

   | Trigger | The grant names |
   |---|---|
   | `command` | The actors, by the word each `DBAC_` declares, since a binding never refers to a participant; the condition over the actor and the request; any record guard and sign-in account; the refusal message; when the check runs |
   | `event` | The publishing domain and its event |
   | `request` | The calling domain and the service contract |
   | `reply` | The service contract and the reply outcome |
   | `deadline` | The record and the state it waits in |

   Each grant carries the owner's reason. A workflow starts only through a grant. A trigger with no
   grant starts nothing, so no authority is ambient or inherited.

3. **The ingress keeps only the mechanics of each path.** It keeps the public name, the
   normalization of the entries, the event's input mapping, and the deadline's state and seconds.
   `authorization` and `authorized_by` leave it. The ingress says how the workflow reads a stimulus.
   The security binding says whether the stimulus may start it.

4. **Policy keeps the limits, and the binding stays inside them.** Each standing row of the domain
   constitution keeps its requirement and reason, and drops `authorizes`, since the grant now lives
   in the binding. A condition over an event stays in the constitution, and the grant names it. The kind contract of the
   security binding states the limits every grant must meet, and construction checks them:
   - a command grant names only actors its domain declares;
   - an event grant names only an event its own domain announces, or one the federation manifest
     relays to the domain;
   - a request or reply grant names only a contract the federation manifest permits for that caller;
   - a deadline grant names only a record its workflow changes, in a state of that record's
     lifecycle.

5. **The federation manifest enables each edge between members. The receiver's binding grants it.**
   A member is one domain of the federation. A cross-member start is a run that one member's event,
   service request or reply starts in another member. It starts only when both hold. This is the eligibility the model states: an
   enabled edge, and a grant in the same configuration.

6. **Construction resolves every grant before it seals.** The plan names, for each workflow, its
   security binding and the grant behind each path. Construction refuses:
   - a path with no grant;
   - a grant with no path;
   - two grants for one trigger;
   - a grant outside the limits of decision 4.

   Conditions that depend on the request still run at execution.

7. **Execution enforces the admitted grant, and the evidence names it.** Each execution record names
   the security binding and the grant that admitted or refused the run. A run an event started keeps
   the event's identity as its cause, apart from the receiver's grant. The original actor stays in
   the causal history.

8. **Every domain seals a binding.** Each workflow has a security binding, so every release now
   seals its binding part, and the binding seal is the executable snapshot. Today a domain with no
   component runs its behavior seal.

9. **Two questions stay open.**
   - Per-workflow evidence obligations, the record a claim needs and who may verify it, wait for a
     claim that needs them. Platform evidence policy keeps retention.
   - The atom's effective policy stays a derived view, traced to its sources. No new artifact holds
     it.

## 3. What does not change

- **The ledger.** B-5 holds each workflow's authorization, O-6 each listener, and O-7 each deadline.
  The generators route those answers to the security binding instead of the ingress and the
  constitution.
- **The change requests and their translations.** They feed the same questions.
- **Every run's outcome.** Each run, refusal and message stays as before. The policy, behavior and
  binding seals change.
- **Runtime binding.** A step names a `CC`. A `CT` or `CS` realizes it. A `DERB` names that `CT` or
  `CS`, and selects the checked component and its place. Construction checks that each executable
  step closes this chain.
- **Identification and authentication.** They stay in the platform's interaction binding.

## 4. Implementation, in stages

Each stage ends with `conform.sh` passing, and every run outcome equal to the stage before.

| Stage | Repository | Work |
|---|---|---|
| A | `pgc-ri2-platforms` | The kind contract `PPKC_DOMAIN_SECURITY_BINDING`, with the limits of decision 4. The `DESB` entry in the kind vocabulary. `PPKC_TRANSPORT_INGRESS` without `authorization` and `authorized_by`. `PPKC_DOMAIN_CONSTITUTION` without `authorizes`. The genesis sealed again |
| B | `pgc-ri2-transformation` | `ledger_to_behavior.py` writes a security binding for every workflow, at derivation, and leaves the grant out of the ingress. `ledger_to_policy.py` stops writing `authorizes` rows. `build.py` seals the binding part for every domain. `check_lanes.py`, `ledger_to_run_cases.py`, `registry_to_derivation.py` and the reading views follow |
| C | `pgc-ri2-construction` | `plan.rs` resolves each path's grant from the security binding, and refuses as decision 6 says. Parity with `check_lanes.py` holds |
| D | `pgc-ri2-execution` | The runtime takes each command's authorization, and the listener each standing grant, from the plan's grant. The relay checks the manifest edge and the receiver's grant. `serve` decides who sees which page from the same grants. The execution record names the grant |
| E | `pgc-ri2-snapshot` | The inspector shows each workflow's grants beside its rules |
| F | `pgc-ri2-conformance` | Planted build defects prove laws T3, U1, U2 and U3: a path with no grant, a grant for a trigger the ingress does not take, a grant with two triggers, a grant naming an undeclared actor, and a grant naming a condition its constitution lacks. A runtime test proves that an operation with no binding starts no run. The defect of an event grant outside the manifest joins the federation's defects in step 3.4 |

Stages A to E change together, since the readers and the seals must agree. The suite proves them as
one step, on the four members at their standalone `CR_0`. The cross-member changes of Slice 2 step
3.4 follow, and their grants go straight into each receiver's security binding.

## 5. Proof

- **Same outcomes.** Every run case, state case and scenario gives the same outcome and message as
  before the patch.
- **Grant refusals.** Construction refuses a command path with no grant, a grant that names an actor
  the domain does not declare, and an event grant the manifest does not enable.
- **A revocation is a binding-only release.** In a copy of `web_wallet`, removing the wallet
  operator's grant to open a wallet changes the binding seal alone. Policy and behavior keep their
  seals, and the operator's request is refused.
- **Edge and grant are both needed.** With an event and its retention held fixed, withdrawing the
  receiver's grant in a new configuration starts no run, and the event stays as evidence. Restoring
  the grant and removing the manifest's edge gives the same absence of a run.

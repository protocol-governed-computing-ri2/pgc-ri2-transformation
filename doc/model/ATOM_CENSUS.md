# Atom census

This note sorts every RI-2 artifact into the ontology of design 1a §2.7: atomic workflows, state
atoms, ports, interaction atoms and rules. It is stage A1 of wave 0 in `MODEL_REALIGNMENT_PLAN.md`.
It asks one question: does the ontology cover everything a system declares? It changes no artifact.

## 1. Population and method

The census reads the seven seals of the artifact inventory: the genesis `local_unsigned.0:binding`,
the latest release of each web domain (`web_contacts.5`, `web_fun.1`, `web_mail_client.2`,
`web_shop.2`, `web_wallet.1`) and the federation manifest `web.4`. These hold 1,132 occurrences of
424 distinct artifacts, as the inventory found. The repositories stood at `pgc-ri2-platforms`
`56d3ce2` and `pgc-ri2-conformance` `52e6190`.

The inspector supplied every declaration through its declared reads: `PBRO_ARTIFACTS_BY_KIND` for
the names in each seal, and `PBRO_ARTIFACT_BY_IDENTITY` for each declaration. The inspector wrote its
read records to a scratch folder, so the store's `evidence/` stayed unchanged. A script then joined
the declarations: ports to workflows, members to workflows, start paths to grants, sources to
receivers, and transitions to their deciders.

## 2. The result

| Class | Artifacts | Kinds | In the ontology |
|---|---:|---|---|
| Port | 139 | `DBTI`, `DBTE`, `DBEV`, `DBSC` | Yes |
| Rule | 47 | `PPNP`, `PPEP`, `PPAU`, `PPCN`, `PPAD`, `PPEC`, `DPNP`, `DPCN`, `DPAU`, `FPNP` | Yes |
| Atomic workflow | 44 | `DBWF` | Yes |
| Interaction atoms, as the receiver's grants | 44 | `DESB` | Yes |
| Member of an atomic workflow | 27 | `DBCC`, `DBCT`, `DBCS` | Yes |
| State atom | 7 | `DPOT` (`DPLT` has none) | Yes |
| Molecule (subdomain) | 6 | `DPSD` | Yes |
| Composition (crossings) | 1 | `FPMF` | Yes |
| Language | 46 | `PPKV`, `PPKC` | No |
| Participant | 16 | `DBAC`, `PBAC` | No |
| Inspection | 15 | `PPPJ`, `PBRO` | No |
| Platform operation | 11 | `PBSW`, `PBCS` | No |
| Binding | 11 | `DERB`, `PERB`, `PEIB` | No |
| Platform mechanism | 10 | `PBST`, `PBSC`, `PBRC`, `PBLS`, `PBUP`, `PBPL`, `PBEF`, `PBEV`, `PBDL`, `PBBG` | No |
| **Total** | **424** | | **315 in, 109 outside** |

**By scope, the picture is sharp.**

| Scope | Artifacts | In the ontology | Outside it |
|---|---:|---:|---|
| Domain | 304 | 282 | 15 actors and 7 runtime bindings |
| Federation | 2 | 2 | None |
| Platform | 118 | 31, all rules | 87: language, inspection, operations, mechanisms, bindings and the inspector's actor |

**The three atoms describe the business, and they describe it almost completely.** Every domain
artifact fits except actors and runtime bindings. Neither is a gap. Actors are the sources of
commands (1a §2.7). Runtime bindings sit in the binding layer and connect members to components.

**The platform is the road, not a vehicle.** 87 of the platform's 118 artifacts are neither atoms
nor rules. They are the language, the operations every state atom shares, the mechanisms that run
the atoms, and inspection. The platform needs its own ontology, with these as its candidate
classes.

## 3. What holds

| Check | Result |
|---|---|
| Each ingress, egress and event belongs to exactly one atomic workflow | 132 of 132 |
| Each atomic workflow announces exactly one event | 44 of 44 |
| Each component contract serves exactly one atomic workflow | 20 of 20 |
| Each transform and side effect realizes a contract of one workflow, and has exactly one runtime binding | 7 of 7 |
| Each start path pairs with exactly one grant of the same trigger | 65 paths, 65 grants, none left over on either side |
| Each crossing between domains is listed in the manifest | 15 of 15 |
| Each state atom's transitions belong to workflows of its own subdomain | 7 of 7 |
| Each lifecycle transition names the decision that may take it | 34 of 34 |

The interaction atom is real in RI-2's data. Each one is a start path and its grant, matched by
trigger, together with a manifest entry when it crosses domains.

## 4. Findings

| # | Finding | Evidence | What it asks of the model |
|---|---|---|---|
| F1 | **No artifact holds an interaction atom.** Each one is assembled from an ingress path, a grant and, when it crosses domains, a manifest entry | The 65 pairs of §3 | Declare the interaction atom as an aggregate (1a §2.6), so construction checks the pairing as a shape |
| F2 | **Triggers come from the three predicted sources, plus a fourth way an actor acts.** 44 commands come from actors, 17 triggers from atomic workflows (5 events, 7 replies, 5 service requests) and 2 deadlines from state atoms. In 2 more, the platform signs a person in, and the sign-in calls another member's service contract on that person's behalf | `web_shop::DBAC_SHOPPER` and `web_wallet::DBAC_PERSON` name a contract in `signs_in_through` | Name the sign-in as an actor's interaction that the platform carries. It is also a fourth home for how an actor is identified (matrix Q4) |
| F3 | **A transition is a move together with the decision that takes it.** Several decisions may share one move. `ORDER`'s move from ordered to cancelled has two transitions: one by `cancel_order`, one by `expire_order`. `WALLET`'s creation has four | All 34 lifecycle transitions name their decider in `by` | 1a I-05 holds once a transition is defined this way. The state atom names its deciders: an inverse link of the kind 1a §2.6 asks to declare |
| F4 | **Service contracts are ports, and a workflow may have several.** Each of the 7 service contracts is answered by exactly one workflow. `SEND_NOTICE` answers two | `DBSC_NOTICE`, `DBSC_WALLET_NOTICE` | An atomic workflow's ports are its ingress, egress and event, plus zero or more service contracts |
| F5 | **Most events are evidence and status alone.** 41 of 44 events have no receiver. The 5 event starts go to 3 events | `USER_ENROLLED` starts 3 workflows, `ORDER_PAID` and `ORDER_PICKED` start one each | Confirms the event as a source port (1a §2.7). Corrects the earlier count of 39 |
| F6 | **A molecule may hold no state atom.** `web_mail_client` and `web_fun` declare no record types. Their state lives outside: a mail server, and an append-only log on the local machine | Their side effects name `reaches: mail_server` and `reaches: local_place` | Name an outside system as the counterpart of a state atom. Its state is reached only through side effects, which are members of atomic workflows |
| F7 | **The platform needs its own ontology** | §2, by scope | Define the platform's classes: language, shared operations, mechanisms, inspection and bindings |
| F8 | **`DPLT` has no artifact, so links between record types have no state atom yet** | No link type in any seal | Test whether a link is a state atom of its own or part of the two it joins, before relying on either |

## 5. Proposed changes to design 1a

1. §2.7: count an atomic workflow's service contracts among its ports (F4).
2. §2.7: name the actor's sign-in as a trigger the platform carries for an actor (F2).
3. §2.7 and §6.3: define a transition as a move with its deciding workflow, and restate I-05 in
   those terms (F3).
4. §2.7: add the outside system as the counterpart of a state atom, and allow a subdomain with no
   state atom (F6).
5. §2.7: state that the three atoms describe the business, and that the platform is the road they
   run on, with its own classes (F7).

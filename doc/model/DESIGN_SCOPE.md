# Scope of the model design

The owner closed the model design. This register lists everything the design had to settle, and says
where each answer went: into design 1c or a list, to the standard, into the rebaseline, or aside with
a reason. Section 8 lists what the model asks of RI-2.

## 1. Dispositions

| Disposition | Means |
|---|---|
| **Settled** | Design 1c or a list states the answer |
| **Standard** | The proposed standard revision carries it, drafted or planned |
| **Rebaseline** | The design is settled, and RI-2 takes the change in the rebaseline |
| **Later** | The design is settled, and the change waits until RI-2 is public |
| **Aside** | The model leaves it out, for the stated reason |

## 2. The documents

| Document | Holds |
|---|---|
| Design 1a, model and foundation | The theory, in words and in set notation. It takes the new wording at the rebaseline |
| Design 1b, terms | One name for each thing. It takes the new names at the rebaseline |
| Design 1c, the model in five layers | The ideas and reasons, told through one small shop |
| List 1, vocabulary | Every kind, relation, aggregate and category, with RI-2's kind codes |
| List 2, rules | Every rule on a specification and on the machines, with the standard's requirements |
| List 3, specification | What a release holds, when it is closed, how it grows and how members compose |
| List 4, runs | Every guarantee about a run, a commit, a delivery and an outside change |
| List 5, binding | Identification, grants, components, evidence, privacy and trust |

**Design 1c stays, and the lists are working material.** The owner chose one short document over five long
ones. The rebaseline moves the lists' content to its lasting homes: the kind definitions, the
constitutions and designs 2a to 4d. The lists then go.

**The model says what any implementation must do.** Designs 2a to 4d say how RI-2 does it.

## 3. The model's own requests (design 1a §16)

| # | Item | Disposition |
|---|---|---|
| 1 | Each step resolves to an operation. A workflow may have no component contract | Settled: List 1 §5.3. Rebaseline |
| 2 | The evaluator realizes check contracts | Settled: List 1 §8. Rebaseline |
| 3 | An effect declares whether it observes or changes | Settled: List 1 §5.3. Rebaseline |
| 4 | Compare each grant's reason with its encoded restriction | Settled: 5 of 65 disagree. A member calls by service request alone, List 1 §8. Rebaseline |
| 5 | Shared definitions across roads | Settled: List 1. Rebaseline |
| 6 | Language kinds stand apart | Settled: List 1 §4. Rebaseline |
| 7 | One source and several checks per requirement | Settled: List 2 §2. Rebaseline |
| 8 | A domain narrows its platform | Settled: List 2 §6. Rebaseline. The test on a second platform comes later |
| 9 | Evidence obligations | Settled: List 1 §9 gives the shape, and List 5 §6 says which claims need one and how construction tests it. Recording them at run time comes later |
| 10 | Kinds with no artifact: the pure door and the link type | The pure door merged into door. The link type passed its test, and its first use comes later |

## 4. The matrix questions

| # | Question | Disposition |
|---|---|---|
| Q1 | Home for evidence obligations | Settled: List 1 §5.5 |
| Q2 | Home for a federation's own rules | Settled: List 1 §5.6 |
| Q3 | Several stages per requirement | Settled: List 2 §2, §3 |
| Q4 | Who says how an actor is identified | Settled: List 1 §5.5, with `identification_within_boundary` in List 2 |
| Q5 | Four homes for a computation limit | Settled: List 1 §5.4 |
| Q6 | One realization binding for both roads | Settled: List 1 §5.5 |
| Q7 | A category for grants | Settled: List 1 §2. Standard (S1) |
| Q8 | Guard or grant condition | Settled: List 2 §4 and List 4 §2. The owner approved the split |
| Q9 | Commit and write order | Settled: storage is the home, List 1 §5.4. List 4 §4 states the guarantee |
| Q10 | Who sets attempts, and who makes a repeat safe | Settled: List 1 §5.4 gives the homes. List 4 §7, §8 and §10 state the guarantee |
| Q11 | A platform profile holds eight decisions | Settled: List 3 §7 names what meets each choice |
| Q12 | Which call forms a profile admits | Settled: List 1 §5.1. Rebaseline |

## 5. Questions the model raised

| Source | Question | Disposition |
|---|---|---|
| List 1 | Can an authority sit above one it did not constitute? | Settled: no case needs it. Power over another member comes from a duty it accepted, List 1 §5.6 |
| List 1 | Does a link type hold up? | Settled: yes. The health care case uses two |
| List 1 | Can the vocabulary express every duty of a member that leaves? | Settled: yes. The manifest records five answers, List 1 §5.6 and List 3 §9 |
| List 2 | How far can a machine compare duties? | Settled: List 3 §8.3. A duty has seven parts, and each action has an opposite |
| List 2 | Which proofs come first? | Settled: List 2 §3.1. Uniqueness has its proof, and `protected_input_hidden` comes next |
| List 2 §3.1 | Who reviews a comparison rule that has no proof yet? | Settled: List 5 §7.4. A reviewer the constitution names, who did not write the design |
| List 3 | Who signs an owner's replacement when the domain is in no federation? | Settled: the authority that constituted the domain, List 3 §9. The owner approved it |
| List 3 | May two federations bind one member to opposed duties? | Settled: List 3 §8.3. The member's own construction compares the duties of both |
| List 4 §7 | Who answers for an outside change that never settles? | Settled: the domain owner's office. The owner approved it |
| List 4 §8.2 | Does every request expire? | Settled: yes. The owner approved it. The profile sets the longest time |
| List 4 | When may a chain of runs go round in a circle? | Settled: List 4 §6.6. Each turn passes through a deadline or a person. The owner approved it |
| List 4 | Can one run make two outside changes? | Settled: yes, List 4 §7. Each outcome names the changes that stand |
| List 2 | Can a machine judge `one_meaning`? | Settled in part: a machine finds the duplicate, and a person judges it |
| List 5 | Can one order rank every method of identification? | Settled: no. A method states the facts it proves, List 5 §3.2 |
| List 5 | Can members agree on classes of data? | Settled: yes, List 3 §8.3. One field may fall under several |
| List 5 | How can a federation join reports without linking a person? | Settled: List 5 §6.4. The domain that asked joins them, and a member answers only "settled". The owner approved it |
| List 5 | Who acts for a person who cannot? | Settled: List 5 §3.1. A record names the representative, and an emergency needs none |
| List 5 §4.2 | May the operator stop a workflow at once, outside a release? | Settled: yes. The stop only narrows, and it leaves a record. The owner approved it |
| Health care case | May several members answer one service contract? | Settled: yes, List 1 §5.3. The owner approved it |
| List 4 | Does a trigger that finds its record in a final state need an answer? | Settled: yes, List 4 §6.2. The owner approved it |
| List 5 | Does a separation by subject cover the people a principal represents? | Settled: yes, List 5 §3.4. The owner approved it |
| Missing homes | What happens to a forgotten user's wallets? | Settled: they close, and their records lose the link to the person. The owner approved it. Rebaseline (R21) |
| Missing homes | Must a forgotten person be forgotten in every member, and who checks? | Settled: yes. The domain the person asked joins the answers, List 5 §6.4. The owner approved it. It becomes the first federation duty (R22) |

## 6. Where the design and the standard part ways

**The standard follows RI-2.** The owner ruled that the standard's new changes wait until RI-2 implements
the model, so the standard changes once. The proposal names each planned change.

| # | Difference | Disposition |
|---|---|---|
| S1 | List 1 adds a **binding category**. The standard closes its categories at six (`2b` §3), and a new one needs a revision | Standard: Change 20, planned |
| S2 | List 1 lets a grant confer permission to start, from a binding declaration. GO-8 bars operational elements from being a source of authority, and the standard does not define a grant | Standard: Change 21, planned |
| S3 | An event may start a run along a declared path (EX-11) | Standard: Change 19, drafted |
| S4 | 49 of the 122 rules in List 2 carry no requirement of the standard | Standard: Change 22, planned. Changes 14 to 18 already cover some |
| S5 | The standard has parts RI-2 does not restate: `1a`, `7a` and `7b` | Aside. They define the subject and the conformance method, and state no rule on a specification |

The rules S4 counts are: `typed_value`, `whole_aggregate`, `one_meaning`, `behavior_within_policy`,
`one_workflow_per_capability`, `one_subdomain`, `one_owner_per_transition`, `state_operations_only`,
`erasable_fields`, `invariants_hold`, `resolved_step`, `check_has_rules`, `inputs_serve_decision`,
`named_key`, `declared_reads`, `retry_once`, `safe_outside_effect`, `path_has_grant`,
`event_after_commit`, `lasting_event_fields`, `coherent_wait`, `interaction_decides_nothing`,
`grant_within_policy`, `identification_within_boundary`, `roles_kept_apart`,
`one_effective_realization`, `stated_fitness`, `claim_can_be_settled`, `protected_input_hidden`,
`pinned_members`, `accepted_membership`, `duties_hold_together`, `duty_discharged`,
`proof_premises_hold`, `complete_release`, `compatible_change`, `governed_exit`, `fresh_copy`,
`outside_change_accounted`, `no_lost_arrival`, `circles_pause`, `delivery_settles`, `order_per_record`,
`acknowledged_is_durable`, `known_well_enough`, `acts_kept_apart`, `consent_checked`,
`disclosed_by_rule` and `stop_only_narrows`.

## 7. Open design questions in the roadmap

| Question | Disposition |
|---|---|
| How a run that changed the outside world retries after a refused commit | Settled: List 4 §7. The effect note belongs to the request, so a new attempt finds the receipt |
| What a caller receives for a queued run | Settled: List 4 §8.1. An acknowledgement, and the outcome when the caller repeats the request |
| A join over two steps in either order | Settled: List 4 §6.3. The lifecycle names both orders |
| Whether a reference into another domain is checked | Settled: List 3 §8.1. The owner publishes the identifier's type, and nobody follows the reference |
| Where a projection's freshness bound lives | Settled: List 3 §8.2. On the record type, and a workflow may demand fresher |
| Consent, and its limits | Settled: List 5 §4.1. Consent is a record, and the constitution gives it force. The consent domain comes later |
| Confidentiality per record type | Settled: List 5 §7. The record type marks its protected fields, and only a disclosure opens one. The mechanism comes later |
| No rule stops a person acting on their own record | Settled: List 5 §3.4. The constitution must say yes or no for each such grant |
| How a domain owner is replaced | Settled: List 3 §9 |
| Whether a registry becomes a store class | Aside. It is a storage choice, for design 3b |
| Where a system declares its subsystems | Aside. Subsystems are a stakeholder view, for design 2b |
| Runtime scaling | Aside. The owner closed it as outside the research |

## 8. What the model asks of RI-2

R1 to R8 come from lists 4 and 5, R9 to R20 from testing the design on paper, and R21 and R22 from the
owner's decisions. R23 to R37 come from design 1a §16 and the analysis behind it.
`../REBASELINE_PLAN.md` defines the steps, and says how RI-2 proves each change.

| # | RI-2 today | Change | Step |
|---|---|---|---|
| R1 | All 15 domain actors say `declared_name`, and the boundary says `declared_by_caller`. The web interface already proves an address by a mailed link. 51 grants admit a caller, and none names a fact it needs | Each identification states its real method, the facts that method proves, its duration and what it trusts. Each grant names the facts it needs | 5.2 |
| R2 | A person with two addresses is two principals, so `apart_from` can be passed | State it in the identification. Use a separation by earlier step where it matters | 5.2 |
| R3 | No declaration says whether a role holder may act on their own record. That matters in 7 workflows today: 3 in the shop and 4 in the wallet. KYC joins them once the contact's type says which field names the person | A ledger question, and record separations in the constitution | 5.2 |
| R4 | A record type marks erasable fields and no protected ones. Protecting the contact's six erasable fields takes seven disclosures | A class and a mark on each protected field, and disclosures in the constitution | 5.4 for the marks, later for the mechanism |
| R5 | No law asks what happens to a trigger that comes too early | One check over each ingress and lifecycle | 5.3 |
| R6 | A request identity never expires | A longest time in the profile, and a refusal after it | 5.3 |
| R7 | A side effect keeps one key across attempts only when an event or a request identity starts the run. A command without an identity gets a new key each time, so a refused commit could repeat its outside change. No workflow today both changes the outside world and keeps records | Give every request an identity, take the key from it, and declare the outcome for a change that no longer fits | 5.3 |
| R8 | The operator has no way to stop one workflow | A stop, with its record | Later |
| R9 | 12 command grants admit a member, and 5 of them contradict their own reason | The member starts the workflow by service request | 5.2 |
| R10 | All 9 paths that wait for a state leave some state without an answer. Each can find its record in a final state, and 5 can also find the contact in `notice_failed` after the deadline | For each such state, take the late fact, or say why it no longer matters | 5.3 |
| R11 | All 44 command conditions repeat the admitted actors | Drop them | 5.2 |
| R12 | 3 platform bindings give no basis of fitness, 2 outside systems do not say what their answers are trusted for, and the condition evaluator has no binding | Bind the evaluator. Record a check or a trust decision for each | 5.1 |
| R13 | `web_fun`'s log step is unsafe to repeat, and no outcome says so | An uncertain outcome | 5.3 |
| R14 | The ledger's C11-2 says "no schema changes allowed". Design 3b and the runtime allow safe ones, and three releases made some. `web_shop` release 1 made unsafe ones with no migration | Correct the answer, and let construction judge `compatible_change` | 5.5 |
| R15 | Five execution records hold `restored`, which no rule lists | List the field, or stop writing it | 5.5 |
| R16 | A record holds its unique value in every state, so only a delete or a new value frees it. The shop therefore deletes a cancelled order to free its unit. The uniqueness proof assumes that a final state frees the value, so it does not describe RI-2's store | Free it when the record leaves the states that hold it | 2 |
| R17 | `refused_email_already_registered` tells a stranger that an address is registered | Decide the disclosure, or give one answer for both cases | 5.4 |
| R18 | The environment profile lists the profiles it serves, which repeats what each profile says | Drop the list | 5.1 |
| R19 | The first proof and its models sit in `doc/model/proofs/`, a working folder. The proof leaves out deletes, and RI-2's store has them | Add deletes. Then give it a lasting home beside the checks that rely on the proof, with the proof checker pinned | 2 |
| R20 | Each workflow has its own delivery cursor, so a request to forget a person can run before a delayed request to enroll them. `web_wallet` then keeps a user for a forgotten person. `web_contacts` hears of the enrollment and does nothing, because its path waits for `kyc_accepted` alone. This comes from reading the code, and no test has run it | The late confirmation leads to a second request to forget, or enrollment refuses a person already forgotten | 2 |
| R21 | `web_wallet` deletes a forgotten user and leaves their wallets open. A wallet has no closed state, and the user's reference to the person cannot be erased | A closed state, a workflow in the wallet subdomain that closes the wallets once the user is forgotten, and an erasable reference | 2 |
| R22 | `web_contacts` asks only `web_wallet` to forget a person. `web_shop` keeps its customer record, and the `web` federation states no duty to forget | A federation constitution that states the duty, and a request to every member | 2 |
| R23 | The workflow kind contract describes a workflow as an order of capability contracts, and 30 of the 44 workflows have none | Name the three forms a step may take. Each transform and side effect realizes exactly one component contract | 5.1 |
| R24 | Each side effect says whether it observes or changes the outside world | Check that recovery reads it, and plant a defect that proves it | 5.3 |
| R25 | The census gives each requirement one home | It records every check of a requirement, each with its stage. The measures list each model rule with what proves it | 5.5 |
| R26 | Construction checks that a domain narrows its platform | It also checks that a domain's rules leave the platform's declarations unchanged | 5.5 |
| R27 | The kind vocabulary holds six categories, and no levels, relations or aggregates | Bring it and each kind contract in line with list 1, the binding category included | 5.1 |
| R28 | Kind names and codes follow the old terms, such as `capability_contract` for a component contract | Rename them as list 1's appendix maps them. Eight codes change, such as `PBEV` to `PBED`, and the pure door joins the door | 5.1 |
| R29 | No kind describes an outside system, an identification, an evidence obligation, a federation's constitution or a record that a run produces | Add each one, as list 1 defines it. The federation's constitution comes first, with R22 | 5.1 |
| R30 | Authority, runtime binding and constitution each have one kind contract per road | Each pair shares one kind contract, and both codes stay. The platform's bindings state their basis first (R12) | 5.1 |
| R31 | 145 rows of the platform constitutions say `pending` | Each one gets a condition, a proof or a current reason to wait | 5.1 |
| R32 | No row names the condition `placement_role_outside_environment` | Give it a row, and let the census refuse a condition that no row names | 5.1 |
| R33 | No row says where the model runs ahead of the standard | Mark EX-11 `revised_in_v2`, with Change 19 as its reason. Give each rule that restates no requirement a row marked `added_in_v2`, with Change 20, 21 or 22 | 5.1 |
| R34 | Designs 1a to 4d, `.github/ARCHITECTURE.md` and `CLAUDE.md` use the old names | Bring them in line with design 1c and list 1, in one pass | 5.5 |
| R35 | The runtime records the same facts for every run | It records what each evidence obligation asks for | Later |
| R36 | Only `local_unsigned` seals domain releases | Test on `signed_federated` that a domain only narrows its platform | Later |
| R37 | No member uses a link type | Add a member that needs one | Later |

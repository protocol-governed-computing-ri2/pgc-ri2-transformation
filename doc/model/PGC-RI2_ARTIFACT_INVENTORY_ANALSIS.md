# PGC RI-2 artifact inventory and dimensional analysis

**Research note · 24 December 2026 · RI-2 local_unsigned.0**
A**uthor · Codex Coding Agent**

**Recommendation.** Adopt the 45 admitted kinds as the coordinates of a versioned RI-2 inventory. Test the stronger hypothesis that they form a canonical basis for a specified class of governed systems. The inventory establishes the first claim. The second requires a definition of what a model must preserve, evidence of independent responsibilities and an argument that the vocabulary covers the class.

The [mathematical model](../design/0!_pgc_mathematical_model_wip.md) supplies the tests. RI-2 supplies observations and possible counterexamples. This note proposes no change to Atom membership, ownership, the vocabulary or the standard.

## 1. How much of system scope is determined?

The [design foundation](../design/1a_design_model_and_foundation.md) already answers part of the question. Sections 2.4, 5, 8.2 and 9 distinguish purpose, assigned responsibility, coverage and closure. [Design 2a](../design/2a_design_systems_subsystems_and_federations.md) distinguishes the stakeholder system from the federation that composes peer domains.

| Question | Who or what determines the answer? |
|---|---|
| Which outcomes belong to the business system? | Stakeholders specify the purpose, required capabilities, exclusions and external obligations. Several boundaries can be defensible. |
| Which domains and releases participate in a given federation version? | Its admitted manifest fixes the member references. Resolving them is reproducible. |
| Does the design cover its declared obligations? | Check the declared requirements against behavior, policy, owners, interactions, transactions and references. A missing requirement cannot be recovered from a successful coverage check. |
| Which kinds may a release use? | Its profile points to a closed vocabulary and kind contracts. |
| Which systems must the PGC vocabulary be able to express? | This is a separate research commitment. The selected seals alone cannot define that population without circularity. |

For a declared business scope $v$, the foundation requires $Q_v \subseteq B_v \subseteq P_v$, where $Q_v$ is required capability, $B_v$ specified capability and $P_v$ permission. Child responsibilities must cover the parent’s specified behavior, with unique ownership of each atomic decision. A repeatable check of those relations starts **after someone has specified the obligations**.

### A boundary experiment using the same store

The Inspector’s *All Systems* view selects releases independently. The `web.4` manifest pins Contacts, Mail Client, Shop and Wallet. Their pins match the selected releases below. Fun is also in the store and is outside that federation.

| Selection, including the common platform | Distinct artifacts | Workflows | Kinds used | Domain transforms | Domain runtime bindings |
|---|---:|---:|---:|---:|---:|
| All Systems, latest complete | 424 | 44 | 43 | 1 | 7 |
| web.4 manifest and its four members | 407 | 43 | 42 | 0 | 5 |
| Difference contributed by Fun | 17 | 1 | 1 | 1 | 2 |

The second row follows by removing Fun’s 17 unique artifacts. Its single workflow supplies the only `DBCT` in the population. A review confined to the federation could mistakenly conclude that domain transforms have no use. **The boundary changes the observed support of the inventory while the admitted vocabulary stays at 45.**

## 2. What does 45 measure?

Let $K$ be the vocabulary admitted by a particular profile and release. For a selected population $S$, let $I_k(S)$ be the set of distinct artifact versions of kind $k$. The Inspector’s count projection is

$$
x(S) = (|I_k(S)|)_{k\in K} \in \mathbb{N}_0^{45},
\qquad K_u(S)=\{k\in K : x_k(S)>0\}.
$$

For All Systems, $|K|=45$, $|K_u|=43$ and $\sum_k x_k=424$. A zero is a meaningful observation. The two uninstantiated kinds retain their coordinates.

There are three different quantities to measure.

1. **Inventory width.** There are 45 named count coordinates. This is fixed by the selected vocabulary.
2. **Freedom of the counts.** If the five one-per-workflow populations in §4 must always agree, their counts obey four independent equalities. Within that class, the count vectors lie in a linear subspace of dimension at most 41, even before other constraints. This conditional bound concerns counts only.
3. **Architectural dimensionality.** Section 5.1 of the mathematical model asks whether the underlying concerns can be specified, governed and varied independently in the ambient model. Equal counts can coexist with independent decisions. A single kind can also encode several decisions.

For example, replace one admitted command grant with a narrower grant while keeping its workflow, ingress and egress unchanged. Every kind count can stay fixed while the set of permitted invocations changes. Any model intended to preserve authority must distinguish these systems.

A richer candidate assigns a **set of declarations** to each coordinate, retaining identities, versions and typed references. Its admissibility rules constrain how those declarations compose. This gives a useful 45-part representation. It still takes a separate argument to show that the partition is fundamental. A record with 45 fields can also be packaged as one object. Counting containers cannot settle the question.

## 3. Inventory and method

The analysis used the Inspector’s accepted store, operator standing and declared reads in a temporary working copy. It selected the highest complete visible release per system and the latest visible manifest. It resolved each claimed profile’s vocabulary, enumerated identities by kind, read declarations and used accepted artifact digests to count shared versions once. The resulting 424 versions also had 424 distinct identities. These are declarations, independent of run frequency or execution success.

| Selected seal | Seal digest prefix | Artifact occurrences | Unique contribution |
|---|---|---:|---:|
| local_unsigned.0:binding | `13881d98184c` | 118 | 118 |
| web_contacts.5@local_unsigned.0:binding | `fc6ab6368aa6` | 224 | 106 |
| web_fun.1@local_unsigned.0:binding | `da5d75cb40ed` | 135 | 17 |
| web_mail_client.2@local_unsigned.0:binding | `f027e199d8ef` | 170 | 52 |
| web_shop.2@local_unsigned.0:binding | `8aff00f9abc9` | 191 | 73 |
| web_wallet.1@local_unsigned.0:binding | `23432539f0aa` | 174 | 56 |
| web.4@local_unsigned.0:manifest | `abd15de6b3cd` | 120 | 2 |
| **Total** | | **1,132** | **424** |

The six additional appearances of the 118-artifact platform baseline account for all 708 repeated occurrences. For reproduction, select the seals in Appendix A. A later refresh of *Latest complete* may select different releases. The Inspector’s rule and artifact pages expose the declarations behind the counts.

### Declared placement of distinct artifacts

| Scope | Policy | Behavior | Binding | Total |
|---|---:|---:|---:|---:|
| Platform | 83 | 31 | 4 | 118 |
| Domain | 28 | 225 | 51 | 304 |
| Federation | 2 | 0 | 0 | 2 |
| **Total** | **113** | **256** | **55** | **424** |

The platform’s 83 policy artifacts include 45 kind contracts. The domain’s 225 behavior artifacts include 176 workflow, ingress, egress and event declarations. These population differences partly reflect how the standard packages definitions. They do not measure the relative importance of policy and behavior.

### All 45 coordinates

The first column follows declared placement. Each entry gives a code and its distinct artifact count.

| Placement | Code × count |
|---|---|
| Platform policy | PPNP × 1, PPEP × 1, PPKV × 1, PPKC × 45, PPEC × 1, PPAD × 1, PPPJ × 6, PPAU × 4, PPCN × 23 |
| Platform behavior | PBPL × 1, PBSC × 1, PBST × 1, PBRC × 1, PBCT × 0, PBCS × 3, PBSW × 8, PBEF × 1, PBDL × 1, PBRO × 9, PBAC × 1, PBEV × 1, PBBG × 1, PBLS × 1, PBUP × 1 |
| Platform binding | PEIB × 1, PERB × 3 |
| Domain policy | DPNP × 5, DPCN × 5, DPAU × 5, DPSD × 6, DPOT × 7, DPLT × 0 |
| Domain behavior | DBAC × 15, DBWF × 44, DBCC × 20, DBCT × 1, DBCS × 6, DBEV × 44, DBSC × 7, DBTI × 44, DBTE × 44 |
| Domain binding | DERB × 7, DESB × 44 |
| Federation policy | FPNP × 1, FPMF × 1 |

The two zeros, `PBCT` and `DPLT`, identify gaps in example coverage. Seek a platform computation and a domain relationship that require these kinds before considering retirement.

## 4. Atom structure and realization

| Domain | WF | CC | CT | CS | Runtime bindings | Security bindings | Grants |
|---|---:|---:|---:|---:|---:|---:|---:|
| Contacts | 18 | 2 | 0 | 0 | 0 | 18 | 29 |
| Fun | 1 | 3 | 1 | 1 | 2 | 1 | 1 |
| Mail Client | 5 | 9 | 0 | 5 | 5 | 5 | 7 |
| Shop | 12 | 2 | 0 | 0 | 0 | 12 | 15 |
| Wallet | 8 | 4 | 0 | 0 | 0 | 8 | 13 |
| **Total** | **44** | **20** | **1** | **6** | **7** | **44** | **65** |

**Fixed associations.** Reference checks found exactly one `DBTI`, `DBTE`, `DBEV` and `DESB` per `DBWF`. These five populations account for 220 artifacts, or 51.9% of the inventory. The workflow owns the business decision. The subdomain owns record types. Security binding remains outside Atom membership. A shared cardinality supplies no reason to merge their responsibilities.

**Variable behavior.** Of 44 workflows, 29 declare one step, nine declare two and six declare three. The 65 steps comprise 44 state calls, 20 contract calls and one service request in `SEND_NOTICE`. The state calls comprise 17 reads, 13 updates, ten creates and four deletes. These are static call sites.

| Workflow step composition | Workflows |
|---|---:|
| State calls only | 30 |
| Contract and state calls | 8 |
| Contract calls only | 5 |
| Contract calls and a service request | 1 |

**Two discrepancies to reconcile.** [Design 3a §§2–3](../design/3a_design_atomic_workflows.md) specifies at least one component contract per atomic workflow and describes two step forms. Thirty workflows have no explicit `DBCC` step. The sample also contains an `ask` step. Conversely, [Design 2a §2](../design/2a_design_systems_subsystems_and_federations.md) says every atomic workflow calls a state workflow, while six lack a direct state call. Trace direct, generated and delegated calls separately before deciding whether the discrepancy lies in terminology, projection, generation or conformance. Preserve the stated cardinalities during that review.

**Realization.** Each of the 20 contracts occurs in one workflow step. Thirteen declare a `check` block and have no explicit domain transform or side effect. The other seven comprise three writes, two reads, one change and one form. They resolve through one `DBCT` and six `DBCS` declarations. Each operational declaration has one `DERB`. The platform separately declares three `PBCS` and three `PERB`.

The next test is to locate the evaluator and governing authority for each check contract. Determine whether the same abstract realization relation covers declarative evaluation and separately bound components. Also test whether an external read and a mutation require distinct effect classifications within `DBCS`.

## 5. Security and workflow composition

| Trigger | Ingress paths | Grants |
|---|---:|---:|
| Command | 44 | 44 |
| Service request | 7 | 7 |
| Reply | 7 | 7 |
| Event | 5 | 5 |
| Deadline | 2 | 2 |
| **Total** | **65** | **65** |

Counts agree by trigger type within each workflow. Twenty-eight workflows have one path and sixteen have several. `FAIL_NOTICE` has a command, three replies and a deadline. A complete authorization test must also match the exact source, contract, outcome, actor and conditions as applicable. Equal totals cannot establish that match. The equality between 65 steps and 65 grants is incidental.

Compare the manual alternative in `EXPIRE_ORDER` with the command grant in `COMPLETE_REGISTRATION`, whose rationale describes completion by a notice reply. Determine whether a direct command is independently intended, represents an adapter for the mediated interaction, or should be unreachable. This is a question for policy and execution evidence.

Two compositions test the proposed Binding Model.

- **Fan-out.** Wallet’s `USER_ENROLLED` is a candidate trigger for `OPEN_BTC_WALLET`, `OPEN_ETH_WALLET` and `OPEN_USD_WALLET`.
- **Convergence.** Shop’s `ORDER_PAID` and `ORDER_PICKED` each reach a declared path into `SHIP_ORDER`. Both paths test the order’s state. Establishing exactly-once shipment requires additional execution evidence.

An event contract alone does not determine which receivers may start. The receiver’s paths, input mappings, guards and grants supply additional information. Retention and evidence obligations require their own checks. A useful separation-of-concerns experiment varies one receiver’s grant while holding the event definition and retention requirement fixed.

## 6. When would the vocabulary be canonical?

Define a target class $\mathcal C$ independently of the codes. A useful first candidate is systems with explicit business responsibilities, governed state changes, independently authorized interactions and verifiable execution obligations. Specify permitted environmental assumptions and external effects. Include refusals, failures and recovery in the required observations. A definition such as “all systems expressible by RI-2” would make the completeness test circular.

Let $L(K)$ be the well-formed models using the kinds, their declaration languages and composition laws. Let $\simeq_O$ mean agreement on the observations $O$ the architecture must preserve, including ownership, authority, allowed and forbidden behavior, causal effects and evidence. The proposed **expressive completeness** claim is

$$
\forall S\in\mathcal C\quad\exists M\in L(K):\quad
\llbracket M\rrbracket \simeq_O S.
$$

Business decisions hidden in an opaque component, free text or an ungoverned extension cannot count as successful encodings when those decisions belong to $O$.

| Test | Required demonstration | Status in this inventory |
|---|---|---|
| Vocabulary closure | Every admitted artifact uses a registered kind and the intended contract. | 45 registered kinds, 45 kind contracts and 43 kinds exercised. Counts alone cannot validate every contract. |
| Scope closure | Every required capability has an owner and every dependency resolves within its declared boundary. | Selected seals and manifest members identified. Stakeholder requirements need independent review. |
| Closure under composition | For each allowed composition of compatible models, represent the result using the same vocabulary while preserving cross-boundary obligations. | Fan-out, convergence and a federation provide examples. |
| Separation of concerns | Give each candidate concern an independent specification and a governed variation that cannot be derived from the others. | Grant variation and realization substitution are initial tests. |
| Expressive completeness | Supply a general construction for the target class, or identify a required system the language cannot express. | Open. |
| Irredundancy and minimality | For each kind, test elimination under fixed encoding rules. Compare alternative decompositions as well. | Open. A vocabulary can be irredundant under deletion yet admit a smaller redesign. |
| Canonical form | State the allowed equivalences and show how equivalent representations reduce to the same form up to those equivalences. | Open. Several equally small decompositions may exist. |

A standards body can designate a canonical interchange vocabulary by convention. A claim of **unique architectural dimensionality** needs the stronger tests above. Even separation of concerns and expressive completeness together leave room for alternative encodings.

### Is 45 at least a subset of a future canonical set?

Only if the future set retains all 45 distinctions individually. One present kind might split into several concerns. Several scope-specific kinds might map to one parameterized concern. A new kind might be required. A change in a composition rule might close a gap without changing any kind. Maintain a many-to-many correspondence between kinds and proposed concerns until those tests establish a tighter relationship.

### Recommended next experiments

1. **Reconcile the Atom counts.** Trace one state-only workflow, one component-only workflow and `SEND_NOTICE` from design through construction and execution. Identify which obligations are direct, delegated or absent.
2. **Test the boundary.** Repeat the census with the four pinned domains, then add Fun. Record exactly which capabilities, kinds and obligations enter with it.
3. **Test independent variation.** Change one receiver grant, replace one component, then change one evidence obligation in separate candidate models. State what must remain invariant in each experiment.
4. **Challenge coverage.** Exercise `PBCT` and `DPLT`. Then use the independent health-care scenario in Design 2a to test provider withdrawal, long-lived records and revocable consent. Record the first obligation that cannot be expressed without an undocumented convention.
5. **Compare encodings.** Test a shared runtime-binding definition with explicit scope against `PERB` and `DERB`. Require a reversible mapping of authority, placement, validation, evidence and change ownership before proposing consolidation.

Until those tests are resolved, report **45 inventory coordinates, 43 occupied coordinates and an undetermined number of independent architectural concerns**. The scope of a particular admitted composition can be precise while the scope of the general theory remains an explicit research choice.

## Appendix A. Reproduction keys

The source inventory used the [Snapshot Inspector](../../pgc-ri2-snapshot/crates/inspector/src/web/explorer/systems.rs) at snapshot repository revision `8d41877`. The design comparison uses transformation revision `f02bc74`. Match each full identity against the accepted root. A matching release label alone is insufficient.

| Seal | Full identity |
|---|---|
| local_unsigned.0:binding | `13881d98184ca317704b26a827fc0dfafb69a9311c687a83801c20c31da07add` |
| web_contacts.5@local_unsigned.0:binding | `fc6ab6368aa662681768fca7f74d4943e5dc8b45a26d53f27035f176e4991f03` |
| web_fun.1@local_unsigned.0:binding | `da5d75cb40edf7d5a40efb22c9342ee6ccaa7aab5066f0f05692909a494920ab` |
| web_mail_client.2@local_unsigned.0:binding | `f027e199d8eff3e081efa527a882c4099ae517863dbb5eb4aa09e51051823ba7` |
| web_shop.2@local_unsigned.0:binding | `8aff00f9abc9fb721dadfbdec5d21c82e334af09fbc2fa21bead5925738e9184` |
| web_wallet.1@local_unsigned.0:binding | `23432539f0aa4e6b71e962ea0110a3e5f2a0f089914b947dd9e16a2984db0f33` |
| web.4@local_unsigned.0:manifest | `abd15de6b3cdb06e6e3a210b730dbe1201afc6238e1b59eccbb3816bc4368e78` |

## Appendix B. Investigative lead — Does the system modeling universe have a fixed dimensionality?

**Working hypothesis.** Take the 45 RI-2 kinds as a candidate architectural basis. Ask whether every system in a stated class can be expressed through independently governable values on those coordinates, with its obligations preserved under composition. Leave the number of architectural dimensions open to revision.

The most useful clue is the difference between **having a dimension available and exercising it**. The Web federation occupies 42 kinds. Adding Fun exercises a 43rd. Both selections admit 45. A system boundary can change the occupied coordinates while the underlying vocabulary remains fixed.

This observation suggests three questions at different scales.

| Scale | What fixes the boundary? | What can we determine? |
|---|---|---|
| A particular system | Declared purpose, required outcomes, owners and external commitments | Whether the proposed decomposition covers those obligations |
| An admitted composition | A profile, sealed releases, manifest and declared dependencies | Which declarations apply and which coordinates are occupied |
| The system modeling universe | An independently stated class of systems and the distinctions PGC promises to preserve | Whether a common basis suffices across that class |

The first two boundaries can be checked against declarations. The third is a choice about the reach of the theory. Make that choice explicit enough that two reviewers can decide whether a proposed counterexample belongs in the study. If they disagree, record the missing scope criterion before changing the vocabulary.

### B.1 Define what counts as one dimension

A possible counting rule is **one dimension per independently specifiable architectural decision whose loss changes a required observation**. Count the decision type once across repeated instances. Treat differences in scope as parameters when the same rule governs them. Split them when a shared rule would erase a required distinction in authority, ownership or change control.

For example, a receiver can have authority to act on an event while the event payload has no retention obligation. Conversely, an audit obligation can survive withdrawal of the receiver’s grant. Construct both cases under policies that allow them. If they require separate decisions, a single event declaration could carry evidence for more than one dimension. Conversely, platform and domain runtime bindings might instantiate one common decision type. Both directions matter when evaluating 45.

Before counting, fix the permitted coordinate types, the rules for grouping decisions and the observations that a translation must preserve. Otherwise a designer can pack the entire system into one structured value or count every field separately.

### B.2 Independent ways to investigate dimensionality

| Method | Experiment | What the result establishes |
|---|---|---|
| Derive concerns from obligations | Give reviewers the same business cases without RI-2 codes. Ask who owns each decision, what can change, who authorizes it and what must be provable. Compare the resulting concerns with the vocabulary. | A concern without a natural representation challenges coverage. Disagreement about granularity exposes an ambiguous counting rule. |
| Vary one decision at a time | Hold a workflow and its event fixed. Change the receiving grant, the realization and the evidence requirement separately. Record which other declarations must change and why. | A valid pair of models that differ on one decision witnesses independent variation. A failed attempt may reflect a profile restriction or implementation coupling. |
| Test functional dependencies | Propose a rule deriving one coordinate from the rest. Seek two admissible models that agree on the proposed inputs but require different outputs. | A single such pair refutes the derivation. Matching values throughout one store provide a conjecture only. |
| Measure variation across releases | Form a matrix with one inventory vector per release. Subtract a common baseline and compute the rank of the differences. Repeat within comparable profiles and across domains. | Rank measures observed directions of linear count variation. It misses changes in meaning that leave counts fixed. |
| Remove or combine kinds | Remove a proposed coordinate or merge two kinds. Translate the original examples into the reduced language and back. Compare authority, ownership, allowed histories, refusals and evidence. | A successful round trip supports reduction for the tested cases. A lost distinction identifies a concrete obligation the proposed encoding cannot preserve. |
| Test closure under composition | Model two independently complete domains, then compose them with delegation, revocation, retries and partial failure. Trace every new obligation to a declaration or composition rule. | An obligation that cannot be represented challenges closure. Determine whether a relation, a rule or a genuinely new concern is missing. |
| Test unfamiliar systems | Set aside a workload before deriving the basis. Apply the frozen vocabulary to it, then repeat with a wider class, such as providers leaving a federation while patient records must remain available. | A counterexample can narrow the claimed universe or motivate an extension. Repeated success increases confidence within the tested scope. |

### B.3 Two experiments the inventory already makes possible

**How many directions did adding Fun reveal?** Let $x_W$ describe the pinned Web federation with its platform, and let $x_A$ describe All Systems. The difference $x_A-x_W$ adds 17 artifacts and activates one previously unused kind. A matrix containing just that one nonzero difference has rank one. Several counts move together because we added an entire domain in one operation. We cannot infer that Fun introduced exactly one architectural concern.

**Can identical inventories describe different systems?** Keep the receiving workflow, event, path and number of grants fixed. In a second candidate release, narrow the grant so that one formerly admitted initiating context is refused. If both releases satisfy their governing policy, the difference in inventory vectors is zero while the authorization decision differs. This would show precisely which information a count-based analysis loses. It is a proposed comparison, pending construction and execution evidence.

Together these experiments explain why a dimensionality study needs both population data and controlled changes in meaning.

### B.4 A reproducible decision procedure

For a finite study, build a table of **pairs of systems that the model must distinguish**. Give each candidate concern a column. Mark a column when its value distinguishes the pair. For example, compare two otherwise identical systems that differ in whether one receiver may act, then another pair that differs in whether the event must be retained.

Find the smallest set of columns that distinguishes every required pair. This is a minimum set cover problem over the pairs, conditional on the chosen candidate columns. Keep all equally small solutions. A column that appears in every minimum solution is indispensable to those minimum solutions for this study. Different solutions with the same size show why a unique count need not give a unique vocabulary.

Then apply the harder tests from §6. Can the selected concerns reconstruct every required model, preserve independent governance and remain closed under the allowed compositions? A set of columns can distinguish every example by accident, even through a release identifier. Exclude such identifiers as candidate concerns and repeat on unseen examples.

For each study, publish the scope, observation rules, candidate concerns, examples, counterexamples and surviving alternatives. Report one of three conclusions.

- **Fixed basis within a stated class.** Give a construction covering that class, a minimality argument under the counting rule and a normalization rule if canonicality is claimed.
- **Common core with extensions.** Identify the shared concerns and the additional commitments that require each extension. State which extensions compose safely.
- **Open dimensionality.** Retain the versioned inventory and publish the unresolved distinctions. A larger workload alone does not justify adding a dimension.

The immediate research question is whether the same independent decisions explain both the 42-kind federation and the 43-kind store, and whether those decisions survive a change of application domain. RI-2 gives us a precise starting vocabulary and a way to challenge it.

## Appendix C. Original Inspector analysis from the chat

**User**

What can you glean from any data analysis you could do with info from inspector?

**Assistant**

~~~~markdown
I actually ran an analysis against the current snapshot store using the Inspector's declared read mechanisms. There are some particularly interesting findings for our evolving mathematical model.

**My principal observation is that RI-2 is exhibiting considerably more architectural regularity than the 45 Kind Codes might initially suggest.** There are also a few areas where that regularity deserves closer examination.

# 1. Architectural census

I analyzed the latest complete release of each available system.

| System | Release | Distinct artifacts contributed |
|---|---:|---:|
| Platform | local_unsigned.0 | 118 |
| Contacts | 5 | 106 |
| Fun | 1 | 17 |
| Mail Client | 2 | 52 |
| Shop | 2 | 73 |
| Wallet | 1 | 56 |
| Federation | web.4 | 2 |
| **Total** | | **424** |

Across these seven seals, there are 1,132 artifact occurrences, representing **424 distinct artifact versions** after deduplication.

The 708 repeated occurrences are explained by the shared platform baseline.

| Architectural measure | Count |
|---|---:|
| Admitted Kind Codes | 45 |
| Instantiated Kind Codes | 43 |
| Domain Atoms | 44 |
| Platform State Workflows | 8 |
| Subdomains | 6 |
| Domain actors | 15 |
| Object types | 7 |
| Capability contracts | 20 |
| Security bindings | 44 |
| Domain runtime bindings | 7 |
| Platform runtime bindings | 3 |

# 2. Distribution across the three architectural models

This is particularly relevant to our mathematical paper.

| Scope | Policy | Behavior | Binding | Total |
|---|---:|---:|---:|---:|
| Platform | 83 | 31 | 4 | 118 |
| Domain | 28 | 225 | 51 | 304 |
| Federation | 2 | — | — | 2 |
| **Total** | **113** | **256** | **55** | **424** |
| **Percentage** | **26.7%** | **60.4%** | **13.0%** | |

```text
Policy     █████████████                 26.7%
Behavior   ██████████████████████████████ 60.4%
Binding    ███████                       13.0%
```

### What I glean

The distribution reverses between Platform and Domain.

- Platform is predominantly concerned with establishing policy.
- Domains are predominantly concerned with expressing behavior.
- Binding appears at both scales, with substantially different responsibilities.

This provides preliminary empirical support for our three-model architecture.

However, artifact frequency measures representation volume. It does not establish mathematical dimensionality or architectural importance.

# 3. Atom anatomy exhibits remarkable regularity

This is probably the strongest finding.

| Kind | Responsibility | Count | Per Atom |
|---|---|---:|---:|
| `DBWF` | Workflow | 44 | 1 |
| `DBTI` | Transport ingress | 44 | 1 |
| `DBTE` | Transport egress | 44 | 1 |
| `DBEV` | Event contract | 44 | 1 |
| `DESB` | Security binding | 44 | 1 |
| | **Total** | **220** | **5** |

I verified the actual references between these artifacts, beyond comparing their population counts.

All 44 workflows have exactly one corresponding ingress, egress, event contract and security binding.

**These five kinds alone account for 51.9% of the entire distinct artifact population.**

This suggests a useful mathematical distinction between the invariant structure associated with an Atom and its variable realization.

We could express the current RI-2 observation as:

\[
N_{\text{fixed}}(A)=5A
\]

where \(A\) is the number of Domain Atoms and \(N_{\text{fixed}}\) counts the five associated artifact populations, preserving the security binding's position outside Atom membership.

### Research opportunity

Investigate whether these five responsibilities constitute a minimal architectural basis associated with an Atom.

Their one-to-one cardinality alone does not justify merging them. Their independent governance and variation requirements are the deciding factors.

# 4. A significant discrepancy in the current Atom model

Consider the following distribution.

| Domain | WF | CC | CT | CS | RB | SB |
|---|---:|---:|---:|---:|---:|---:|
| Contacts | 18 | 2 | 0 | 0 | 0 | 18 |
| Fun | 1 | 3 | 1 | 1 | 2 | 1 |
| Mail Client | 5 | 9 | 0 | 5 | 5 | 5 |
| Shop | 12 | 2 | 0 | 0 | 0 | 12 |
| Wallet | 8 | 4 | 0 | 0 | 0 | 8 |
| **Total** | **44** | **20** | **1** | **6** | **7** | **44** |

I then examined the actual workflow steps.

| Workflow composition | Workflows |
|---|---:|
| State workflow calls exclusively | 30 |
| State calls and capability contracts | 8 |
| Capability contracts exclusively | 5 |
| Capability contracts and service request | 1 |
| **Total** | **44** |

**30 of 44 Atoms have no explicit `DBCC` step.**

That is 68.2% of the population.

This deserves reconciliation with the previously discussed Atom cardinality of one or more capability contracts.

There are at least two possible interpretations.

- A platform State Workflow call implicitly satisfies a broader architectural concept of capability contract.
- An Atom may have zero explicit domain capability contracts when platform capabilities are sufficient.

I would preserve the existing cardinality invariant until we resolve this distinction formally.

This is exactly the kind of discrepancy that the mathematical model should help us discover.

# 5. Runtime Binding is more nuanced than originally modeled

Of the 20 domain capability contracts:

| Contract block | Count | Explicit CT/CS realization |
|---|---:|---:|
| Check | 13 | 0 |
| Read | 2 | 2 |
| Write | 3 | 3 |
| Change | 1 | 1 |
| Form | 1 | 1 |
| **Total** | **20** | **7** |

The observed structure is:

```text
20 Capability Contracts
│
├── 13 Check contracts
│       └── No explicit domain CT/CS realization
│
└── 7 Operational contracts
        ├── 1 Transform
        ├── 6 Side effects
        └── 7 Runtime bindings
```

Every observed domain transform and side effect has exactly one corresponding runtime binding.

### Architectural implications

We appear to have two different realization mechanisms.

1. Declaratively evaluated contracts.
2. Component-realized contracts.

This raises an important mathematical question.

**Is Runtime Binding a universal architectural relation, even when its realization is supplied implicitly by an admitted platform facility?**

If so, the mathematical model should accommodate both mechanisms without requiring every contract to generate another binding artifact.

There is also an interesting terminology question. Two contracts classified as `read` are realized through `DBCS`. We should examine whether *side effect* is the most precise canonical abstraction for an externally observable interaction that reads without modifying external state.

# 6. Security Binding already demonstrates independent variation

Across the 44 workflows, I found **65 invocation paths and 65 corresponding grants**.

| Invocation mechanism | Paths | Grants |
|---|---:|---:|
| Command | 44 | 44 |
| Service request | 7 | 7 |
| Reply | 7 | 7 |
| Event | 5 | 5 |
| Deadline | 2 | 2 |
| **Total** | **65** | **65** |

I verified that the trigger-type counts match for each individual workflow.

- 28 workflows have a single invocation path.
- 16 workflows have multiple invocation paths.
- One workflow, `FAIL_NOTICE`, has five invocation paths.

This is strong evidence supporting the decision to introduce `DESB`.

The relationship is more accurately expressed as:

\[
WF \longrightarrow SB \longrightarrow \{G_1,\ldots,G_m\}
\]

where \(G_i\) represents an individual invocation grant.

Security Binding has fixed association cardinality with the workflow while exhibiting variable internal grant cardinality.

### One area I would investigate

Every workflow has a command path, including workflows whose stated business justification describes exclusively event-mediated or reply-mediated activation.

For example:

| Workflow | Declared activation mechanisms |
|---|---|
| `COMPLETE_REGISTRATION` | Command, reply |
| `FAIL_NOTICE` | Command, three replies, deadline |
| `OPEN_BTC_WALLET` | Command, event |
| `SHIP_ORDER` | Command, two events |
| `EXPIRE_ORDER` | Command, deadline |

Some are clearly intentional manual alternatives. Others warrant reconciliation between the stated authorization rationale and the declared command grant.

I would treat this as a **governance review candidate**, pending examination of the applicable policy and execution enforcement. The declarations alone do not establish unauthorized execution.

# 7. Event and workflow binding has two distinct composition patterns

The existing data contains lovely examples of both fan-out and convergence.

### Fan-out — Wallet

```text
                    USER_ENROLLED
                          │
           ┌──────────────┼──────────────┐
           ▼              ▼              ▼
    OPEN_BTC_WALLET OPEN_ETH_WALLET OPEN_USD_WALLET
```

One event can activate three independent workflows.

### Convergence — Shop

```text
       ORDER_PAID          ORDER_PICKED
            │                   │
            └─────────┬─────────┘
                      ▼
                 State guard
                      │
                      ▼
                  SHIP_ORDER
```

Two distinct events can activate the same workflow, subject to the declared state conditions.

These examples provide empirical support for our earlier conclusion that `XXEV_` alone is insufficient to describe workflow binding.

The relationship requires:

- Event identity.
- Receiving workflow.
- Input mapping.
- Activation condition.
- Invocation authority.

This is valuable evidence for the third Binding Model facet in the mathematical paper.

# 8. Workflow complexity is surprisingly compact

I counted 65 declared workflow steps across 44 workflows.

| Steps per workflow | Workflow count | Percentage |
|---|---:|---:|
| 1 | 29 | 65.9% |
| 2 | 9 | 20.5% |
| 3 | 6 | 13.6% |

Average:

\[
\frac{65}{44}=1.48
\]

No workflow in the analyzed population has more than three declared steps.

The steps decompose into:

| Step mechanism | Count |
|---|---:|
| State workflow calls | 44 |
| Capability contract calls | 20 |
| Service requests (`ask`) | 1 |

This suggests that much of the system's complexity resides in composition, applicable policy, state transitions and binding relationships outside the individual workflow's step sequence.

That is consistent with the architectural intent of atomic workflows.

One interesting coincidence is that the population contains both 65 workflow steps and 65 invocation grants. There is no demonstrated invariant connecting those quantities.

# 9. Two Kind Codes have no instances

| Kind | Meaning | Instances |
|---|---|---:|
| `PBCT` | Platform capability transform | 0 |
| `DPLT` | Domain link type | 0 |

These are candidates for **coverage analysis**.

I would want to establish:

- Whether they represent necessary architectural capabilities awaiting use.
- Whether alternative mechanisms currently perform their intended responsibility.
- Whether regression scenarios adequately exercise them.
- Whether they represent speculative generalization.

Zero usage across one workload population is insufficient justification for eliminating either kind.

# 10. Initial assessment of canonicalization opportunities

Based on this analysis, I would prioritize the following research register.

| Priority | Research question | Potential architectural benefit |
|---|---|---|
| **1** | How do state-only Atoms satisfy capability contract cardinality? | Resolve a foundational model discrepancy |
| **2** | What unifies declarative and component-realized contracts? | Simplify Runtime Binding semantics |
| **3** | Does every mediated workflow require a command path? | Clarify invocation authority |
| **4** | Are read-only external interactions properly classified as side effects? | Improve capability taxonomy |
| **5** | How should event composition and evidentiary obligations be separated? | Refine the Binding Model |
| **6** | Which similarly named platform and domain kinds share an underlying abstraction? | Reduce unnecessary metamodel specialization |
| **7** | Are `PBCT` and `DPLT` sufficiently exercised? | Establish vocabulary completeness |

# 11. What I would add to the mathematical research

The Inspector now gives us an empirical basis for distinguishing four quantities.

| Symbol | Meaning | Observed value |
|---|---|---:|
| \(K\) | Admitted architectural kinds | 45 |
| \(K_u\) | Instantiated kinds | 43 |
| \(I\) | Distinct artifact instances | 424 |
| \(A\) | Domain Atoms | 44 |
| \(n\) | Independent architectural dimensions | **Undetermined** |

The strategic question becomes:

> What is the smallest set of independent architectural concerns sufficient to express the observed system while preserving its governance, meaning, ownership, behavior, bindings and evidentiary obligations?

We can now begin testing that question against actual data.

I would eventually add an **Architecture Analysis** view to the Inspector containing:

- Kind utilization.
- Atom cardinality distributions.
- Cross-scope symmetry.
- Contract realization coverage.
- Invocation grant coverage.
- Event composition graphs.
- Architectural dependency matrices.
- Candidate SoC overlaps.
- Release-to-release structural evolution.

These should remain descriptive analytical projections, with any proposed architectural interpretation clearly identified as a research hypothesis.

---

**My overall conclusion:** The most promising simplification opportunity appears to be in the conceptual relationships among kinds, particularly contracts, realization, binding and composition. It is too early to recommend reducing the number of Kind Codes.

The Inspector is becoming a useful empirical laboratory for the mathematical model.

I performed this analysis through the existing Inspector read mechanisms in a temporary working copy. No repository files, snapshots or runtime records were changed. The findings describe declared architecture, and execution behavior still requires separate evidence analysis.
~~~~

## Appendix D. Statistical output from the same session

### Selected seals and artifact occurrences

~~~text
local_unsigned.0:binding 13881d98184ca317704b26a827fc0dfafb69a9311c687a83801c20c31da07add 118
web_contacts.5@local_unsigned.0:binding fc6ab6368aa662681768fca7f74d4943e5dc8b45a26d53f27035f176e4991f03 224
web_fun.1@local_unsigned.0:binding da5d75cb40edf7d5a40efb22c9342ee6ccaa7aab5066f0f05692909a494920ab 135
web_mail_client.2@local_unsigned.0:binding f027e199d8eff3e081efa527a882c4099ae517863dbb5eb4aa09e51051823ba7 170
web_shop.2@local_unsigned.0:binding 8aff00f9abc9fb721dadfbdec5d21c82e334af09fbc2fa21bead5925738e9184 191
web_wallet.1@local_unsigned.0:binding 23432539f0aa4e6b71e962ea0110a3e5f2a0f089914b947dd9e16a2984db0f33 174
web.4@local_unsigned.0:manifest abd15de6b3cdb06e6e3a210b730dbe1201afc6238e1b59eccbb3816bc4368e78 120
shared 1132
~~~

The original print label `shared` gives total occurrences before deduplication. Repeated occurrences account for 708 of the 1,132.

### Artifact versions, identities, kinds and namespace counts

~~~text
424 424 45 Counter({'platform': 118, 'web_contacts': 106, 'web_shop': 73, 'web_wallet': 56, 'web_mail_client': 52, 'web_fun': 17, 'web': 2})
{'PPNP': 1, 'PPEP': 1, 'PPKV': 1, 'PPKC': 45, 'PPEC': 1, 'PPAD': 1, 'PPPJ': 6, 'PPAU': 4, 'PPCN': 23, 'PBPL': 1, 'PBSC': 1, 'PBST': 1, 'PBRC': 1, 'PBCT': 0, 'PBCS': 3, 'PBSW': 8, 'PBEF': 1, 'PBDL': 1, 'PEIB': 1, 'PBRO': 9, 'PBAC': 1, 'PBEV': 1, 'PBBG': 1, 'PBLS': 1, 'PBUP': 1, 'PERB': 3, 'DBAC': 15, 'DBWF': 44, 'DBCC': 20, 'DBCT': 1, 'DBCS': 6, 'DBEV': 44, 'DBSC': 7, 'DBTI': 44, 'DBTE': 44, 'DPNP': 5, 'DPCN': 5, 'DPAU': 5, 'DPSD': 6, 'DPOT': 7, 'DPLT': 0, 'DERB': 7, 'DESB': 44, 'FPNP': 1, 'FPMF': 1}
Counter({'domain_behavior': 225, 'platform_policy': 83, 'domain_binding': 51, 'platform_behavior': 31, 'domain_policy': 28, 'platform_binding': 4, 'federation_policy': 2})
~~~

### Federation members and domain counts

The bracketed columns are `DBWF, DBCC, DBCT, DBCS, DERB, DBSC`. The final number counts grants.

~~~text
['web_contacts', 'web_mail_client', 'web_wallet', 'web_shop']
web_contacts [18, 2, 0, 0, 0, 3] 29
web_fun [1, 3, 1, 1, 2, 0] 1
web_mail_client [5, 9, 0, 5, 5, 2] 7
web_shop [12, 2, 0, 0, 0, 0] 15
web_wallet [8, 4, 0, 0, 0, 2] 13
~~~

### Workflow compositions, step counts, step field combinations and state calls

~~~text
Counter({('state',): 30, ('contract', 'state'): 8, ('contract',): 5, ('ask', 'contract'): 1})
Counter({1: 29, 2: 9, 3: 6})
Counter({('inputs', 'on', 'record_type', 'state', 'step'): 25, ('contract', 'inputs', 'on', 'step'): 20, ('at_most', 'inputs', 'on', 'record_type', 'state', 'states', 'step', 'visible', 'when_none'): 7, ('inputs', 'on', 'record_type', 'state', 'states', 'step', 'visible'): 5, ('inputs', 'on', 'record_type', 'state', 'step', 'visible'): 3, ('guard', 'inputs', 'on', 'record_type', 'state', 'step'): 2, ('answers', 'at_most', 'inputs', 'on', 'record_type', 'state', 'states', 'step', 'visible', 'when_none'): 1, ('guard', 'inputs', 'on', 'record_type', 'state', 'step', 'visible'): 1, ('ask', 'gives', 'inputs', 'on', 'step'): 1})
Counter({None: 21, 'platform::PBSW_READ_RECORD': 17, 'platform::PBSW_UPDATE_RECORD': 13, 'platform::PBSW_CREATE_RECORD': 10, 'platform::PBSW_DELETE_RECORD': 4})
['platform::PBSW_CREATE_RECORD', 'platform::PBSW_CREATE_RECORD_TYPE', 'platform::PBSW_DELETE_RECORD', 'platform::PBSW_DELETE_RECORD_TYPE', 'platform::PBSW_READ_RECORD', 'platform::PBSW_READ_RECORD_TYPE', 'platform::PBSW_UPDATE_RECORD', 'platform::PBSW_UPDATE_RECORD_TYPE']
['web_mail_client::DBWF_SEND_NOTICE']
~~~

### Contract blocks, realized contracts, non-check contracts and component digest frequencies

~~~text
Counter({"['check']": 13, "['write']": 3, "['read']": 2, "['form']": 1, "['change']": 1})
['web_fun::DBCC_WORK_OUT_THE_SEQUENCE', 'web_fun::DBCC_APPEND_THE_RUN', 'web_mail_client::DBCC_LIST_INBOX', 'web_mail_client::DBCC_MARK_MESSAGE', 'web_mail_client::DBCC_OPEN_MESSAGE', 'web_mail_client::DBCC_SEND_MESSAGE', 'web_mail_client::DBCC_SEND_NOTICE']
[('web_fun::DBCC_APPEND_THE_RUN', "['write']"), ('web_fun::DBCC_WORK_OUT_THE_SEQUENCE', "['form']"), ('web_mail_client::DBCC_LIST_INBOX', "['read']"), ('web_mail_client::DBCC_MARK_MESSAGE', "['change']"), ('web_mail_client::DBCC_OPEN_MESSAGE', "['read']"), ('web_mail_client::DBCC_SEND_MESSAGE', "['write']"), ('web_mail_client::DBCC_SEND_NOTICE', "['write']")]
dict_values([1, 1, 1, 1, 1, 1, 1])
~~~

### Ingress paths, grant fields and grant names

~~~text
Counter({('command',): 44, ('reply',): 7, ('service',): 7, ('event',): 5, ('deadline',): 2})
Counter({('command', 'grant', 'reason'): 44, ('grant', 'reason', 'reply'): 7, ('grant', 'reason', 'service'): 7, ('event', 'grant', 'reason'): 5, ('deadline', 'grant', 'reason'): 2})
Counter({'command': 44, 'event_user_enrolled': 3, 'reply_notice_notice_sent': 1, 'reply_wallet_notice_notice_sent': 1, 'reply_notice_notice_not_sent': 1, 'reply_notice_no_address': 1, 'reply_notice_refused': 1, 'deadline_contact_awaiting_notice': 1, 'request_address': 1, 'request_pseudonym': 1, 'reply_notice_notice_uncertain': 1, 'reply_enroll_user_enrolled': 1, 'request_shopper': 1, 'request_notice': 1, 'request_wallet_notice': 1, 'deadline_order_ordered': 1, 'event_order_paid': 1, 'event_order_picked': 1, 'request_enroll': 1, 'request_forget': 1})
~~~

### Ingress declarations with multiple paths

~~~text
[('web_contacts::DBTI_COMPLETE_REGISTRATION', [['command'], ['reply']]), ('web_contacts::DBTI_COMPLETE_WALLET_NOTICE', [['command'], ['reply']]), ('web_contacts::DBTI_FAIL_NOTICE', [['command'], ['reply'], ['reply'], ['reply'], ['deadline']]), ('web_contacts::DBTI_GIVE_ADDRESS', [['command'], ['service']]), ('web_contacts::DBTI_GIVE_PSEUDONYM', [['command'], ['service']]), ('web_contacts::DBTI_MARK_NOTICE_UNCERTAIN', [['command'], ['reply']]), ('web_contacts::DBTI_REQUEST_WALLET_NOTICE', [['command'], ['reply']]), ('web_contacts::DBTI_VOUCH_FOR_SHOPPER', [['command'], ['service']]), ('web_mail_client::DBTI_SEND_NOTICE', [['command'], ['service'], ['service']]), ('web_shop::DBTI_EXPIRE_ORDER', [['command'], ['deadline']]), ('web_shop::DBTI_SHIP_ORDER', [['command'], ['event'], ['event']]), ('web_wallet::DBTI_ENROLL_USER', [['command'], ['service']]), ('web_wallet::DBTI_FORGET_USER', [['command'], ['service']]), ('web_wallet::DBTI_OPEN_BTC_WALLET', [['command'], ['event']]), ('web_wallet::DBTI_OPEN_ETH_WALLET', [['command'], ['event']]), ('web_wallet::DBTI_OPEN_USD_WALLET', [['command'], ['event']])]
~~~

### Command actors and reasons for workflows with multiple paths

The original query printed the first 68 characters of each reason.

~~~text
DBWF_COMPLETE_REGISTRATION ['web_mail_client'] only the notice's reply completes a registration (workflow.complete_
DBWF_COMPLETE_WALLET_NOTICE ['web_mail_client'] only the wallet notice's reply completes it (workflow.complete_walle
DBWF_FAIL_NOTICE ['web_mail_client'] only the notice's reply or its deadline fails a notice (workflow.fai
DBWF_GIVE_ADDRESS ['web_mail_client'] web_mail_client needs the address only to send a pending notice (wor
DBWF_GIVE_PSEUDONYM ['web_wallet'] web_wallet serves a person only under its own reference for them
DBWF_MARK_NOTICE_UNCERTAIN ['web_mail_client'] only the notice's reply says the mail server's answer was lost (work
DBWF_REQUEST_WALLET_NOTICE ['web_wallet'] only web_wallet's enrollment reply starts the wallet notice (workflo
DBWF_VOUCH_FOR_SHOPPER ['web_shop'] web_shop serves only a person who holds a wallet, under its own refe
DBWF_SEND_NOTICE ['web_contacts'] only web_contacts asks for a notice, and only about a person it regi
DBWF_EXPIRE_ORDER ['shopkeeper'] the shopkeeper may free a unit by hand before the hour does
DBWF_SHIP_ORDER ['warehouse'] the warehouse ships by hand, when the shop has not already shipped t
DBWF_ENROLL_USER ['web_contacts'] only web_contacts enrolls a person, once KYC accepts them (actor.web
DBWF_FORGET_USER ['web_contacts'] only web_contacts forgets a person, when it forgets the contact (pur
DBWF_OPEN_BTC_WALLET ['wallet_operator'] enrollment opens a user's bitcoin wallet (purpose.three_kinds); the
DBWF_OPEN_ETH_WALLET ['wallet_operator'] enrollment opens a user's ether wallet (purpose.three_kinds); the wa
DBWF_OPEN_USD_WALLET ['wallet_operator'] enrollment opens a user's US dollar wallet (purpose.three_kinds); th
~~~

### Event paths and state conditions

~~~text
web_shop::DBTI_SHIP_ORDER web_shop::DBEV_ORDER_PAID {'carried': 'order', 'in': ['picked']}
web_shop::DBTI_SHIP_ORDER web_shop::DBEV_ORDER_PICKED {'carried': 'order', 'in': ['picked']}
web_wallet::DBTI_OPEN_BTC_WALLET web_wallet::DBEV_USER_ENROLLED None
web_wallet::DBTI_OPEN_ETH_WALLET web_wallet::DBEV_USER_ENROLLED None
web_wallet::DBTI_OPEN_USD_WALLET web_wallet::DBEV_USER_ENROLLED None
~~~

---

# Claude Coding Expert Analysis

**Author · Claude Coding Agent**

**Position.** I agree with most of the Codex note's caution and with almost none of its framing. The note asks whether the 45 kinds are a basis. The working model asks for the number $n$ of a product space $\Omega$. I think both questions use the wrong mathematical object. A PGC specification is a finite structure of typed declarations that refer to each other, rather than a point in a space. The right model is a **signature**, the **theories** written in it and the **finite structures** that satisfy them. This changes what "dimension" means, it settles several of the open gaps by construction, and it gives one test, *definability*, that answers redundancy, evidence and privacy together. RI-2 then follows the model, and its 45 kinds become one presentation of the signature.

## C.1 Where the product space breaks

The working model puts each system at a point $\mathbf{x}\in\Omega=\prod D_i$ and lets policy carve out $P\subseteq\Omega$. Four things go wrong.

1. **References are relations, not coordinates.** A workflow names a contract, a contract names its realization and a grant names an actor and a trigger. Codex already found that a count vector loses these. A product of value domains loses them as well, unless one coordinate holds the whole graph, and then $\Omega$ has one dimension that carries all the meaning.
2. **Configuration and run state share one space.** GAP-01 is a symptom of this. The sealed specification changes only through a release. The records change at every run. Trajectories belong to the second and policy belongs mostly to the first.
3. **Some obligations are not properties of any single point or history.** "Evidence must not reveal private inputs" compares *pairs* of runs. No subset of $\Omega$ and no predicate $Q_a(h)$ on one history can state it.
4. **Independence has no definition in a product.** In a product every factor is independent by assumption. §5.1 then has to bring independence back in through informal tests, so the structure gives no help with the central question.

I would keep $\Omega$ and the Venn diagram only as a picture for readers.

## C.2 The proposed model in five layers

| Layer | Object | PGC meaning | Who owns it |
|---|---|---|---|
| 1. Signature $\Sigma$ | Sorts and typed relations, such as `Workflow`, `Contract`, `Actor`, `Grant`, and `owns`, `realizes`, `triggers` | What a specification can say | The standard |
| 2. Theory $T$ | Sentences over $\Sigma$ | What a specification must satisfy | Standard, then profile, then domain |
| 3. Specification $M$ | A finite $\Sigma$-structure | One sealed snapshot | The governed unit |
| 4. Semantics $\llbracket M\rrbracket$ | A labelled transition system over record state, and its set of histories | What runs the specification allows | Worked out from $M$ |
| 5. Interpretation $\beta$ | Maps from abstract symbols to concrete actors, components and records | Binding | The binding lanes |

Each layer gives a precise statement of something the current draft states informally.

- **Admission is finite model checking.** Construction checks $M\models T$. $M$ is finite and the sentences are fixed, so the check is decidable and deterministic. This explains *why* deterministic construction is possible, and that explanation belongs in the paper.
- **Refinement is theory extension.** A profile adds sentences, $T_{\text{std}}\subseteq T_p$, so $\mathrm{Mod}(T_p)\subseteq\mathrm{Mod}(T_{\text{std}})$. That is §6's $P_{\text{PNP}}\subseteq P_{\text{Standard}}$, and here it holds by construction. A domain adds $T_d$ in a signature extended with its own sorts.
- **"A domain narrows only its own part" is conservativity.** The domain's extension must be *conservative* over the platform's signature. It may add facts about its own sorts and may never prove a new fact about platform sorts. Construction can test this rule. It is the precise form of the draft's "a PNP cannot introduce a capability the standard does not permit".
- **A federation is a colimit.** Federation composes member specifications over their shared interface: events, service requests and the platform. **Closure under composition** becomes the *amalgamation* question. If each member satisfies its theory and the members agree on the shared interface, does the composite satisfy the union? Where it fails, the federation needs its own sentences. That is exactly the job of `FPMF` and `FPNP`.
- **Ownership is a total function.** "Each atomic decision has exactly one owner" is the sentence $\forall d\,\exists! a\;\mathrm{owns}(a,d)$. The same form gives one subdomain for each record type. Mutual exclusion of Atom regions is then a sentence, rather than a geometric claim about regions of $\Omega$.

## C.3 Classify each requirement by what it constrains

Replace the "normative declaration accounting" of §8.3 with a classification that the model makes exact. Each requirement of the standard falls into one class.

| Class | Constrains | Checked by | Example |
|---|---|---|---|
| Structural | the finite structure $M$ | construction, at admission | each workflow has exactly one ingress |
| Safety | every prefix of every history | the runtime, step by step | refuse a write outside the owning subdomain |
| Obligation (liveness, bounded) | complete histories | the runtime and evidence | a pending notice ends in sent, failed or uncertain by its deadline |
| Hyperproperty | pairs or sets of histories | analysis, then construction rules | evidence reveals no private input |

The class decides *where* a rule can be enforced. A structural rule placed only in the runtime, or a hyperproperty written as a runtime check, is a misplacement that the model can detect. The census RI-2 already runs, "every requirement sits in exactly one place", becomes a check that each requirement's home matches its class.

## C.4 Definability is the unifying test

One idea answers three questions the two documents treat separately.

**Redundancy of a kind.** A sort or relation $R$ is *implicitly definable* from the rest of $\Sigma$ under $T$ when any two models that agree on everything else also agree on $R$. For first-order theories, Beth's theorem says implicit definability matches explicit definability, so the test has a constructive answer. A kind is redundant exactly when it is definable. Codex's "functional dependency" experiment and its minimum-set-cover procedure are finite, empirical forms of this test. Definability states the test directly, and the counting rule then follows: **count the symbols of $\Sigma$ that are not definable from the others under $T$, up to definitional equivalence.** Two signatures are definitionally equivalent when each defines the other. The count can differ between equivalent signatures, so the model should report an equivalence class with its smallest presentation rather than one number $n$.

**Evidence.** Let $\mathrm{obs}_v(h)$ be what verifier $v$ may see of history $h$. A claim $c$ is *evidenced for $v$* when $c$ factors through $\mathrm{obs}_v$: if $\mathrm{obs}_v(h)=\mathrm{obs}_v(h')$, then $c(h)=c(h')$. "Notice sent" and "no address" must give different observations. Otherwise the run left too little evidence. This is the GAP-08 test, stated once for every claim.

**Privacy.** A private input $s$ stays private from $v$ when $s$ does *not* factor through $\mathrm{obs}_v$. This is noninterference.

The evidentiary facet therefore needs two constraints on one function, $\mathrm{obs}_v$. The claims must be definable from it and the secrets must not be. The draft's §3.1 asks for "the record, authorized verifier and consequence of missing proof". The model gives the record as $\mathrm{obs}_v$, the verifier as $v$ and missing proof as a failure of factorization.

## C.5 Binding is interpretation

The three binding facets share one shape. Each maps an abstract symbol of the specification to something concrete in the environment.

| Facet | Abstract symbol | Concrete target | Correctness condition |
|---|---|---|---|
| Security | actor, trigger, grant | an authenticated identity or a standing authority | every grant used implies a policy permission |
| Runtime | contract | a component digest and a place | the component *refines* the contract and keeps its observable effects |
| Evidence | claim | records | the claim factors through the verifier's observations (C.4) |

Seen this way, the facets need no new coordinates. They are three parts of one interpretation $\beta$, and each part has its own correctness condition. This agrees with the draft's remark that the facets "share variables". It also explains that remark, because all three interpret the same specification. Runtime binding is a refinement relation, so substituting a component is safe exactly when the new component also refines the contract. A check contract is the case where the platform's condition evaluator is the realization. A single relation, `realizes`, then covers declarative and component realization, which resolves Codex's second register question.

## C.6 What the inventory tells the model

I read the census as evidence about the signature. The kind codes themselves carry the most interesting finding.

**Scope is a parameter.** The 45 codes use 35 distinct concept letters. Ten codes repeat a concept at another scope: `NP` three times, and `CN`, `AU`, `AC`, `CT`, `CS`, `EV`, `SC` and `RB` twice each. If the same rule governs both scopes, the signature has one parameterized sort `Concept[scope]`, and scope stops counting as a dimension. That gives at most 35 concepts before any definability test. Shared letters only suggest a shared concept: `PBSC` is scheduling, so `SC` may name two different things. Each repeated pair needs a check, such as `PERB` against `DERB`, which is Codex's fifth experiment. The check asks whether the two scopes obey the same sentences or only share a name.

**Some kinds describe the language, not systems.** `PPKV` (kind vocabulary), `PPKC` (kind contract, 45 instances), `PPAD` (admissibility table), `PPPJ` (projection contract) and probably `PPEC` (field classification) encode $\Sigma$ and $T$ as artifacts. This is reflection, and it is a sound design choice. These artifacts still belong to the *meta* level. Counting them alongside `DBWF` mixes the language with the things it describes. The model should place them in layers 1 and 2, and the dimension question should exclude them. The 83 platform policy artifacts then shrink to a much smaller object-level count.

**The two Atom discrepancies are a modelling decision.** Let a step invoke an *operation*, and let every operation carry a contract with an owning scope. A state workflow is a platform operation with a platform contract. "At least one `CC` per workflow" then becomes "at least one step per workflow", and the 30 state-only Atoms satisfy it. The `ask` step is a third kind of operation, a service request to another domain. The model should state the operation sort with exactly three forms and let the standard follow. RI-2 currently says two forms and uses three.

**A command path on every workflow is a detectable inconsistency.** A grant's reason that says "only the reply completes it", beside a command grant, gives two sentences that disagree about which triggers may start the workflow. If grant reasons become sentences instead of free text, construction can find the contradiction. Free text in authority is a model gap. Codex treated it as a governance review item.

**Count vectors are coverage data only.** I agree with Codex here and would go further. Rank of release differences, kind occupancy and the one-per-workflow ratios measure the population and the packaging. They give no evidence about dimensionality, so the paper should use them only for coverage, such as the zeros in `PBCT` and `DPLT`.

## C.7 Where I differ from each document

| Topic | Codex note | Working model | My take |
|---|---|---|---|
| Unit of analysis | 45 kinds as candidate basis | $n$ factors of $\Omega$ | the symbols of a signature, up to definitional equivalence |
| Policy | admissibility rules | subset $P\subseteq\Omega$ | a theory; refinement is extension, and domain narrowing is conservative extension |
| Behavior | histories, informally | trajectories in $\Omega$ | a transition system over record state, separate from the specification |
| Independence | distinguishing pairs, set cover | five informal criteria | non-definability (Beth) |
| Evidence | separate obligation | facet 3, open | the claim factors through the verifier's observations |
| Privacy | not addressed | mentioned in an example | noninterference, using the same function |
| Composition | closure experiments | interactions | colimit and amalgamation |
| Is $n$ fixed? | open, three outcomes | TBD | ask instead for the smallest presentation of $\Sigma$ for a stated class; expect several equal ones |

Codex's target class $\mathcal C$ and its warning about circularity are both right and both needed. In my frame, $\mathcal C$ is a class of structures that someone describes without $\Sigma$, for example in plain business terms. Expressive completeness is then a translation from $\mathcal C$ into $\mathrm{Mod}(T)$ that keeps $\mathrm{obs}$.

## C.8 Recommended next steps, model first

1. **Write $\Sigma_{\text{std}}$ from the standard.** List sorts and relations, give scope as a parameter and separate the meta level. Use RI-2 only to check for omissions.
2. **Classify every standard requirement** into the four classes of C.3, and write each structural one as a sentence. Mark the ones that need hyperproperties.
3. **Run definability tests on the ten scope pairs and on the five one-per-workflow kinds.** For each, construct two models that agree on everything else and differ on the kind, or show that no such pair exists. The pairs Codex proposes, a narrowed grant and a changed retention rule, are the first instances.
4. **State refinement and conservativity** for standard, profile and domain. Test them on `local_unsigned` against `signed_federated`.
5. **State amalgamation for federations.** Test it on Wallet's fan-out, on Shop's convergence and on the health-care withdrawal case.
6. **Choose an instrument.** A bounded relational model finder, such as Alloy, fits layers 1 to 3 directly and can search for the distinguishing pairs of step 3. A proof assistant can wait until the signature settles.
7. **Then derive the RI-2 changes.** The kind list becomes a presentation of $\Sigma$, kind contracts become $T$, and each proposed kind merge or split cites the definability result behind it.

**Report for now:** a 45-kind presentation over at most 35 concepts. Several of them sit at the meta level. The object-level signature has not been written yet.

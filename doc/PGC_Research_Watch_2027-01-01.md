# PGC Research Watch — 1 January 2027

**Report 01 | Review period: 18–31 December 2026**

> Export note: This is a Markdown rendition of the preceding report, not a fresh literature search. Publication metadata, reported results and links have not been independently reverified during export. Inline interface citations are replaced by the available direct source links.

## 1. Executive assessment

No substantive publication within the specified fourteen-day window was verified in the original report. However, the initial literature survey identified several earlier 2026 contributions that warrant attention as competing or complementary research.

The most significant architectural convergence is the movement away from probabilistic, prompt-based governance toward **deterministic, externally enforced authorization of autonomous actions**.

This supports the motivation behind PGC but also establishes that separating agent autonomy from execution authority is not, by itself, a sufficient claim of architectural originality.

PGC's potentially stronger differentiator is its integration of governance across the entire software development lifecycle, from progressive determination through snapshot construction, admission, execution and governed transformation.

## 2. Relevant literature — foundational baseline

The following publications predate the reporting window and are included as an initial comparative baseline rather than as newly published research.

| Research contribution | Relevance | Reported evidence |
|---|---|---|
| Policy Compiler for Secure Agentic Systems | Very high | Formal argument and case studies |
| FAVA | High | SMT-based verification and benchmarks |
| Faramesh | High | Architecture and implementation claims |
| Before the Tool Call | High | Adversarial testing |
| Execution-Finality Architecture | High | Architectural specification |
| Deterministic Engines and Deterministic Governance | High | Conceptual analysis |

### 2.1 Policy Compiler for Secure Agentic Systems (PCAS)

**Authors:** Nils Palumbo, Sarthak Choudhary, Jihye Choi, Prasad Chalasani, Mihai Christodorescu and Somesh Jha.

**Published:** 18 February 2026, arXiv preprint. Peer-review status not established.

[Read paper](https://arxiv.org/abs/2602.16708)

PCAS compiles declarative policies into an instrumented agent system. A dependency graph represents causal relationships between actions, messages and results. A reference monitor evaluates policies before permitting actions.

Reported customer-service experiments improved policy compliance from 48% to 93%, with no policy violations reported in instrumented runs.

**Evidence strength:** Moderate to strong within the stated threat model. Independent replication has not been established.

**PGC assessment:**

- Supports deterministic enforcement independent of agent reasoning.
- Challenges broad originality claims concerning declarative policy compilation.
- Differs from PGC in that it instruments an existing agent implementation rather than beginning with an admitted, authoritative executable snapshot.

**Research priority:** Very high. This deserves a detailed comparison in PGC's related-work literature.

### 2.2 FAVA: Formal Authorization for Verified Agents with Evidence-Backed Permission Graphs

**Authors:** Yifan Zhang, Xinkui Zhao, Sai Liu, Hengxuan Lou, Guanjie Cheng and Chang Liu.

**Published:** 29 July 2026, arXiv preprint. Peer-review status not established.

[Read paper](https://arxiv.org/abs/2607.27267)

FAVA translates task descriptions into a permission intermediate representation, deterministically lowers that representation into a permission graph, and uses SMT verification before effectful actions execute.

The authors report a 90.5% decision compliance rate across their evaluation datasets.

**Evidence strength:** Moderate. Formal verification is combined with benchmark evaluation, but the correctness of upstream semantic determination remains a separate concern.

**PGC assessment:** Particularly relevant to PGC's progressive determination model. FAVA introduces an LLM-mediated permission representation; PGC's proposed distinction is that a worker cannot independently originate authoritative semantics.

This raises an important question for both architectures: who authorizes the intermediate representation before deterministic processing begins?

### 2.3 Faramesh: A Protocol-Agnostic Execution Control Plane for Autonomous Agent Systems

**Author:** Amjad Fatmi.

**Published:** 25 January 2026, arXiv preprint. Peer-review status not established.

[Read paper](https://arxiv.org/abs/2601.17744)

Faramesh introduces a mandatory action authorization boundary between autonomous agents and effectful execution. It canonicalizes proposed actions, evaluates policy and state, and produces permit, defer or deny decisions. It also provides append-only decision provenance.

**Evidence strength:** Architectural and implementation claims; independent conformance evidence not established.

**PGC assessment:** Direct overlap with governed execution and explicit side-effect mediation. The principal distinction is that Faramesh governs proposed agent actions, whereas PGC seeks to govern the construction and evolution of the executable system itself.

### 2.4 Before the Tool Call: Deterministic Pre-Action Authorization for Autonomous AI Agents

**Author:** Uchi Uchibeke.

**Published:** 21 March 2026, arXiv preprint. Peer-review status not established.

[Read paper](https://arxiv.org/abs/2603.20953) · [Specification DOI](https://doi.org/10.5281/zenodo.18901596)

The Open Agent Passport architecture evaluates tool calls against declarative policies before execution and produces cryptographically signed audit records.

The author reports a median authorization latency of 53 milliseconds and no successful attacks across 879 attempts under a restrictive policy in the evaluated testbed.

**Evidence strength:** Moderate, based on author-reported adversarial testing. Generalization beyond the evaluated environment remains unverified.

**PGC assessment:** Relevant to the recently introduced security binding architecture, particularly the distinction between an actor's ability to request execution and its authority to cause an effect.

### 2.5 Execution-Finality Architecture for AI and Autonomous Critical Systems

**Author:** Rudraneel Das.

**Published:** September 2026, IETF Internet-Draft, revision 01. Not an approved IETF standard.

[Read specification](https://datatracker.ietf.org/doc/html/draft-das-execution-finality-deployment-01)

This proposal addresses the gap between authorizing an operation and ensuring that the exact authorized operation becomes externally effective. It requires current-state verification, replay prevention and atomic or crash-consistent coupling between authorization and effectuation.

**Evidence strength:** Architectural specification. Empirical validation was not established from the retrieved material.

**PGC assessment:** This is a substantive architectural challenge, not merely supporting literature.

Even when a PGC snapshot is sealed and its security bindings are valid, distributed execution may introduce:

- Authorization-to-execution race conditions.
- Stale authorization state.
- Duplicate external effects.
- Substitution of effect parameters.
- Partial failure between effect execution and evidence persistence.

Snapshot integrity alone does not establish effectuation integrity.

### 2.6 Deterministic Engines and Deterministic Governance: Why Correctness is not Permission

**Author:** Edward Meyman.

**Published:** 23 December 2025; revised 27 June 2026.

[DOI: 10.5281/zenodo.18005238](https://doi.org/10.5281/zenodo.18005238)

The paper distinguishes deterministic computation, operational safety constraints and legitimate authorization. It argues for independently reconstructable authorization evidence rather than reliance on execution logs.

**Evidence strength:** Conceptual and analytical.

**PGC assessment:** Strong conceptual alignment with PGC's separation of computation from governance. It also reinforces the need to distinguish evidence of correct execution from evidence of authorized execution.

## 3. Comparative architectural assessment

The following is a preliminary comparison based on the literature and established PGC design context, not a formal conformance assessment.

| Architectural dimension | Competing research | PGC design position |
|---|---|---|
| Deterministic authorization | Established research direction | Explicit governance |
| Agent autonomy without execution authority | Substantial overlap | Architectural invariant |
| Declarative policy compilation | Demonstrated in PCAS | Part of governed construction |
| Effect mediation | Multiple proposed implementations | Declared side-effect contracts |
| Ambient authority elimination | Capability-based approaches | Actor and security bindings |
| Progressive semantic determination | Partial overlap with FAVA | Full transformation lifecycle |
| Sealed executable snapshot | Not established in retrieved abstracts | Central architectural construct |
| Domain-neutral execution substrate | Partial overlap | Explicit design objective |
| Governed system evolution | Not established in retrieved abstracts | Explicit lifecycle concern |
| Effectuation finality | Explicitly addressed by Das | Requires conformance verification |

## 4. Implications for PGC architecture

### Introduce effectuation integrity as an explicit proof obligation

The most consequential finding from this baseline survey concerns the distinction between admission, authorization and actual effectuation.

```mermaid
flowchart TD
 A[Authoritative sealed snapshot] --> B[Invocation authorization]
 B --> C[Deterministic workflow execution]
 C --> D[Effectuation integrity]
 D --> E[External effect and evidence]
```

Proposed analytical decomposition:

1. Authoritative sealed snapshot — declared semantics and governance.
2. Invocation authorization — actor and security binding.
3. Deterministic workflow execution — admitted behavior and effect contract.
4. **Effectuation integrity** — exact effect, current state, replay protection.
5. External effect and evidence — verifiable execution outcome.

The effectuation integrity obligation requires verification against the current PGC standard. This does not necessarily require another PGC artifact. It may be expressible as an invariant governing the interaction between security bindings, runtime bindings and side-effect capabilities.

Five proposed conformance obligations:

| Obligation | Discriminating test |
|---|---|
| Exact-effect binding | Substitute effect parameters after authorization |
| Freshness | Revoke applicable authority before effectuation |
| Replay protection | Resubmit an authorized invocation |
| Crash consistency | Interrupt execution between effect and evidence persistence |
| Complete mediation | Attempt an effect outside the admitted binding |

These tests would complement PGC's existing mutation-adequacy evidence strategy.

## 5. Implications for academic publications

The literature suggests a sharper positioning of PGC's research contribution.

**Insufficiently differentiated claim:**

Autonomous agents must not possess independent execution authority.

**Potentially stronger research claim:**

A software system can be progressively determined, constructed, admitted, executed and transformed under a unified declarative governance architecture, without granting participating workers or the execution substrate independent semantic authority.

The second claim is broader and potentially more distinctive, but requires comparative and independent conformance evidence.

## 6. Recommended reading priorities

1. [PCAS](https://arxiv.org/abs/2602.16708) — closest overlap in deterministic declarative policy compilation.
2. [Execution-Finality Architecture](https://datatracker.ietf.org/doc/html/draft-das-execution-finality-deployment-01) — most consequential potential challenge to distributed PGC execution.
3. [FAVA](https://arxiv.org/abs/2607.27267) — relevant to progressive determination and the origin of authority.

## 7. Verification status and limitations

| Verification item | Status |
|---|---|
| New publications within reporting window | None verified in original report |
| Foundational contributions identified | 6 |
| Current PGC standards revision | Not verified |
| Comprehensive publisher coverage | Incomplete |
| Independent replication of reported results | Not established |
| Direct empirical validation of PGC | None identified |

The current revision of the [PGC public standards](https://github.com/protocol-governed-computing/standards/tree/main/spec) was not retrieved during the original review. Consequently, the architectural comparisons rely on previously established PGC design context and the research descriptions in that report. They should be treated as preliminary rather than normative findings.

Earlier publications were included as an initial literature baseline, a deliberate exception to the fourteen-day reporting window.

**Overall conclusion:** The strongest opportunity for PGC differentiation lies in unified lifecycle governance rather than runtime authorization alone. The most actionable research direction identified in this review is demonstrating that admitted authority remains intact through the actual realization of distributed external effects.

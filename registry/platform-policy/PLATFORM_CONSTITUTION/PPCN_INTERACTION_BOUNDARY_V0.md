# PPCN_INTERACTION_BOUNDARY_V0 — Constitution: governed interaction boundary

identity: `platform::PPCN_INTERACTION_BOUNDARY_V0`

This constitution sets how requests enter and results leave the platform. The interaction boundary
is a set of contracts at the edge, not a stage of execution. Construction settles which operation a
request names, and what it must carry, before any request arrives. A protocol adapter translates
mechanics only, and decides nothing about what a request means.

| | |
|---|---|
| **Kind** | `platform_constitution`, code `PPCN` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Restates** | Governed Interaction Boundary (`5a`) |
| **Obligations** | IB-1 to IB-15, every requirement of `5a` |
| **Standard revision** | `06749db` |
| **Applies to** | Artifacts in all four lanes |

## What it holds

**The boundary is contracts at the edge.** Ingress and egress are contracts, never execution
stages, and no boundary contract depends on a protocol.

**Construction settles the boundary before any request arrives.** Each operation identity resolves
to exactly one governed invocation contract, and execution enforces what construction built.

**Every request and every result passes through the canonical form.** Ingress and egress each
declare how they normalize, and nothing passes through raw.

**An adapter translates mechanics and decides nothing.** It may reject a malformed message. It
never decides what a well-formed message means. The mapping from a result class to a protocol's
response belongs to the adapter alone.

**Domain meaning enters only through governed execution artifacts.** A request with no ingress
contract is refused. Evidence leaving the boundary is declared. No system builds itself through
its own boundary.

## How each requirement is enforced

**The machine block's `enforcement` holds one row for each requirement of part `5a`.** A row
names where the rule runs, and the condition the checker reports when it refuses. A row with no
condition names its gap instead: `pending` when a later activity or slice refuses it,
`by_construction` when construction's own code makes it hold, and `not_platform` when it binds
the standard. `tools/derive_assertions.py` turns each row into one invariant, named after its
requirement: the row for IB-1 gives `platform::PPIV_IB_1_V0`. Read each requirement in part `5a`
of the standard, at the revision this constitution names.

## Machine block

```yaml
envelope:
  identity: platform::PPCN_INTERACTION_BOUNDARY_V0
  version: 0
  kind: platform_constitution
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  restates: 5a
  applies_to: [platform_policy, platform_behavior, domain_policy, domain_behavior]
  standard_revision: "06749db"
  enforcement:
    - {requirement: IB-1, title: "no boundary contract depends on a protocol", checked: construction.declaration, evidence: structural, gap: pending, reason: "Waits for the ingress and egress contracts (DBTI, DBTE), which arrive with the domain kinds"}
    - {requirement: IB-2, title: "an operation identity resolves, and names no executable target", checked: construction.resolution, evidence: structural, gap: pending, reason: "Waits for the ingress contracts (DBTI), which arrive with the domain kinds"}
    - {requirement: IB-3, title: "the boundary binds a target whatever its kind", checked: construction.resolution, evidence: structural, gap: pending, reason: "Waits for the ingress contracts (DBTI), which arrive with the domain kinds"}
    - {requirement: IB-4, title: "ingress and egress are edge contracts, never stages", checked: construction.composition, evidence: structural, gap: pending, reason: "Waits for workflows (DBWF) and ingress and egress contracts, which arrive with the domain kinds"}
    - {requirement: IB-5, title: "construction settles the boundary before any request", checked: construction.resolution, evidence: structural, gap: pending, reason: "Waits for the ingress contracts, and for execution to enforce what construction built"}
    - {requirement: IB-6, title: "ingress and egress declare their normalization", checked: construction.declaration, evidence: structural, gap: pending, reason: "Waits for the ingress and egress contracts (DBTI, DBTE), which arrive with the domain kinds"}
    - {requirement: IB-7, title: "an adapter decides no meaning", checked: execution, evidence: structural, gap: pending, reason: "Waits for the HTTP adapter, which arrives with execution"}
    - {requirement: IB-8, title: "a result class carries no protocol meaning", checked: construction.declaration, evidence: structural, gap: pending, reason: "Waits for the egress contracts (DBTE), which arrive with the domain kinds"}
    - {requirement: IB-9, title: "the adapter alone maps a result class to a response", checked: construction.declaration, evidence: structural, gap: pending, reason: "Waits for the egress contracts (DBTE) and the HTTP adapter"}
    - {requirement: IB-10, title: "domain meaning enters only through execution artifacts", checked: construction.composition, evidence: structural, gap: pending, reason: "Waits for the ingress and egress contracts, and the HTTP adapter"}
    - {requirement: IB-11, title: "boundary contracts apply within one governance scope", checked: construction.composition, evidence: structural, gap: pending, reason: "Waits for the ingress contracts (DBTI), which arrive with the domain kinds"}
    - {requirement: IB-12, title: "an operation identity resolves to exactly one contract", checked: construction.composition, evidence: structural, gap: pending, reason: "Waits for the ingress contracts (DBTI), which arrive with the domain kinds"}
    - {requirement: IB-13, title: "a request with no ingress contract is refused", checked: execution, evidence: structural, gap: pending, reason: "Waits for execution and the HTTP adapter"}
    - {requirement: IB-14, title: "evidence leaving the boundary is declared", checked: execution, evidence: structural, gap: pending, reason: "Waits for the egress contracts and execution"}
    - {requirement: IB-15, title: "no system builds itself through its own boundary", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "test to write", reason: "Construction admits a proposal from a file it is given, and opens no port"}
```

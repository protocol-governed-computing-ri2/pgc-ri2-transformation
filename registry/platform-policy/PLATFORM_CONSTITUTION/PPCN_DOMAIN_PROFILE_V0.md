# PPCN_DOMAIN_PROFILE_V0 — Constitution: domain profiles

identity: `platform::PPCN_DOMAIN_PROFILE_V0`

This constitution sets what every domain on the platform accepts. A domain is bounded, owns its
subjects, and states whether it is an authority or a concern of one. It never weakens the
governance that reaches it, has no private way in, and changes only through governed
transformation.

| | |
|---|---|
| **Kind** | `platform_constitution`, code `PPCN` |
| **Lane** | Platform policy |
| **Authority** | The platform authority |
| **Accepted by** | The platform architect |
| **Restates** | Domain Profiles (`6c`) |
| **Obligations** | DP-1 to DP-11, every requirement of `6c` |
| **Standard revision** | `06749db` |
| **Applies to** | Artifacts in the domain policy and domain behavior lanes |

## What it holds

**A domain never weakens the governance that reaches it.** Its own rules compose with the
platform's by dominance, and none contradicts one that already applies.

**Every domain profile says whether the domain is an authority or a concern.** A domain becomes an
authority only by passing the authority test, never by being named, bounded or separately owned.

**A domain has no private way in.** Construction admits its artifacts as it admits any others, and
the domain changes only through governed transformation against a baseline.

**A domain reaches another only through what the other declares.** A write across the boundary
needs the governance of the store it writes, never mere reach.

**A domain has no private vocabulary, and never claims genesis.**

## How each requirement is enforced

**The machine block's `enforcement` holds one row for each requirement of part `6c`.** A row
names where the rule runs, and the condition the checker reports when it refuses. A row with no
condition names its gap instead: `pending` when a later activity or slice refuses it,
`by_construction` when construction's own code makes it hold, and `not_platform` when it binds
the standard. `tools/derive_assertions.py` turns each row into one invariant, named after its
requirement: the row for DP-1 gives `platform::PPIV_DP_1_V0`. Read each requirement in part `6c`
of the standard, at the revision this constitution names.

## Machine block

```yaml
envelope:
  identity: platform::PPCN_DOMAIN_PROFILE_V0
  version: 0
  kind: platform_constitution
  governance:
    authority: platform::PPAU_PLATFORM_V0
    governed_by: genesis
    proposed_by: platform_architect
    accepted_by: [platform_architect]
declaration:
  restates: 6c
  applies_to: [domain_policy, domain_behavior]
  standard_revision: "06749db"
  enforcement:
    - {requirement: DP-1, title: "a domain never weakens the governance that reaches it", checked: construction.composition, evidence: structural, gap: pending, reason: "Waits for the first domain's constitution, so a condition can compare its rows with the platform's"}
    - {requirement: DP-2, title: "a domain's rules compose by dominance", checked: construction.composition, evidence: structural, gap: pending, reason: "Waits for the first domain's constitution"}
    - {requirement: DP-3, title: "a domain becomes an authority only by the authority test", checked: construction.composition, evidence: structural, gap: pending, reason: "Waits for a domain that claims authority. The first domain is a concern"}
    - {requirement: DP-4, title: "every domain profile says authority or concern", checked: construction.declaration, refuses_when: declaration_value_misfits_contract, evidence: observational, reason: "The domain profile's contract requires authority_claim"}
    - {requirement: DP-5, title: "a domain has no private way in", checked: construction.throughout, evidence: structural, gap: by_construction, proof: "test to write", reason: "Construction admits a domain's artifacts through the same proposal as any other"}
    - {requirement: DP-6, title: "a domain changes only through governed transformation", checked: transformation, evidence: structural, gap: pending, reason: "Waits for the first change to a domain"}
    - {requirement: DP-7, title: "a write across a domain boundary needs the store's governance", checked: construction.composition, evidence: structural, gap: pending, reason: "Waits for a domain that writes another domain's store"}
    - {requirement: DP-8, title: "a domain depends only on what another declares", checked: construction.composition, evidence: structural, gap: pending, reason: "Waits for a domain that depends on another. The first depends on none"}
    - {requirement: DP-9, title: "a domain has no private vocabulary", checked: construction.classification, refuses_when: kind_absent_or_unregistered, evidence: observational, reason: "Construction admits only kinds the platform's vocabulary lists"}
    - {requirement: DP-10, title: "governance as subject matter grants no power over the platform", checked: construction.composition, evidence: structural, gap: pending, reason: "Waits for a domain whose subject matter is governance"}
    - {requirement: DP-11, title: "a domain never claims genesis", checked: construction.classification, refuses_when: governance_assertion_missing_where_kind_requires, evidence: observational, reason: "Every domain kind requires a governance assertion, so a domain artifact that writes genesis is refused"}
```

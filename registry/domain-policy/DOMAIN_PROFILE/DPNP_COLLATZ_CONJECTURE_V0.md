# DPNP_COLLATZ_CONJECTURE_V0 — Domain profile: collatz_conjecture

identity: `collatz_conjecture::DPNP_COLLATZ_CONJECTURE_V0`

This profile says what the domain `collatz_conjecture` is, what it owns, and whose concern it is. `tools/generate_policy.py` wrote it from the domain's ledger. Nobody edits this file.

| | |
|---|---|
| **Kind** | `domain_profile`, code `DPNP` |
| **Lane** | Domain policy |
| **Authority** | `platform::PPAU_DOMAINS_V0` |
| **Governed by** | `platform::PPNP_LOCAL_UNSIGNED_V0` |
| **From** | `collatz_conjecture::LEDGER_COLLATZ_CONJECTURE_V0`, questions P-1, P-2, B-2 and B-3 |

## The domain

**collatz_conjecture is a concern of `platform::PPAU_DOMAINS_V0`.** The Collatz conjecture says that any positive whole number reaches 1 if you repeat one step: halve it when it is even, or triple it and add 1 when it is odd. The domain works out the sequence of a positive whole number within a step budget, and must never loop forever.

It leaves out: Proving that every sequence reaches 1.

## Machine block

```yaml
envelope:
  identity: collatz_conjecture::DPNP_COLLATZ_CONJECTURE_V0
  version: 0
  kind: domain_profile
  governance:
    authority: platform::PPAU_DOMAINS_V0
    governed_by:
      - platform::PPNP_LOCAL_UNSIGNED_V0
    proposed_by: domain_designer
    accepted_by: [collatz_owner]
declaration:
  domain: collatz_conjecture
  change: new
  subjects: "The Collatz conjecture says that any positive whole number reaches 1 if you repeat one step: halve it when it is even, or triple it and add 1 when it is odd. The domain works out the sequence of a positive whole number within a step budget, and must never loop forever."
  authority_claim:
    concern_of: platform::PPAU_DOMAINS_V0
  depends_on: []
  kinds_proposed: []
  provenance:
    ledger: collatz_conjecture::LEDGER_COLLATZ_CONJECTURE_V0
    answers:
      - {question: P-1, digest: 81ed20c3895c5c6993480245073464c0a1576002da4ef4301d6b59194aa16482}
      - {question: P-2, digest: ada0b43e8d9793c44e4e859df47d2a09c851bc4b46133623e9a3594f8a98ab63}
      - {question: B-2, digest: 7db64420957589144b5eeb5d4a8c5c3b93e626244a17fe2447db3f5e1bb2ba79}
      - {question: B-3, digest: 4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945}
```

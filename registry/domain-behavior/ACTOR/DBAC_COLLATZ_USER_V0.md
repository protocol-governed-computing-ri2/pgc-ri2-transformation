# DBAC_COLLATZ_USER_V0 — Actor: collatz user

identity: `collatz_conjecture::DBAC_COLLATZ_USER_V0`

`tools/generate_behavior.py` wrote this artifact from `collatz_conjecture::LEDGER_COLLATZ_CONJECTURE_V0`. Nobody edits this file. A change of mind is a change
to the ledger.

| | |
|---|---|
| **Kind** | `actor` |
| **Lane** | Domain behavior |
| **Authority** | `platform::PPAU_DOMAINS_V0` |
| **Governed by** | `collatz_conjecture::DPNP_COLLATZ_CONJECTURE_V0` |

## Machine block

```yaml
envelope:
  identity: collatz_conjecture::DBAC_COLLATZ_USER_V0
  version: 0
  kind: actor
  governance:
    authority: platform::PPAU_DOMAINS_V0
    governed_by:
      - collatz_conjecture::DPNP_COLLATZ_CONJECTURE_V0
    proposed_by: domain_designer
    accepted_by: [collatz_owner]
declaration:
  actor: collatz_user
  identified_by: declared_name
  declared_as: "collatz user"
  provenance:
    ledger: collatz_conjecture::LEDGER_COLLATZ_CONJECTURE_V0
    answers:
      - {question: B-4, digest: 5bdabe0cad0a88c1f1e487f42e86884266eb388900eede46e252be022450b270}
```

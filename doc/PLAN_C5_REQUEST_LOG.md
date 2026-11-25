# The request log

A domain's request log holds one entry for every request that reaches the domain, answered or
refused. The account owner reviews it, and the service removes an account's entries when the account
closes. It is the domain's record, kept in the domain's store, so it is never platform evidence:
evidence is never removed.

## 1. What the log holds

The runtime writes each entry. Only the runtime knows how the run ended, so no domain module can.

| Field | Holds |
|---|---|
| `account` | The caller's account, by its identifier. The platform writes it as it writes every owner field |
| `operation` | The operation's public name |
| `outcome`, `result_class` | How the run ended |
| `decisions` | Each rule the run evaluated, and whether it held |
| `changed` | Each record the run created, updated or removed, by type and identifier |
| `request` | The digest that ties the request to its execution record |
| `at` | When the run ended |

An entry holds no content. Records appear only by their identifiers, and the request only by its
digest.

## 2. Which requests reach it

- **A request refused before the domain runs stays with the platform.** A refusal by the
  authorization, the account check or the record check has no entry. The platform's evidence keeps
  it, as C-5's `platform_records` says.
- **Every other request gets one entry.** That covers a run that ends in a domain outcome, a refusal
  by a domain rule, and a closure failure.

## 3. One transaction

The entry commits with the run's changes, in the store's one transaction.

- **A run that ends in a declared outcome** commits its changes and its entry together. This meets
  `atomic_with: [sign in]` for every operation.
- **A refusal or a closure failure** discards the run's changes and commits only its entry.

## 4. What changes

| Where | Change |
|---|---|
| Platform ledger template V2 | A new section, C13 · request log. C13-1 asks: does the platform keep a request log for a domain that asks for one? Its options are yes and no. C13-2 asks: how does an entry commit? Its options are with the run's changes, in one transaction, and on its own. Both questions seed `PBST` |
| `local_unsigned` CR_2 | Answers C13-1 yes and C13-2 with the run's changes. `PBST` gains the store `request_log`, of class `append_only_log`, which commits with `domain_records` |
| `signed_federated` CR_2 | Answers C13 as its designer decides |
| `PBST` kind contract | A store may name the store it commits with |
| `DPNP` kind contract and the policy generator | A domain profile that answers C-5 names its request log: who reviews it, and who removes it |
| Runtime | Writes the entry, inside the run's scope, at the end of every run that reaches the domain |
| Run cases | Each case checks the entry its run leaves, and an entry holds no content |

## 5. What it leaves out

- **Reading the log.** The account owner's review is a read operation, which arrives with M7's page.
- **Removing entries.** Account closing waits on X-1.

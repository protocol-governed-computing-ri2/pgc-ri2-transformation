# Design 2b — Domains and Subdomains

This document specifies the two governance levels inside a system: the domain, which holds policy
and releases, and the subdomain, which owns records and bounds each transaction. It states the laws
that keep ownership clear, how one part reads another, and how a subdomain grows into a domain.

## 1. The domain

A domain is the governed unit of business policy. It has:

- one owner, who accepts its changes;
- one ledger, which holds the designer's confirmed answers;
- one policy, which narrows its platform's policy and leaves the platform's declarations as they are;
- one snapshot chain, each release sealed on the one before it.

Construction admits a domain whole, with every subdomain and atomic workflow in it.

**The domain profile says what the domain is.** The machine writes it from the ledger. It declares:

| Field | Holds |
|---|---|
| `subjects` | What the domain covers, in one paragraph |
| `authority_claim` | Whether the domain is an authority of its own, with its basis, or a concern of a named authority |
| `subsystem` | The one subsystem the domain belongs to, in the stakeholder's view |
| `federations` | Each federation that may compose the domain, with the reason its authority allows it |
| `depends_on` | The other domains whose published events or service contracts it uses |

**The domain's constitution (`DPCN`) states its rules, one row each.** It also lists the business
capabilities the domain requires and permits, the facts each operation needs about its caller, the acts
it keeps apart and every disclosure. Construction refuses a workflow whose capability the list leaves
out, and a required capability that no workflow serves.

**A domain that is an authority** decides changes to its own rules. The machine writes its domain
authority artifact (`DPAU`), and every other artifact of the domain names it. **A domain that is a
concern** answers to an authority its platform names. Members under two or more authorities form a
true federation, so the authority claim decides what each federation the domain joins can be.

**A domain names its own subsystem and its own federations.** Each relation is declared by the
child, in its own sealed policy. A manifest lists a domain only after the domain has declared the
federation, and the subsystem grouping comes from the domains' own declarations.

## 2. The subdomain

A subdomain is a bounded part of a domain. It covers one part of the business problem, as a
domain-driven design subdomain does. It also owns the model and the records for that part, as a
bounded context does. PGC uses one name for both roles.

### 2.1 Declaration

The kind `subdomain` (`DPSD`), in the domain policy lane, declares each subdomain. Record types, link
types and workflows refer to it, so it is definitional.

| Field | Required | Holds |
|---|---|---|
| `subdomain` | Yes | Its name, as a word |
| `purpose` | Yes | One sentence: the business it covers |
| `terms` | No | Its vocabulary: each term and what it means |
| `provenance` | Yes | The ledger answers it came from |

### 2.2 Membership

Each member names its one subdomain in a `subdomain` field:

- each record type;
- each relation type;
- each atomic workflow.

A member names its parent, and the subdomain declares only itself. The inspector lists each
subdomain's members.

### 2.3 Default

A small domain has one subdomain. When the designer names none, the generator supplies one named
after the domain. WebWallet names two: identity and wallet.

## 3. Subdomain laws

| Law | Rule | Checked by |
|---|---|---|
| M1 | Each record type, relation type and atomic workflow names exactly one subdomain of its own domain | The kind definitions |
| M2 | An atomic workflow's `affects` names only record types of its own subdomain | The workflow definition, then the state operations at run time |
| M3 | A relation type's two ends are record types of the link's own subdomain | The relation type definition |
| K11 | Each move a record type lists belongs to a workflow that claims it, in the record type's subdomain | Construction, then the state operations at run time |
| M5 | An atomic workflow declares every record type it reads, in `affects` or `reads` | The workflow definition, then `READ_RECORD` at run time |
| M6 | A term has one meaning in its subdomain | Construction |

**M2 makes the subdomain a transaction boundary.** A run requests changes only to its own
subdomain's record types, and the state operations apply only those. So each transaction stays
inside one subdomain.

**M3 keeps each change inside its subdomain.** Either end of a link may be removed, and a link whose
ends sat in two subdomains would let a run in one change the other. A relation across subdomains
uses a reference field (section 4).

**K11 ties the authority to change a record to its ownership.** One atomic workflow owns each
transition, and it belongs to the record type's subdomain. The record type names no workflow, because
policy never names behavior. `UPDATE_RECORD` checks that the calling
workflow owns the transition it requests.

## 4. References across subdomains

A field may hold a reference to a record of a named record type:

```yaml
user: {type: reference, of: web_wallet::DPRT_USER}
```

- A reference may point into another subdomain. Across domains, the owner publishes the identifier's
  type, and nobody follows the reference.
- A reference locates a record. Access comes from a declared read or a projection.
- **A reference stays as it was written.** When its target is deleted, the reference names a
  deleted record, and the target's removal leaves every other record as it was.
- Integrity across subdomains is eventual. The subdomain that holds the reference learns of a change
  to the target through an event, and its own atomic workflow decides what to do.

## 5. Reads and projections

| Reader and source | How the reader reads |
|---|---|
| Same subdomain | A declared read |
| Another subdomain of the same domain | A declared read. The inspector lists it as a dependency between the subdomains |
| Another domain | A projection the reader keeps |

**Every read is declared.** `READ_RECORD` grants a run the record types its workflow changes under
`affects`, and the further record types it lists in `reads`, and refuses every other read.

**A projection is a record type of the reading subdomain.** It declares:

- `projects`: the published events that feed it;
- `freshness`: the bound within which it may lag its source. A workflow may demand fresher.

An atomic workflow of the reading subdomain keeps it, started by those events. Only that subdomain's
workflows change it. The owning domain stays the authority for the facts it copies. A consent
projection also follows its action's stale-consent policy (design 2a §6).

**Watch the declared reads.** When most atomic workflows read most record types of other subdomains,
the subdomains are cut wrong. Merge them or cut them again.

## 6. Promotion to a domain

A subdomain becomes a domain when it needs its own owner, release cycle, regulator or placement.

1. The subdomain's artifacts move into a new domain's ledger.
2. The new domain's genesis maps each old identity to its new one.
3. Declared reads into the promoted subdomain become projections.
4. Events between the two become events between federation members, under a manifest.
5. The new domain names its subsystem and the federations that may compose it.

The record model stays the same. M2 and M3 already kept the subdomain's transactions and links to
itself, so promotion moves a boundary that already existed.

## 7. Example: web_wallet

web_wallet is built as two subdomains.

| Subdomain | Record types | Atomic workflows |
|---|---|---|
| identity | user | enroll user, forget user |
| wallet | wallet | open BTC, ETH and USD wallets, open wallet, close wallets, list wallets, list my wallets |

How the cut shows:

- A wallet names its user through a reference field. Every link stays inside one subdomain, as M3
  requires.
- Each workflow that opens a wallet declares its read of the user, and checks through `READ_RECORD` that
  the user exists.
- Enroll user announces `USER_ENROLLED`, and three workflows of the other subdomain each open a wallet on
  it, under a grant of their own.
- Forget user erases the user's link to the person. Its event starts close wallets, which closes the
  wallets in a run of its own.

What the example proves:

- M3 turns a relation across subdomains into a reference.
- A change across subdomains travels as an event, and each side commits on its own.

## 8. Open questions

1. Does a subdomain's `terms` replace the domain's terms, or add to them?
2. Where does a system declare its subsystems and the capabilities its stakeholders expect of each?

## 9. Invariants

1. Each domain has one owner, one ledger, one policy and one snapshot chain, and construction admits
   it whole.
2. Each domain belongs to exactly one subsystem, and names it in its own profile.
3. A domain joins only the federations its own profile names.
4. Each record type, relation type and atomic workflow belongs to exactly one subdomain.
5. A run changes only its own subdomain's record types.
6. A link's two ends sit in its own subdomain.
7. One atomic workflow owns each transition, and it belongs to the record type's subdomain.
8. Every read is declared.
9. Across domains, a subdomain reads only its own projections.
10. A reference stays as it was written when its target goes.
11. Storage choices keep ownership where the subdomain declares it.

# COHERENCE_LAWS

The coherence laws every design meets, as data. `../ARCHITECTURE.md` §5 explains each one and its
home. The regression measures the laws against this list (`tools/tests/measures.py`).

Each law names where it stops a defect: at the `ledger`, at `construction` or at the `runtime`. A
law stops at the ledger when the ledger checker refuses the defect before anything is generated.

A planted defect proves a law when its case name starts with the law, as in `K1: …`, or when what
it `makes` ends with the law in brackets, as in `… (K5)`.

## Machine block

```yaml
laws:
  - {law: S1, rule: "Each object type declares one identity, which no mutable field can alter", stops_at: ledger}
  - {law: S2, rule: "Each field has a type from a closed list", stops_at: ledger}
  - {law: S3, rule: "Each link joins two declared object types and states its cardinality", stops_at: ledger}
  - {law: S4, rule: "Each state is reachable from an initial state, and each non-final state has a way out", stops_at: ledger}
  - {law: K1, rule: "An operation takes only fields of what it changes, or the records it names", stops_at: ledger}
  - {law: K2, rule: "Each state change is a declared transition", stops_at: ledger}
  - {law: K3, rule: "Every outcome has a result class", stops_at: ledger}
  - {law: K4, rule: "An optional input states its value when empty", stops_at: ledger}
  - {law: K5, rule: "Every change has a capability bound behind it", stops_at: ledger}
  - {law: K6, rule: "An operation's changes commit as one whole", stops_at: runtime}
  - {law: K7, rule: "A binding places a record-keeping operation in the domain's records, the store its side effect declares", stops_at: ledger}
  - {law: K8, rule: "An operation never declares a refusal that another of its refusals always answers first", stops_at: ledger}
  - {law: G1, rule: "Each operation names who may call it, and each object type names its owner field", stops_at: ledger}
  - {law: G2, rule: "The domain owner holds a domain role, never a platform role", stops_at: construction}
  - {law: G3, rule: "An operation on a record checks that the caller owns that record", stops_at: runtime}
  - {law: S8, rule: "A reference field names the object type it refers to, and only a reference field names one", stops_at: ledger}
  - {law: M1, rule: "Each object type, link type and workflow names one subdomain of its own domain", stops_at: ledger}
  - {law: M2, rule: "A workflow changes only its own subdomain's record types", stops_at: ledger}
  - {law: M3, rule: "A link joins object types of its own subdomain", stops_at: ledger}
  - {law: M4, rule: "Each transition belongs to a workflow of its record type's subdomain", stops_at: ledger}
  - {law: M5, rule: "A workflow declares every record type it reads, each of its own domain, and the runtime refuses any other read", stops_at: ledger}
  - {law: M6, rule: "A term has one meaning in its subdomain", stops_at: construction}
  - {law: A1, rule: "Each capability contract serves one workflow", stops_at: construction}
  - {law: N1, rule: "A name mirrors the reference it rests on: a workflow's ingress and egress carry its name, a capability its contract's, a binding its capability's, and a check contract its workflow's", stops_at: construction}
  - {law: E1, rule: "Each workflow announces exactly one event, and an event that carries nothing takes the name of one of its outcomes", stops_at: ledger}
```

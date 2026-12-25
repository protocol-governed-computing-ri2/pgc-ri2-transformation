# Link shapes and aggregates

This note works out the link half of the vocabulary: every link between kinds, with its target,
its count and its inverse, and every aggregate, with its members and their counts. It is stage A2
of wave 0 in `MODEL_REALIGNMENT_PLAN.md`, and it drafts the structures of design 1a §2.6. It changes
no artifact.

## 1. Method

The note reads the same 424 artifacts as the atom census (`ATOM_CENSUS.md`), through the
inspector's declared reads. It compares two sources:

- **Declared links:** every field in the 45 kind contracts whose value names another declaration.
- **Observed links:** every value in the 424 declarations that names another artifact. For each
  link, it counts how many targets each source names, and how many sources reach each target: the
  inverse.

## 2. Five ways a link is written today

| Way | Example | Checks it gets | Links found |
|---|---|---|---|
| **Typed reference**: a reference with a target kind | `DBWF.ingress` names a `transport_ingress` | Construction resolves the target and checks its kind | 37 links in use |
| **Untyped identity**: an identity with no target kind | `DBWF.requests[].contract` names a service contract in another domain | Resolution only, with no kind check | 5 links, all to service contracts, all able to cross domains |
| **Word**: a plain name that matches another declaration's name | `DESB` grants name actors by word. A lifecycle names its decider by operation word | Only the rules that compare the names | 7 links, 130 values |
| **Text** | `DBAC.signs_in_through` names another member's service contract | None from the shape | 1 link, 2 values |
| **A value's type**, in the field language | An input typed `reference of DPOT_USER` | The field language checks the value's type | 5 links, in 68 declarations |

The first four join declarations to declarations. The fifth says what kind of record a value
refers to, which is a different relation: a value's type, not a link between declarations.

## 3. Links between declarations

"Declared" is what the kind contract says. "Observed" is what the 424 artifacts do. The inverse
column counts, for each target, how many sources reach it.

### Typed references and untyped identities

| From | Field | To | Declared | Observed per source | Observed inverse |
|---|---|---|---|---|---|
| `DBWF` | `ingress` | `DBTI` | Exactly one | Exactly one | **Exactly one**, undeclared |
| `DBWF` | `egress` | `DBTE` | Exactly one | Exactly one | **Exactly one**, undeclared |
| `DBWF` | `announces` | `DBEV` | **Optional list** | **Exactly one** (rule E1) | **Exactly one**, undeclared |
| `DBWF` | `subdomain` | `DPSD` | Exactly one | Exactly one | One or more |
| `DBWF` | `steps[].contract` | `DBCC` | Optional, per step | 0 to 3 per workflow | **Exactly one**, undeclared |
| `DBWF` | `steps[].state` | `PBSW` | Optional, per step | 0 to 2 | Any |
| `DBWF` | `steps[].record_type`, `intent.affects[].target`, `intent.reads` | `DPOT` | Optional | Any | Any |
| `DBWF` | `steps[].ask` | `DBSC` | **Untyped identity** | At most one | At most one |
| `DBWF` | `requests[].contract` | `DBSC` | **Untyped identity** | At most one | Any |
| `DBCT`, `DBCS` | `realizes` | `DBCC` | Exactly one | Exactly one | **At most one**: 13 check contracts have no realization |
| `DERB` | `capability` | `DBCT` or `DBCS` | Exactly one, of two kinds | Exactly one | **Exactly one**, undeclared |
| `PERB` | `capability` | `PBCS` | Exactly one | Exactly one | Exactly one |
| `DBTI` | `paths[].service.contract` | `DBSC` | Typed reference | 0 to 2 per ingress | **Exactly one**: each service contract has one answering workflow |
| `DBTI` | `paths[].reply.contract` | `DBSC` | **Untyped identity** | 0 to 3 | Any |
| `DBTI` | `paths[].event.event` | `DBEV` | Typed reference | 0 to 2 | 0 to 3 |
| `DBTI` | `paths[].deadline.record` | `DPOT` | Typed reference | At most one | At most one |
| `DESB` | `workflow` | `DBWF` | Exactly one | Exactly one | **Exactly one**, undeclared |
| `DESB` | `grants[].service.contract` | `DBSC` | Typed reference | 0 to 2 | Exactly one |
| `DESB` | `grants[].reply.contract` | `DBSC` | **Untyped identity** | 0 to 3 | Any |
| `DESB` | `grants[].event.event`, `grants[].deadline.record` | `DBEV`, `DPOT` | Typed reference | As the ingress paths | As the ingress paths |
| `DPOT` | `subdomain` | `DPSD` | Exactly one | Exactly one | Any: two subdomains hold none |
| `DBSC` | `rule.constitution` | `DPCN` | Exactly one | Exactly one | Any |
| `FPMF` | `requests[].contract` | `DBSC` | **Untyped identity** | 7 in one manifest | **Exactly one**: each crossing contract is listed once |
| `FPMF` | `federation` | `FPNP` | Exactly one | Exactly one | Exactly one |
| `DPAU`, `PPAU` | `constituted_by` | `PPAU` | Exactly one, or at most one at the root | As declared | Any |
| `PPNP` | `refers_to.*` | `PPAD`, `PPEP`, `PPKV`, `PPEC` | Exactly one each | Exactly one | Exactly one |
| `PPKV` | `registry[].contract` | `PPKC` | List | 45 | Exactly one |
| `PBRO` | `reads` | `PPPJ` | One or more | 1 to 3 | Any |

### Links written as words or text

| From | Field | Names | Values | What the name stands for |
|---|---|---|---|---|
| `DESB` | `grants[].command.actors` | An actor, by its word | 49 | Who may start the workflow |
| `DESB` | `grants[].service.from` | A member actor, by its word | 7 | Which member may make the request |
| `DPOT` | `lifecycle.transitions[].by` | An atomic workflow, by its operation word | 34 | Which decision takes the transition |
| `DPOT` | `fields[].erased_by` | An atomic workflow, by its operation word | 6 | Which decision erases the field |
| `DPCN` | `conditions[].operation` | An atomic workflow, by its operation word | 18 | Which workflow a rule governs |
| `FPMF` | `members[].domain`, `requests[].caller` | A domain, by its name | 11 | Who is a member, and who calls |
| `DBWF` | `requests[].on` | One of the workflow's own outcomes | 5 | Which outcome sends the request |
| `DBAC` | `signs_in_through` | A service contract in another domain, **as text** | 2 | How the platform identifies a person |

### Declared links that no artifact uses

`DESB` grant conditions (`refuses_when.constitution`, `on_record[].object_type`), a domain's
dependence on another's surface (`DPNP.depends_on[].surface`), `DPNP.authority_claim.concern_of`,
`PPAU.relations.beside`, `PPNP.derives_from`, `PBCS.calls`, and every link of `DPLT` and `PBCT`,
which have no artifacts. These are gaps in the examples, as the census found for the two kinds.

## 4. Aggregates

Observed counts across the 44 atomic workflows, 5 domains and 1 federation.

| Aggregate | Member | Count observed | Notes |
|---|---|---|---|
| **Atomic workflow** | Workflow | Exactly one | |
| | Ingress, egress, event | Exactly one each | Each serves its workflow alone |
| | Service contracts it answers | 0 to 2 | `SEND_NOTICE` answers two |
| | Component contracts | 0 to 3 | 30 workflows have none, 9 one, 4 two, 1 three |
| | Transforms and side effects | 0 to 2 | Each realizes one of the workflow's contracts |
| | Outside its membership | | One security binding, one runtime binding per transform or side effect, and the actors that call it |
| **Interaction atom** | Start path, in the receiver's ingress | Exactly one | |
| | Grant, in the receiver's security binding | Exactly one | A rule pairs it with the path by value |
| | Source port | Exactly one | Or an actor, or a state atom's lifecycle state for a deadline |
| | Manifest entry | Exactly one when it crosses domains, none otherwise | 15 crossings, all listed |
| **Subdomain** | Subdomain | Exactly one | |
| | Atomic workflows | 1 to 18 | |
| | State atoms | 0 to 4 | |
| **Domain release** | Profile, constitution, authority | Exactly one each | All five domains claim their own authority |
| | Subdomains | 1 or 2 | |
| | Actors | 1 to 6 | |
| | Atomic workflows | 1 to 18 | |
| | Service contracts | 0 to 3 | |
| **Federation composition** | Profile, manifest | Exactly one each | |
| | Members | 4 | |
| | Requests between members | 7 | |
| | Event subscriptions between members | 0 | No event crosses between members yet |

## 5. Findings

| # | Finding | What it asks of the canonical vocabulary |
|---|---|---|
| S1 | **Seven inverses hold everywhere and are declared nowhere.** Each ingress, egress, event, component contract, security binding and bound capability serves exactly one source. Each service contract has exactly one answering workflow | Declare each inverse on its link. "Serves it alone" then becomes one shape construction checks |
| S2 | **Some counts live in rules, not in shapes.** A workflow's `announces` is declared as an optional list, and rule E1 makes it exactly one | Declare the count on the link, and let the shape rule enforce it |
| S3 | **Links that may cross domains are untyped.** All five untyped identities name a service contract, and each can cross into another domain. The same target is a typed reference when the ingress or the grant names it in its own domain | Give the vocabulary a typed link that crosses domains: its target kind, and the member it resolves through, by way of the manifest |
| S4 | **Many links that govern authority are words.** Who may start a workflow, which member may ask, which decision takes a transition, which decision erases a field, and which workflow a rule governs: 114 values, all names | Make each a typed link to its target kind, resolved within its namespace |
| S5 | **How the platform identifies a person sits in text.** `signs_in_through` names another member's service contract as free text | Make it a typed link that crosses domains (S3). It belongs to the security facet of binding (matrix Q4) |
| S6 | **An interaction atom is held together by a rule.** The security binding's contract pairs each grant with an ingress path by comparing values | Declare the interaction atom as an aggregate: one path, one grant, one source, and one manifest entry when it crosses |
| S7 | **A component contract has at most one realization, and 13 have none.** The 13 are check contracts, which the condition evaluator decides | Make the inverse of *realizes* exactly one, with the platform's evaluator declared once as the realization of every check contract |
| S8 | **RI-2's data settles the component-contract count.** 30 of 44 workflows call no component contract | The atomic workflow's shape lists component contracts as zero or more, unless the owner rules otherwise (design 1a §6.1) |
| S9 | **A value's type is a second kind of link.** Inputs, outputs, event carries and record fields name record types through the field language | Keep the two families apart: links between declarations, and the types of values |

## 6. Next

Stage A3 gives each kind its level and rules on the lane exceptions. Stage A6 then writes these
link shapes and aggregates into the draft canonical vocabulary, with RI-2's codes mapped onto it.

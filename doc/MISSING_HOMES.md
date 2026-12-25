# What the vocabulary cannot yet say

This note looks for decisions the model needs and no kind can carry. It covers three: evidence
obligations, rules that span record types, and a federation's own rules. It is stage A5 of wave 0
in `MODEL_REALIGNMENT_PLAN.md`. It reads the same 424 artifacts as the atom census, the store's
execution records, and the `web` federation's dossier. It changes no artifact.

## 1. Evidence obligations, worked through one workflow

Mail's `SEND_NOTICE` takes a request from Contacts, asks Contacts for the person's current address
(`DBSC_ADDRESS`), and sends the notice through the mail server. The store holds 54 execution
records of it.

| Resulting state | Runs | What the record's path shows |
|---|---:|---|
| `notice_sent`, accepted | 43 | The address step answered `address_given`. The send step names its contract, its component's digest, the platform door it used, its fuel and its outcome. A digest of the mail server's answer is among the captured inputs |
| `no_address`, unavailable | 5 | The address step answered `no_reply`. Nothing was sent |
| `refused` | 4 | No step ran. The grant's rules are recorded as results |
| `notice_uncertain`, unavailable | 2 | The send step ran, and the mail server's answer was lost |

### The claims, tested

A claim is settled for a verifier when what the verifier may see tells the cases apart (design 1a
§10).

| # | Claim | Verifier | What settles it | Settled? |
|---|---|---|---|---|
| E1 | The mail server accepted the notice | Contacts, through the reply | The reply outcome `notice_sent` | Yes |
| | | The operator, through the execution record | The resulting state, the send step's outcome and component, and the captured answer | Yes |
| E2 | The person received the notice | Anyone | Nothing. No record holds a receipt | **No.** The platform claims acceptance only, which is correct |
| E3 | Why no address was available | Contacts, through the reply | The reply says `no_address` for three different causes: Contacts refused, Contacts found no pending notice, or Contacts never answered | **No**, from the reply alone |
| | | The operator | The address step's outcome in the path | Yes |
| E4 | The run was authorized | The operator | The grant's rules and their results, the role, and the principal as a keyed digest | Yes. The principal stays private: readers see a reference, not the person |
| E5 | Which request caused this notice | The operator | The `cause` digest leads to the causing record | Yes through the chain. The record's own `trigger` says `event` for a queued service request, because the field allows only command, event and deadline, while ingress has five triggers |
| E6 | The evidence reveals no private input | Every reader | `NOTICE_SENT` carries no fields. The execution record holds digests of its inputs, never the values | Yes |

**RI-2 already models one consequence of missing proof.** When the mail server's answer is lost,
the run ends `notice_uncertain`, and Contacts' `MARK_NOTICE_UNCERTAIN` takes over. A missing proof
becomes a declared outcome, with a declared next step. That is the pattern to generalize.

### The obligation as data

Each obligation attaches to the source port whose outcome it concerns (design 1a §2.7). A draft
shape, for E1:

| Field | Value |
|---|---|
| Obligation | `notice_accepted` |
| At | `SEND_NOTICE`, outcome `notice_sent`: its egress, and its event |
| Claim | The mail server accepted the notice for this person |
| Records | The execution record's `resulting_state`, the send step's `outcome` and `component`, and the captured answer |
| Verifiers | Contacts, through the reply. The operator, through the execution record |
| When proof is missing | The run ends `notice_uncertain`, and the caller's uncertain path follows |

The shape needs two things the vocabulary lacks today. First, its records name fields of execution
records, which are level 0 kinds the vocabulary does not list (stage A3, LV3). The record field
classification (`PPEC`) already names those record types and classifies each of their fields, so
the targets exist. Second, the obligation needs a kind to live in. It belongs to the **evidence
facet of the binding lane**, which design 1a §2.6 leaves open on both roads.

## 2. Rules that span record types

Shop holds four record types: customer, item, unit and order. An order names a customer and a unit,
and a unit names an item. Shop's constitution holds three rules, each a check on one request's
input. **No rule anywhere states an invariant across two record types.** Each one RI-2 relies on is
written as something smaller.

| # | Invariant | Where it lives today | How |
|---|---|---|---|
| R1 | Every unit belongs to one item that exists | The unit's `item` field | A required reference |
| R2 | Every order names one customer and one unit | The order's `customer` and `unit` fields | Required references |
| R3 | A unit sits in at most one live order | Nowhere as one rule | The order's `unit` field is unique within the service, and cancelling or expiring an order deletes it, which frees the unit |
| R4 | An order is placed only for a stocked unit | `PLACE_ORDER`'s read step | The step ends `refused_unit_not_stocked` when the unit is missing |
| R5 | The customer owns the order | The order's `object_owner` | A declared owner field |
| R6 | When a user is forgotten, their wallets are dealt with | Nowhere | A wallet, in the Wallet subdomain, names its user in the Identity subdomain. `FORGET_USER` changes the user alone |

R3 holds only because two separate declarations happen to combine. No check confirms that they
achieve it, and a change to either could break it unnoticed. R6 is a consequence across two
subdomains, with no owner. RI-2's examples hold no rule about counts or totals across records,
such as "at most three open orders per customer", and no field could express one.

**Proposal.** State each invariant across state atoms once, as a structural condition of its
subdomain, in the domain's constitution (stage A4). Construction then checks that the fields and
workflows achieve it. A consequence across subdomains, such as R6, becomes an obligation rule of the
domain, discharged by an interaction.

## 3. A federation's own rules

The federation ledger asks four questions: what the federation is and who stewards it, which
releases it composes, which events members take from one another, and which services they may ask.
None asks about an obligation that spans members.

**Forgetting a person shows the gap.** When Contacts forgets a contact, `FORGET_CONTACT` asks Wallet
to forget the person (`DBSC_FORGET`, queued). Contacts declares no path for Wallet's reply. So:

- No member and no federation rule says that a forgotten person must be forgotten in every member.
- Nobody learns whether Wallet forgot them. Wallet's reply reaches no workflow.
- The claim "this person is forgotten across the federation" has no verifier, and no records join
  the members' evidence to settle it.

**Proposal.** Give the federation a rule kind of its own, and a ledger question that fills it. Each
federation obligation names the members it binds, the interactions that discharge it, the evidence
that settles it and the role that answers for it. This is matrix Q2. Federation closure (I-24) then
checks that every such obligation has a home.

## 4. Summary

| # | Missing home | Proposal |
|---|---|---|
| M1 | An evidence obligation: claim, records, verifiers, and what follows when proof is missing | A kind in the evidence facet of the binding lane, attached to source ports |
| M2 | Level 0 kinds for obligations to point at | Name the record types `PPEC` already classifies as level 0 kinds (stage A3) |
| M3 | A record's trigger, in the ingress's own terms | Let the record's `trigger` take all five triggers: command, event, deadline, service request and reply |
| M4 | An invariant across a subdomain's state atoms | A structural condition of the subdomain, in the domain constitution |
| M5 | A consequence across subdomains | An obligation rule of the domain, discharged by an interaction |
| M6 | An obligation across federation members | A federation rule kind, and a ledger question to fill it |

## 5. Decisions for the owner

| # | Question | Recommendation |
|---|---|---|
| 1 | Does the evidence facet of binding get its own kind, one per domain? | Yes. It fills the open facet and gives Q1 its home |
| 2 | May a missing proof always be a declared outcome, as `notice_uncertain` is? | Yes, as the default consequence |
| 3 | Does the record's `trigger` take all five triggers? | Yes |
| 4 | Are invariants across record types stated as structural conditions of their subdomain? | Yes |
| 5 | What happens to a forgotten user's wallets (R6)? | The owner rules. The model needs only that the rule exists and has an owner |
| 6 | Does a federation get a rule kind and a ledger question for obligations across members? | Yes |
| 7 | Must a forgotten person be forgotten in every member, and who checks it? | The owner rules, then states it as the first federation obligation |

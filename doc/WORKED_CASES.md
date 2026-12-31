# Worked cases

Five small cases show how RI-2 applies the standard's rules.

## 1. Registering a user and opening a wallet

An online services system offers financial services, among other things. One provider operates
WebWallet: people register, a reviewer accepts or rejects each applicant, and an accepted user who
supplies a valid public key opens a digital wallet.

WebWallet divides its work between two subdomains. **Identity** manages registration and review.
**Wallet** manages accounts. The figure follows Identity down to three of its atomic workflows.

```mermaid
flowchart TB
    subgraph system["System — Online services"]
        subgraph finance["Subsystem — Financial services (a view)"]
            subgraph domain["Domain — WebWallet"]
                subgraph identity["Subdomain — Identity"]
                    register(["Register user"])
                    accept(["Accept user"])
                    reject(["Reject user"])
                end
                wallet["Subdomain — Wallet"]
            end
        end
    end
    style system fill:#EDF3FC,stroke:#385A89,color:#162F52
    style finance fill:#F7FBFC,stroke:#306875,color:#123F48,stroke-dasharray: 6 4
    style domain fill:#C4E4DC,stroke:#216756,color:#123E34
    style identity fill:#FAF0D4,stroke:#946014,color:#593B09
    classDef workflow fill:#194B47,stroke:#123D39,color:#FFFFFF
    class register,accept,reject workflow
    style wallet fill:#FAF0D4,stroke:#946014,color:#593B09
```

**Figure 1.** The dashed region is the stakeholder's subsystem. It groups WebWallet for people, and
governance reads the domain directly. Identity and Wallet are sibling subdomains of WebWallet. The
three rounded shapes are atomic workflows, each with its own business responsibility. Position
alone carries meaning: it shows containment.

Apply the failure test to two points in this example.

**Acceptance and account opening commit separately.** When the public key is invalid, the
applicant still passed the review. Identity commits the acceptance and announces it. Wallet then
refuses to open the account, and the acceptance stands.

**Registration needs one transaction.** WebWallet creates a user, reserves the email address
through a unique fingerprint, issues a handle and links both to the user. A handle is the public
name the service gives the user. If the last link fails, an orphaned reservation would block the
person's next attempt. So Identity owns all five record types, and the registration workflow calls
`CREATE_RECORD` five times inside one transaction. The platform commits all five records together.

The same split holds at a larger scale. In a national health care system, a primary care
subsystem may group many providers' domains. Each provider governs its own domain under its own
authority. A federation connects those domains by referring to their sealed releases and naming the
interactions it permits.

## 2. Two subdomains of web_wallet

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

## 3. Two reviewers decide the same case

Two reviewers read user `U17` at revision 6, in `awaiting_review`. One accepts and the other
rejects.

1. Both runs call `READ_RECORD`, and receive revision 6.
2. Each calls `UPDATE_RECORD` with its own transition and expected revision 6.
3. The acceptance commits first. `U17` moves to revision 7, in `accepted`.
4. The rejection's commit finds revision 7, and the store refuses it. The platform runs `REJECT_USER`
   again, which finds `U17` outside `awaiting_review` and ends refused.

The losing run leaves the winning decision and its grounds as they are. The revision check and the
change form one indivisible commit decision, and a retry decides again against the current state.

## 4. Two registrations claim the same email address

Both runs may find no matching fingerprint. No record exists yet, so there is no revision to
compare. The platform enforces uniqueness at commit, so only one registration succeeds, and the
loser discards all its changes.

The same principle covers any decision that rests on a collection, a count or the absence of a
link. The binding protects the condition the decision depends on, as well as the records the run
writes.

## 5. An order that waits

An order in `web_shop` passes through `ordered`, `paid`, `picked` and `shipped`. Shipping waits for the
pick, and an order left unpaid for an hour expires.

```yaml
# web_shop::DBWF_SHIP_ORDER
declaration:
  TI:
    - path: event_order_paid
      event:
        event: "web_shop::DBWF_PAY_ORDER#EV/order_paid"
        inputs:
          - {input: order, carried: order}
        when:
          carried: order
          in: [picked]
          otherwise:
            - {in: [paid], answer: later_path, reason: "the warehouse has yet to pick the order, and its pick ships it"}
            - {in: [shipped], answer: no_longer_matters, reason: the order has already shipped}
  GS:
    - {path: event_order_paid, reason: a picked order that is paid for needs nothing more to ship}

# web_shop::DBWF_EXPIRE_ORDER
declaration:
  TI:
    - path: deadline_order_ordered
      deadline:
        record: web_shop::DPRT_ORDER
        state: ordered
        after: 3600
        inputs:
          - {input: order, from: record}
  GS:
    - {path: deadline_order_ordered, reason: a unit no shopper pays for goes back on the shelf for the next customer}
```

A payment reaches shipping while the order stands paid, so its delivery settles as `not_taken`. A pick
reaches it while the order stands picked, so the order ships at once.

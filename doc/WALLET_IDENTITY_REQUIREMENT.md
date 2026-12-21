# PGC — Wallet Identity Management

`web_wallet` knows each person by a financial identity, the User_ID, and never by who they are.
`web_contacts` knows who they are, by the Contact_ID, and never which wallet they hold. One
registry, owned by the Identity subdomain of `web_wallet`, links the two.

## 1. Two identifiers

| Identifier | Owner | Purpose | Who sees it |
|---|---|---|---|
| Contact_ID | `web_contacts` | General-purpose identification of a person | `web_contacts`, and Identity at enrollment, resolution and forget |
| User_ID | `web_wallet.Identity` | Secured financial identity of a wallet user | Identity and Wallet |

Identity receives the Contact_ID only as `web_contacts`' reference for `web_wallet`: an opaque
value that no other member shares. `web_contacts` alone maps that reference back to the contact.

## 2. Requirements

- A wallet user is a registered `web_contacts` contact who asks for a wallet and passes KYC.
- `web_contacts` alone keeps personal profiles and KYC evidence.
- Identity gives each wallet user one User_ID. The User_ID is cryptographically random, opaque and
  immutable, and Identity works it out from no personal detail.
- One contact holds at most one User_ID. One User_ID may hold several wallet addresses.
- Identity alone keeps the Contact_ID–User_ID link. `web_contacts` and Wallet never copy it.
- Identity reveals the link only to an explicitly authorized workflow.
- An identifier grants no authority. Each call still needs its own authorization.
- Identity pseudonymizes the wallet user, and the link keeps them identifiable. The User_ID is
  therefore personal data, and the erasure rules of section 5 apply to it.

## 3. Registries

| Registry | Owner | Keeps |
|---|---|---|
| Contact | `web_contacts` | Contact_ID, personal profile, KYC status and evidence |
| Identity | `web_wallet.Identity` | Contact_ID, User_ID, identity status |
| Wallet | `web_wallet.Wallet` | User_ID, wallet addresses |

## 4. Governed interaction

1. **KYC.** `web_contacts` runs KYC and keeps its evidence. When KYC accepts a contact who asked
   for a wallet, `web_contacts` publishes an enrollment event. The event carries the Contact_ID
   and nothing else.
2. **Enrollment.** Identity subscribes to the enrollment event. It generates a User_ID, keeps the
   link and announces the new User_ID to Wallet. The announcement carries the User_ID and nothing
   else. Enrollment is idempotent: a repeated event for an enrolled contact returns the existing
   User_ID and announces nothing.
3. **Wallet opening.** Wallet opens the wallet under the User_ID and announces the opening with
   the User_ID. Identity resolves it to the Contact_ID and tells `web_contacts` that the contact's
   wallet opened. That message carries the Contact_ID and no User_ID or address. `web_contacts`
   then asks `web_mail_client` to send the notice.
4. **Each later visit.** The person signs in to `web_contacts`, which authenticates them as a
   Contact_ID. An explicitly authorized Identity workflow resolves that Contact_ID to the User_ID
   for the visit. Wallet workflows then act on the User_ID alone. Until login arrives, the
   platform takes the signed-in name on trust, as every member does today.
5. **Wallet management.** Wallet workflows act on the User_ID alone. They never read the
   Contact_ID, a personal profile or KYC evidence.

## 5. Forget

`web_contacts` forgets a contact and publishes the forget with the Contact_ID. Identity deletes
the link and moves the identity to `forgotten`. Wallet keeps the User_ID and its addresses, which
now point to nobody. A person who returns registers as a new contact and gets a new User_ID.

## 6. Architectural invariants

- One subdomain owns each record type. Identity owns the link, and Wallet owns the addresses.
- Each atomic workflow declares every read, and every event subscription names its authorization.
- Only Identity's own workflows read the link. A Wallet workflow may read a User_ID to check that
  it exists, and never reads the link.
- No workflow holds ambient authority, and no run reads another subdomain's state without a
  declared read.
- Events and public responses carry the Contact_ID and the User_ID only as sections 4 and 5 state,
  and never together outside Identity.

## 7. Enforcement

**RI-2 enforces the separation for every run today.** `READ_RECORD` refuses any read a workflow
leaves undeclared, and law M2 keeps each run's changes inside its own subdomain. The domain's
review of declared reads keeps Wallet away from the link.

**The platform must close three gaps,** because they hold for every domain alike:

| Gap | Today | Platform requirement |
|---|---|---|
| Persistence | Both subdomains share one store | The store keeps each record type's records apart, and a reader reaches them only with standing for that record type |
| Inspection | Reader standing covers the whole platform | The profile grants standing per domain and per record type |
| Execution traces | A request binding keeps its plain values | A trace keeps an identifier's keyed digest, never its plain value |

These gaps go to the platform ledger. `web_wallet` proceeds while the platform closes them.

## 8. When Identity becomes a domain

Identity stays a subdomain of `web_wallet` while it serves only `web_wallet`. It becomes a domain
of its own when a second domain, such as `web_shop`, needs a pseudonymous identity, or when
Identity needs its own owner or regulator. The promotion then follows the design's promotion
rules, and Identity gives each domain it serves its own User_ID, so no two domains can match their
records. `web_wallet` keeps the User_IDs it already holds.

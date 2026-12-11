# Tracer: web_wallet Through Slices 2b, 2c, 3 and 4

Working document for step 0 of `PLAN_SLICE_2A.md`. Delete it with the plan.

Slice 2a fixes the contract shape that every later slice builds on. This tracer writes web_wallet's
contracts for each later slice by hand, and checks them against 2a's fields. Nothing here is
generated, sealed or run. Each gap it finds becomes a field in 2a's step 1, so the genesis reseals
once.

## 1. web_wallet today

| Subdomain | Record types | Atoms |
|---|---|---|
| identity | `user` (`awaiting_review`, `accepted`, `rejected`), `email_fingerprint`, `issued_handle`; links `claims`, `holds_handle` | `register_new_user`, `accept_user`, `reject_user`, `list_users` |
| wallet | `eth_account` (`active`), with a `user` reference that is unique within the service | `create_wallet` |

- `create_wallet` takes `user` and `public_key` from its request. It reads `user` across subdomains
  and refuses unless the user is `accepted`.
- Each event carries record identifiers as plain text: `user_accepted` carries `user: {holds: text}`.
- Each intent input holds `text`, including `user`, which names a record.

## 2. Case 2b: an accepted user gets a wallet

`accept_user`'s event starts `create_wallet`. The officer's sign-off is the only request.

```yaml
# web_wallet::DBEV_USER_ACCEPTED
declaration:
  event: user_accepted
  meaning: A compliance officer accepted a user who awaited review.
  subject: user
  carries:
    user: {holds: reference, of: web_wallet::DPOT_USER, fields: [public_key]}

# web_wallet::DBTI_CREATE_WALLET
declaration:
  paths:
    - command:
        operation_identity: web_wallet.create_wallet
        authorization: {when: "actor.name != ''", refuses_with: "Wallets are not available.", checked: before_the_entries}
        normalization:
          - {input: user, from: "the user's id"}
          - {input: public_key, from: "the user's public key, in hexadecimal"}
    - event:
        event: web_wallet::DBEV_USER_ACCEPTED
        authorized_by: web_wallet::DPCN_WEB_WALLET#accepted_users_get_a_wallet
        inputs:
          - {input: user, from: user}
          - {input: public_key, from: user.public_key}

# web_wallet::DBWF_CREATE_WALLET, intent only
intent:
  operation: create_wallet
  inputs:
    user: {required: true, holds: reference, of: web_wallet::DPOT_USER}
    public_key: {required: true, holds: text}
  key: user
```

**What fits:** `subject`, `meaning`, typed `carries` and the `command` path carry over
unchanged.

**Gaps:**
- **G1.** `create_wallet` needs `public_key`, and a reference alone does not supply it. The event
  must carry the field's value with the reference: `fields: [public_key]`. The run copies the
  values at commit, so every listener sees the fact as it was. The pattern is event-carried state
  transfer.
- **G2.** The event path's input map must reach a carried field: `from: user.public_key`.
- **G3.** `intent.key` must name an input that references a record type, so intent inputs need the
  typed reference that carried values get: `{holds: reference, of: <DPOT>}`.
- web_wallet itself changes: `register_new_user` takes `public_key`, and `user` keeps it. That is a
  domain CR in 2b, not a contract shape.

## 3. Case 2c: an unreviewed user lapses

A user left `awaiting_review` for 30 days lapses. No one asks for it.

```yaml
# web_wallet::DPOT_USER, lifecycle only
lifecycle:
  states: [awaiting_review, accepted, rejected, lapsed]
  transitions:
    - {from: awaiting_review, to: lapsed, by: lapse_user}

# web_wallet::DBTI_LAPSE_USER
declaration:
  paths:
    - deadline:
        record: web_wallet::DPOT_USER
        state: awaiting_review
        after: P30D
        authorized_by: web_wallet::DPCN_WEB_WALLET#unreviewed_users_lapse
        inputs:
          - {input: user, from: record}
```

**What fits:** the deadline path of paper 05, section 2.4, and the `paths` list 2a introduces.

**Gaps:**
- **G4.** The envelope has no field that says what started a run. A deadline run has no actor and no
  causing event. The envelope needs `trigger`: `command`, `event` or `deadline`, with
  `causation_id` naming the request, the event or the time event.
- The standing policy needs a condition form in the constitution that a path, not a request, runs.
  That is 2b's work. 2a only fixes the reference form `<DPCN>#<condition>`, which refusals already
  use.

## 4. Case 3: identity becomes its own domain

The identity subdomain becomes the domain `identity` (paper 03, section 8). The wallet domain keeps
`create_wallet`, and learns of accepted users only through events.

```yaml
# identity::DBEV_USER_ACCEPTED
declaration:
  event: user_accepted
  meaning: A compliance officer accepted a user who awaited review.
  subject: user
  carries:
    user: {holds: reference, of: identity::DPOT_USER, fields: [public_key]}

# wallet::DBTI_CREATE_WALLET, event path only
- event:
    event: identity::DBEV_USER_ACCEPTED
    authorized_by: wallet::DPCN_WALLET#accepted_users_get_a_wallet
    inputs:
      - {input: user, from: user}
      - {input: public_key, from: user.public_key}
```

**What fits:** the event, the envelope and the path carry over with new namespaces only. The
envelope's `workflow` and `snapshot` name the producing domain.

**Gaps:**
- **G1 again, and now essential.** A domain never reads another domain's store. The wallet domain
  can read the user's `public_key` only from the event. Without carried fields, the wallet domain
  needs a projection, an atom to keep it, and a join before `create_wallet` can run.
- **G5.** `create_wallet` today reads `user` to refuse a user who is not accepted. Across domains it
  reads a projection of `user` instead, or trusts the event's fact. Paper 03's open question 1 gets
  its answer here: a reference to another domain's record is carried, never dereferenced.
- **G6.** An event that crosses domains is a published contract. The event path names the event,
  `event: identity::DBEV_USER_ACCEPTED`, and the snapshot it composes with fixes the event's shape.
  No artifact carries a version (D36): construction judges the listener against that snapshot, and
  refuses a change to the event that the listener depends on.

## 5. Case 4: two registrations with one email address

Two `register_new_user` requests with the same email arrive at once.

| Created record | Identified by | Key known before the run? |
|---|---|---|
| `email_fingerprint` | The keyed hash of the email | Yes. The platform computes the hash from the input |
| `user` | A keyed address | Yes, from the same input |
| `issued_handle` | `names_part` and a number within it | The names part, yes. The number, no: it is the next free one |

**What fits:** `intent.key: email_address` routes both requests to one partition, so they meet in
order and the second finds the fingerprint already held.

**Gaps:**
- **G7.** A create may make several records with unique values. It routes by one key, and the commit
  check of paper 03, section 7.3 guards the rest. 2a's `key` names one input, which suffices.
- **G8.** A numbered record, such as `issued_handle`, takes the next free number within its group.
  Every registration with the same names part contends for one counter. Slice 4's conflict report
  names each `numbered_within` field as a hot spot.

## 6. What joins 2a's step 1

| Gap | Change in 2a | Contract |
|---|---|---|
| G1 | A carried reference may carry named fields of its record, copied at commit | `PPKC_DOMAIN_EVENT` |
| G2 | An event path maps an input from a carried value or a carried field | `PPKC_TRANSPORT_INGRESS` (2a fixes the grammar, 2b uses it) |
| G3 | An intent input may hold a typed reference, and `intent.key` names one | `PPKC_WORKFLOW` |
| G4 | The envelope carries `trigger` and `causation_id` | `PLATFORM_EVIDENCE` |
| G6 | An event path names its event, and the composed snapshot fixes its shape | `PPKC_TRANSPORT_INGRESS` |

G5, G7 and G8 need no field in 2a. G5 waits for slice 3, and G7 and G8 for slice 4.

**Ledger impact:** O-4 asks which fields each carried record carries. O-1 already says which input
names a record, so the generator types it as a reference with no new question.

**Data rule:** a carried field travels with the event and its trail entry. A field that holds
personal data, such as `email_address`, stays out of `fields`. A ledger law refuses a carried field
that C-5 classifies as personal.

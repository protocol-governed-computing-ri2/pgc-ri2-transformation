# Webmail: Problem Statement and Strategic Plan

## 1. The problem

A webmail service can request access to a person's mailbox and can ask the mail provider to change
it. It may be able to read messages, mark them, move them or delete them. People must trust the
service to act only within the authority they have given it.

**The service governs every operation it initiates, records its decision, and records the provider's
response.**

The service decides whether an operation is authorized, and whether to initiate it. The provider
determines whether a requested change succeeds. So the service claims a change only when the
provider's response establishes it.

## 2. The goal

**Webmail grows into a complete sample domain, beside Collatz.** It shows how a real application
enters a governed system and changes through successive governed transformations. The domain owner
decides when it is complete.

The domain starts with one small slice, `CR_0`. Each later slice arrives as one incremental change
request, so the domain also tests the full transformation capability.

**Evidence opens the next slice, and the domain owner decides.** The domain owner considers the next
change request only after the current slice:

1. has a complete, owner-confirmed ledger;
2. passes ledger coherence validation;
3. produces a realization that construction admits;
4. passes its declared positive and negative acceptance tests;
5. passes the regression tests of every earlier slice.

The domain owner may still reorder, revise or drop any later slice.

Three names keep ownership clear:

| Name | Means |
|---|---|
| **Domain owner** | The person who decides what this domain does |
| **Account owner** | The person whose account and personal data the service governs |
| **Object owner** | The account that owns a particular contact, group or other object |

## 3. Who keeps what

| What | Kept by |
|---|---|
| Mail and mail folders | The person's mail provider |
| Accounts, contacts, identities, signatures and settings | The service |
| The operation record | The service |
| The provider copy | The service |

The service keeps two separate records of its work:

- **The operation record** holds requests, decisions, affected identifiers and outcomes. It holds no
  message content and no credentials.
- **The provider copy** holds data the service has read from a provider. It may hold message content.
  The service keeps it apart from the operation record, so that it can later examine the data behind
  a decision. It holds no credentials.

Whatever a governed decision reads from a provider enters the provider copy before the decision
uses it. Each record has its own retention rule. Deleting a provider copy leaves a past decision
valid, and nobody can re-check that decision afterward.

Before `CR_1` begins, the domain owner decides:

- which provider responses the service copies;
- whether the copy includes message bodies and attachments;
- whether the copy serves only as a retained observation, or also as a cache;
- who may access it, and how the service protects it;
- how long the service keeps it, and how deletion works;
- what happens to it when a person closes their account.

## 4. The strategic plan

| Change request | What a person gains | What it tests in transformation |
|---|---|---|
| `CR_0` | Accounts and an address book | A domain from nothing: objects, links, record ownership and an atomic local change |
| `CR_1` | Sign in with an existing mailbox, list a folder, open a message | A change that also needs the platform to change; the first read from outside; captured inputs |
| `CR_2` | Mark a message read, unread, flagged or unflagged; opening a message marks it read | The first write to the outside; a lifecycle on objects held elsewhere; a declared change to an earlier slice |
| `CR_3` | Move, copy, trash and delete messages; create, rename and delete folders | New transitions; a lifecycle that grows |
| `CR_4` | Compose, send, reply, forward and keep drafts | Several effects in one request; partial failure and reconciliation |
| `CR_5` | Identities, signatures and settings | Amending an object that already holds data |
| `CR_6` | Search, sorting and threads | Additions that only read |
| `CR_7` | HTML display and attachments | Widening contracts that already exist |

Each new change request follows four rules:

1. It gives a person something they can use.
2. It tests at least one transformation capability that no earlier slice tested.
3. It preserves the declared behavior and acceptance conditions of every earlier slice. A change
   that intentionally alters earlier behavior names that change, and the domain owner approves it.
4. It starts from the domain owner's own words about what the slice must do.

## 5. What holds in every slice

- **The service decides and records.** It governs every operation it initiates.
- **The operation record is complete.** It holds every request, whether the service answered or
  refused it. Each entry identifies:
  - the requesting actor and the requested operation;
  - the time, and a reference that ties the request, any provider call and the result together;
  - the identifiers of affected objects;
  - the authorization decision and the operation's outcome;
  - the provider's response, when the service attempted an external operation.
- **The operation record holds identifiers, never content.** It leaves out message subjects, sender
  and recipient addresses, message text, attachment content and credentials.
- **A refusal before any effect is whole.** It names its reason and produces no partial change.
- **An uncertain outcome stays uncertain.** When a provider may have applied some effects before a
  failure or timeout, the service records the outcome as partial or unknown. It states what it knows
  and what remains to reconcile.
- **Personal data stays personal.** Only the account owner may read or change the objects of their
  account, under the declared authorization rules.
- **Credentials stay under the person's control.**

## 6. `CR_0`: accounts and address book

**An account stands for one mailbox.** The person already has that mailbox at a mail provider. The
service creates the account the first time the person signs in, and creates nothing at the provider.
`CR_0` has no provider yet, so a test identity stands in for the mailbox.

A person can:

- sign in;
- add, view, change and remove a contact;
- organize contacts into groups.

Every contact and group belongs to exactly one account.

`CR_0` is correct when:

1. A person sees only their own contacts.
2. The service refuses a person who asks for another account's contact.
3. The service refuses a caller who may not perform the operation.
4. A contact stays the same contact when its details change.
5. A local change that touches several records completes as one atomic change, or changes nothing.
6. The operation record holds every request, whether answered or refused.
7. A person's first sign-in creates their account, and each later sign-in reaches the same account.

The domain owner supplies the business decisions. A human or AI worker may ask questions, organize
answers, translate them into the ledger and propose interpretations. A proposal becomes a decision
only when the domain owner confirms it. The same confirmed decisions, ledger template and baseline
produce the same ledger and generated artifacts, whichever worker does the authoring.

The ledger dialog settles the details with the domain owner:

- what identifies an account, and whether the operation record may show its mailbox address;
- what a contact holds, and what identifies it;
- whether a contact can belong to several groups;
- what happens to a group's contacts when the group is removed;
- whether two contacts can share an address;
- how the service identifies a caller, establishes the caller's account, and ties an operation to
  that identity;
- which operation must change several records as one atomic unit, and what stays unchanged if any
  part fails;
- what the operation record may say about a contact.

**The service works out a caller's account from the caller's identity, never from an account
identifier in the request.** The test identity demonstrates the authorization model, and it provides
no production authentication.

## 7. `CR_1` and `CR_2`: reading and marking mail

These requirements guide the next two slices.

| Slice | External interaction | What it demonstrates |
|---|---|---|
| `CR_0` | None | Local objects, ownership, relationships and atomicity |
| `CR_1` | Reads provider state | External reads, captured inputs, provider identity and the account boundary |
| `CR_2` | Changes provider state | External writes, state transitions, repeated requests and provider outcomes |

**The provider is authoritative for the current state of its mail.** The provider copy is an
observation of that state, and gives the service no authority to change it. Before showing or
changing a message, the service establishes that the message belongs to the caller's mailbox and
lies within the caller's authority. The service never presents a stored copy as confirmed current
state.

A provider timeout runs from the start of the provider request, and lasts 30 seconds.

### `CR_1`: read mail

**Sign in with a mailbox.** A person signs in with their existing mailbox at a mail provider. The
`CR_1` ledger dialog settles how the service verifies that sign-in, and how a person signs out.

**List a folder.** The service shows 50 messages per page, most recently received first. Each row
shows the sender, subject, date, read state, flag state and attachment indicator. An empty folder is
a valid answer.

**Open a message.** The service shows the sender, recipients, subject, date and plain text. Opening
a message leaves its state at the provider unchanged in this slice. For a message with no plain-text
part, the service says it cannot display the text yet.

The service refuses a request when:

- the provider rejects the person's credentials;
- the provider is unreachable or times out, which the service records as a failed read;
- the folder does not exist;
- the message does not exist in the folder;
- the message lies outside the caller's account.

`CR_1` is correct when:

1. Listing a folder shows its newest messages first, with sender, subject, date, read state, flag
   state and attachment indicator.
2. Listing a folder with more messages than a page shows one page and says more exist.
3. Listing an empty folder answers that it is empty.
4. Opening a message shows its sender, recipients, subject, date and plain text.
5. Opening a message leaves its state at the provider unchanged.
6. Opening a message with no plain-text part says the service cannot display its text yet.
7. The service refuses rejected credentials and says so.
8. The service refuses an unreachable or silent provider and says so.
9. The service refuses an unknown folder and says so.
10. The service refuses an unknown message and says so.
11. The service refuses a caller who asks for another account's mail.
12. The service never presents a stored copy as confirmed current state.
13. The operation record holds every request, whether answered or refused.
14. Every operation record leaves out message subjects, sender and recipient addresses, message
    text, attachment content and credentials.

### `CR_2`: mark mail

**Opening a message marks it read.** This slice deliberately replaces `CR_1` criterion 5.

**Mark a message read or unread.** The service records the request and the provider's response, then
shows the current state. A request for the state the message already has changes nothing, and the
service records that.

**Mark a message flagged or unflagged.** The service records the request and the provider's response,
then shows the current state. A request for the state the message already has changes nothing, and
the service records that.

**A write can end in an unknown outcome.** The service claims a write failed only when the provider's
response establishes it. When the service cannot establish the outcome, it records the outcome as
unknown and does not blindly repeat the operation.

`CR_2` is correct when:

1. Opening an unread message makes it read at the provider, and the operation record says so.
2. Marking an unread message as read makes it read at the provider.
3. Marking a read message as unread makes it unread at the provider.
4. Marking a message with its current read state reports that state and changes nothing.
5. Flagging an unflagged message makes it flagged at the provider.
6. Unflagging a flagged message makes it unflagged at the provider.
7. Marking a message with its current flag state reports that state and changes nothing.
8. A write the provider rejects reports the rejection and claims no change.
9. A write with no established outcome is recorded as unknown, and the service does not repeat it
   blindly.

## 8. Beyond this plan

These are exploratory possibilities. They are neither requirements nor implied capabilities of the
current domain, and they authorize no change to its ledger, the platform or the standard.

- **Several mailboxes under one sign-in,** sharing one address book.
- **Stronger sign-in,** beyond a password.
- **Encrypted mail.** The service could carry mail that only its sender and recipients can read.
- **A secured blockchain with embedded mail.** Encrypted mail could become the communication channel
  between a blockchain service and its subscribers.

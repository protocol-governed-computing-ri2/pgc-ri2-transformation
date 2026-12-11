# Event Meanings: Draft for Review

Working document. address_book and book_library hold their meanings in their ledgers. web_mail and
web_wallet answer theirs in slice 2b. Delete this document once every domain holds its meanings.

Each event declares a `meaning`: one sentence that states the fact it reports. A meaning reports
what happened. It never tells a listener what to do. A sentence below rests only on what the
domain's ledger already says: the operation, the records it changes, and the states they reach.
The designer of each domain reviews these sentences, changes any of them, and then answers O-4
with them.

An event that carries more than one record also names its `subject`, the record the fact is about.
Only `book_library`'s `book registered` carries more than one.

## address_book

| Event | Operation | Meaning |
|---|---|---|
| `signed in` | sign in | A person signed in, and the service opened their account if this was their first sign-in. |
| `contact added` | add contact | A person added a contact to their address book. |
| `contact viewed` | view contact | A person viewed one of their contacts, and nothing changed. |
| `contacts listed` | list contacts | A person listed their contacts, and nothing changed. |
| `contact changed` | change contact | A person changed the name or email address of one of their contacts. |
| `contact removed` | remove contact | A person removed a contact, and the contact left every group it belonged to. |
| `group created` | create group | A person created a group in their address book. |
| `group removed` | remove group | A person removed a group, and every contact left it. |
| `contact added to group` | add contact to group | A person added one of their contacts to one of their groups. |
| `contact removed from group` | remove contact from group | A person removed one of their contacts from one of their groups. |
| `groups listed` | list groups | A person listed their groups, and nothing changed. |
| `activity reviewed` | review activity | A person reviewed the record of what the service did for them, and nothing changed. |

## book_library

| Event | Operation | Meaning | Subject |
|---|---|---|---|
| `book registered` | register book | Library staff registered a new work, its first edition and the edition's first physical copy. | `book` |
| `edition registered` | register additional edition | Library staff registered another edition of a work the library already holds. | |
| `copy registered` | register physical copy | Library staff registered another physical copy of an edition the library holds. | |
| `book corrected` | update bibliographic information | Library staff corrected the title of an edition. | |
| `book retired` | retire book record | Library staff retired an edition from the catalog. | |
| `book reinstated` | reinstate book record | Library staff returned a retired edition to the catalog. | |
| `copy retired` | retire physical copy | Library staff retired a physical copy. | |
| `copy reinstated` | reinstate physical copy | Library staff returned a retired physical copy to service. | |
| `book details retrieved` | retrieve book details | Someone read the details of one edition, and nothing changed. | |
| `catalog searched` | search catalog | Someone searched the catalog, and nothing changed. | |

`book registered` names `book` as its subject: the edition is the record a listener most often
follows, and the work and the copy hang from it. The designer may name `work` instead.

## web_wallet

| Event | Operation | Meaning |
|---|---|---|
| `new user registered` | register new user | A person registered as a user, and now awaits a compliance officer's review. |
| `user accepted` | accept user | A compliance officer accepted a user who awaited review. |
| `user rejected` | reject user | A compliance officer rejected a user who awaited review. |
| `users listed` | list users | A compliance officer listed the users, and nothing changed. |
| `wallet created` | create wallet | An accepted user opened a wallet, which holds one Ethereum account. |

## web_mail

| Event | Operation | Meaning |
|---|---|---|
| `inbox listed` | list inbox | The person read one page of their inbox at the mail server, and nothing changed. |
| `message opened` | open message | The person opened one message at the mail server. |
| `message marked` | mark message | The person changed the read or flagged mark of one message at the mail server. |
| `message sent` | send message | The person sent a message from their mailbox, through the mail server. |

## collatz_conjecture

| Event | Operation | Meaning |
|---|---|---|
| `sequence computed` | compute sequence | The service worked out a number's Collatz sequence, and appended the run to its result log. |

## Carried fields

O-4 also asks which fields each carried record carries. No event needs one yet. Slice 2b's first
event path, `user accepted` starting `create wallet`, will need the user's public key carried.

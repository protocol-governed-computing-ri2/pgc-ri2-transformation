# Principals and roles · design note

Every run must answer one question: who authorized this? RI-2 answers it today with a word. This
note proposes the change that answers it with a principal: one person or one system, who acted
in one role.

## 1. The gap

- **Sign-in takes a role word as a name.** The web interface has one sign-in field. A person types
  their email address there, or a role word such as `contacts administrator`. `serve` keeps the
  text in a cookie and takes it on trust.
- **A grant compares the actor's name with a role word.** `DESB_LIST_CONTACTS` admits
  `actor.name == 'contacts administrator'`. Anyone who types the word holds the role.
- **A run records the grant, never the person.** The execution record names the rule,
  `DESB_X#command`, and so it says which role acted. It cannot say which person acted. A role
  works as a group account.
- **The cast names nobody for some roles.** `CAST.json` gives a person for `contacts
  administrator`, `mailbox owner` and `shopkeeper`. Nobody holds `wallet operator`, `warehouse`,
  `shopper` or `collatz user`. Nobody holds the governance roles either: the domain owner, the
  federation steward and the platform operator.

## 2. Three terms

| Term | Meaning |
|---|---|
| **Principal** | Who acts: one person, or one system. Each principal has its own identity, and nobody shares one |
| **Role** | What a principal may do in one domain. A grant names roles. A role is never a principal, and nobody signs in as one |
| **Role holding** | A record that a principal holds a role in a domain, from a given time, assigned by a given principal |

## 3. Proposed decisions

1. **A person signs in as themselves.** The sign-in field takes a person's email address alone,
   and the platform sends a sign-in link to it.
   The page then shows the roles that person holds in each domain. Each command runs under one
   role the person picks, shown on the page as "Acting as: contacts administrator". A person who
   holds no role acts as themselves alone, as a shopper or a person checking their own contact.
2. **A system principal is a federation member.** `web_contacts`, `web_mail_client`, `web_wallet`
   and `web_shop` already act as principals when they ask each other. The manifest names each one,
   and its link key proves it. A system principal acts in its own name, and a member that acts for
   a person (`signs_in_through`) passes the reference the person's own domain gives.
3. **A grant names roles, never people.** A domain declares its roles in B-4, and each `DESB` grant
   names the roles it admits. A staffing change then reseals no policy and no behavior.
4. **The platform keeps each domain's role holdings, beside its store.** Who holds which role is
   authority, not business data, so no domain writes or declares it. The platform offers two
   operations, `assign role` and `revoke role`, which only the domain owner may run. Each one writes
   a determination record, `role_change`, into the evidence: who, which role, by whom, and the
   store's commit it took effect at. A domain trusts only its own holdings: `web_shop` never takes a
   role from `web_contacts`.
5. **One page manages every holding.** The web interface gives the owner one page, People and
   roles: a row per person, a column per role of each domain, and a switch in each cell. Each switch
   runs `assign role` or `revoke role` in the domain that owns the role, so one page covers the
   whole federation while each domain keeps its own records and evidence.
6. **The domain owner is the first holder.** The domain's authority declaration names its owner.
   The owner assigns every other role by a run. The scenario of each conformance domain starts by
   assigning roles to cast people, so the tests drive the same path people use.
7. **A run records the principal and the role.** Each execution record keeps the role the grant
   matched and the principal who acted. It keeps the principal as the domain's own reference, so
   the record holds no email address in plain text.
8. **A domain may keep roles apart.** A domain may declare two roles that one principal never holds
   together, and a grant may refuse a principal acting on their own record, such as reviewing their
   own KYC. Construction checks each declaration against the roles B-4 declares.
9. **One person owns every conformance domain, and holds every role a separation allows.** Bhash
   Ganti, the cast's `bhash`, is the domain owner of each conformance domain and holds each of its
   roles but one of each pair kept apart, so the owner can drive almost any page. web_shop keeps the
   shopkeeper and the warehouse apart: Bhash keeps the shop, and Liam Adams ships. RI-2 keeps no root account. Each of the owner's runs still records
   "Bhash Ganti, acting as wallet operator", and every separation a domain declares applies to the
   owner too.
10. **Governance roles have holders too.** A named person holds each domain owner, federation
   steward and platform operator role. A CR approval names the person who signed it.

## 4. The cast

`CAST.json` lists every person the suite and the drive use, and every one is a real-looking person
with a first name and a last name. A person who needs no working mailbox gets an `@omnibachi.org`
address, such as `gomer.adams@omnibachi.org`. A person whose notices must reach a working client
keeps a real mailbox until `web_mail_server` serves `omnibachi.org`.

The cast's `roles` field becomes each person's starting role holdings, which each domain's
scenario assigns. The cast gains one holder for each role that has none today, and one for each
governance role. It lists the system principals by name only, since the manifest defines them.

## 5. What changes

| Part | Change |
|---|---|
| Domain ledger template | B-4 declares roles and the pairs of roles kept apart. B-5 names the role each command grant admits |
| Platform policy | `PPKC_ACTOR` and `PPKC_DOMAIN_SECURITY_BINDING` distinguish a principal from a role. A new kind contract covers role holdings |
| Platform behavior | The role-holding record type, and the workflows `assign role` and `revoke role` |
| Construction | It checks that every grant names a declared role, and that every separation names two declared roles |
| Runtime | It finds the principal's holding for the chosen role before it starts a run, and writes the principal and the role into the execution record |
| `serve` | Login with a link, a role picker, and "Acting as" on every page |
| Evidence | `PPCN_EVIDENCE_ATTESTATION_PROVENANCE` defines the principal and the role in the execution record |
| Conformance | Every case and scenario names a cast person and a role. New planted defects cover an unheld role, a revoked role, a role held across a separation, and a person acting on their own record |

## 6. Settled, and still open

- **Login with a link comes in the same slice.** The platform sends a sign-in link to the email
  address a person gives, and the person signs in by opening it. A principal is then proven, not
  merely named.
- **A role holding lasts until revoked.** A holding carries no end date. `revoke role` ends it,
  and the evidence keeps both runs.
- **Open: who replaces a domain owner?** The authority declaration names the first one. A change of
  owner might need a CR, or a run that the federation steward co-signs.

## 7. When

The change touches the grants, sign-in, the execution record and every case, so every member
reseals. It is Part A of slice 3, ahead of runtime scaling (`SLICE_3_PLAN.md`).

## 8. Part A in detail

Today a grant's `when` compares `actor.name` with role words, such as
`actor.name == 'contacts administrator' || contact.current_email == actor.name`. One name carries both
who acts and in what role, and the runtime evaluates only `when`: it never checks the grant's
`actors` list. Part A splits the name in two, and lets the platform check the role.

1. **A condition sees two fields.** `actor.name` names the principal: a person's email address, or
   a member's name. `actor.role` names the role the run acts in.
2. **B-4 gives each actor a `kind`.**
   - `person`: any signed-in principal, acting as themselves. Nobody assigns it.
   - `role`: a principal acts in it only while they hold it.
   - `member`: a federation member, which the manifest and its link key prove.

   A `role` may name `apart_from`, the roles one principal never holds together with it.
3. **The platform admits a command by role.** It checks that the run's role is one of the grant's
   `actors`, and that the principal holds that role, before it evaluates `when`. A `when` then keeps
   only business conditions. A guard tells roles apart by `actor.role`:
   `actor.role == 'contacts administrator' || contact.current_email == actor.name`.
4. **The platform keeps the holdings.** Each domain's store keeps a platform part, `roles`, with one
   entry per principal and role: who assigned it, and the commit it took effect at. `assign role`
   adds an entry and `revoke role` removes it, each under the store's lock, and each writes a
   `role_change` record. A holding lasts until revoked.
5. **The domain owner is named once.** The domain's authority names its owner's principal. That
   principal holds `domain owner` with no record, and assigns every other role by a run.
6. **The execution record keeps the principal and the role.** It keeps the principal as the
   domain's own reference, a keyed hash of the name under the domain's secret, so no email address
   appears in evidence. It defines `run`, which closes the evidence mismatch.
7. **New laws.** At construction: a grant names only declared actors (U2, as now), and each
   `apart_from` names a declared role. At run time: the platform refuses an unheld role, a revoked
   role, and a holding that breaks `apart_from`.

Step 1 lands in this order, each part checked before the next:

1. The domain ledger template (B-4 `kind` and `apart_from`), and the kind contracts `PPKC_ACTOR`,
   `PPKC_DOMAIN_SECURITY_BINDING` and the authority's owner. This moves every derivation record.
2. The store's `roles` part, `assign role` and `revoke role`, and the `role_change` record.
3. Construction and the Python checker, kept in parity, with the new laws and planted defects.
4. The runtime's admission by role, and the execution record.
5. Genesis reseals. Each member takes a new CR that answers B-4's `kind` and rewrites its B-5
   conditions by role.

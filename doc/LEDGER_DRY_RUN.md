# Ledger dry run: the RI-1 book catalog

The first RI-2 domain, `collatz_conjecture`, remembers nothing and has one operation. So it barely
tests the template's questions about state, lifecycles, reads and queries. This dry run takes a
domain that does: RI-1's library catalog, `book_library_mgmt`. It maps every element of RI-1's
whole-domain ledger onto `dossiers/LEDGER_TEMPLATE_V0.md`, on paper. Nothing is built from it.

The source is RI-1's `transformation_compilers/testbed/ledgers/book_library_mgmt/ledger.yaml` and
its change requests `cr_06` to `cr_09`.

## The domain in brief

The catalog keeps three things: a **work**, each **book** (an edition of a work), and each
**physical copy** of a book. Library staff register, update, retire and reinstate books and copies,
read one book's details, and search the catalog. A search never shows a retired book. Each
operation leaves a trail, and most announce an event.

## Where each element lands

| RI-1 element | RI-2 question | Fits |
|---|---|---|
| `domain`, `subdomain` | P-1 | Yes. RI-2 treats each subdomain as a domain of its own |
| `purpose.says` | P-2 `statement` | Yes |
| `out_of_scope`, each item with a reason | P-2 `leaves_out` | Partly. RI-2 holds one sentence, and loses each reason |
| `actor`: name, role, kind | B-4 | Partly. RI-2 has no `kind`, such as human or system |
| `authorized_when`: staff id present, authorized | B-5 `when` in CEL | Yes |
| The staff function decides who is authorized | B-3 `depends_on` | Yes |
| `things`, each with `why` | T-1 terms | Yes |
| `things`: required fields and their types | C-1 `fields` | Yes |
| `non_empty: [subject]` | O-2 rule in CEL | Yes |
| `states: [registered, retired]` | C-1 `lifecycle` | Yes |
| `belongs_to`: a copy to a book, a book to a work | — | **No** |
| `identity`: built from fields, normalized, refuse or reuse a duplicate | C-1 `identity` | **Partly.** The field exists, with no shape |
| `operations.does`: create, change, read or query | — | **No** |
| `creates` several things, `parent: create_or_reuse` | — | **No** |
| `from_state`, `to_state` | C-1 `lifecycle` | Yes |
| `precondition: exists`, `refuse_if: duplicate` | O-2 rules | Yes |
| `may_change`, `keeps` | — | **No** |
| `on_identity_change`: children follow, the old identity is freed, history is kept | — | **No** |
| A read `with` related things | — | **No** |
| A query's `always_exclude`, `caller_may_override`, `group_by`, `nothing_found` | — | **No** |
| `trail`: what each operation records, reads included | P-5 | Partly. The shape is loose |
| `announces`, `events` with what each carries | O-4 | Yes |
| `cr_06` to `cr_09`, each a whole ledger | D14, deltas | Yes. RI-2 writes only the change |

## What the template lacks

Four gaps, all about state:

1. **What an operation does, and to which thing.** RI-1 named `create`, `change`, `read` or `query`,
   and the thing. Its composer chose the blocks from that. RI-2's `operation` question has
   neither, so the block composer would have nothing to choose from.
2. **Reads and queries.** A query always excludes some things, may let the caller override that,
   groups its answers, and says what an empty answer means. `cr_07`, "search excludes retired",
   is exactly such a decision. RI-2 has no question for it.
3. **How things relate and how they are identified.** A copy belongs to a book, and a book to a
   work. A book's identity is built from its title, author and year, and a duplicate is refused,
   while a work's duplicate is reused. RI-2's `state` question names `identity` but gives it no
   shape, and has no field for belonging.
4. **What a change may touch, and what follows a change of identity.** An update may change some
   fields and keeps others. When a book's identity changes, its copies follow it, its old identity
   is freed, and its history is kept.

Two smaller ones:

5. **What a domain leaves out, with a reason for each.** RI-1's reasons carried real decisions,
   such as "the catalog reads authorization and never grants it".
6. **What kind of actor:** a person or a system.

## What fits well

The boundary, rules in CEL, events, terms, the back office and changes as deltas all hold RI-1's
decisions without loss. The four parts read in the right order for this domain too: problem,
then boundary, then operations, then capabilities.

## What changed

**The template's `operation` question now asks what an operation does, and to which thing:**
`does` (create, change, read, query or compute), `thing`, and for a create or a change, `creates`,
`may_change` and `keeps`. `compute` covers an operation like Collatz's, which works out a value and
changes no thing.

The other gaps stay open, for the first domain that keeps state: a question for reads and queries,
relations and identity rules on `state`, what follows a change of identity, reasons for what a
domain leaves out, and the kind of actor.

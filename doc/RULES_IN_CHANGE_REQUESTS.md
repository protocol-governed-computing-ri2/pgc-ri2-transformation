# Rules in the change request: the working plan

This plan holds the slice for instance 13. RI-2 deletes it when the slice closes.

**Each domain starts again from its change requests.** A parent and one child for each workflow hold the questions and answers, and below them the rules and test cases that bind. A generator builds the domain from the rules. The translation, the domain ledger, its diff and its decision log go.

Each domain has one `CR_0`. Only web_contacts has a `CR_1`, for the federation.

## 1. The form

`catalogs/CR_PARENT_TEMPLATE.md` and `catalogs/CR_CHILD_TEMPLATE.md` hold it.

| | Above `## Authoritative` | Below it |
|---|---|---|
| Parent | What concerns the domain or several workflows | The shared rules, and where test cases start |
| Child | What concerns its own workflow | Its rules and test cases |

**Every file keeps to these points:**

1. The questions keep the template's words and order.
2. Q1, Q2 and Q9 stand only in the parent, and every new parent holds them. It holds another question only when several workflows share an answer. The parent of a later change holds only the questions it touches.
3. A child holds the other eight. Where it has nothing of its own to say, it says `None of its own.` So a reader can tell an empty answer from a forgotten one.
4. An answer number belongs to one file in a change. A rule in any file can therefore name it.
5. A `Clarify` table appears only where the worker asked something.
6. Prompts stand in square brackets above the line, and between ‹ and › in the YAML. No finished file holds one.
7. A template shows the common patterns of rules. The rule design lists them all.

## 2. Breadth: the questions of every domain

**The sweep moves text and builds nothing.** The tools ignore what stands above `## Authoritative`, so no approval, artifact or seal moves. The part below the line stays as it is until the domain's own slice.

| Domain | Answers in its parents today | Children |
|---|---|---|
| `web_wallet` | 142 | 9 |
| `web_mail_client` | 231 | 5 |
| `web_shop` | 168 | 13 |
| `web_contacts` | 249 in `CR_0`, 126 in `CR_1` | 13 and 16 |
| `web_fun` | None. A worker drafts them from its contract, and the owner confirms them | 1 |

**How an answer finds its place:**

1. An answer about one workflow moves to that child. An answer about several stays in the parent.
2. It moves whole, word for word, and keeps its number. A table splits by rows, and each part repeats the heading row.
3. A `Clarify` row follows the answers it names. When they part, it stays in the parent.
4. Text without a number follows the answer it belongs to.
5. Headings such as "From instance 7's `CR_1`" and the lists that map old answer numbers go. Git keeps them.

**A script checks the sweep** against the parents as committed. It fails on an answer that is lost, doubled or changed, on text that vanished without standing on a short list of removals, on a file that departs from the template, and on any change below the line.

The owner reads the result and commits it once.

## 3. Depth: one domain at a time

The order is web_wallet, web_contacts, web_mail_client, web_shop, web_fun. For each domain:

1. Write its rules and runnable cases below the line, from its change requests. The contract's wording goes.
2. Build it with the new generator. The generator comes from RI-3's pilot, stands in a folder of its own, and shares no code with the old one.
3. Compare it with today's artifacts, and explain each difference. Run its cases.
4. Give each planted fault that edits an old file a new place.
5. The owner answers the open questions, approves, runs the regression and commits.

The first slice also brings the check that holds a change request to its template, the rule design, and new authoring guidelines. web_contacts also needs 11 patterns that the generator cannot write yet, and `CR_1` applied to the rules of `CR_0`.

All 276 runnable cases come across, and 127 planted faults need a new place.

## 4. The close

1. The domain ledger's template, laws, schema, translation form and tools go. Each of the template's 34 questions has a home first.
2. 17 kind definitions and 17 constitution rows of the platform name the ledger. They name the rules instead, with one new genesis seal. The platform's behavior stays. The platform and the federation keep their own ledgers.
3. The owner cuts instance 13.

D150 keeps a published change request as it is. This slice is an exception, and its decision will say so.

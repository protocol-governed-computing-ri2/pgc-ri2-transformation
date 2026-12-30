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
7. A template shows the common patterns of rules. `catalogs/RULE_CATEGORIES.md` defines the ten categories, their codes and all their patterns.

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

**The order is web_contacts, web_mail_client, web_wallet, web_shop, web_fun.** Every other domain asks web_contacts who a person is, so it comes first. For each domain:

1. Write its rules and runnable cases below the line, from its change requests. The contract's wording goes.
2. Write its bindings beside them, in `CR_<n>_BINDINGS_<DOMAIN>.yaml`: the public names, the parts and how the platform proves who somebody is.
3. Build it with `tools/rules/generate.py`. It stands in a folder of its own and shares only `tools/lib/` with the old tools.
4. Compare it with today's artifacts, and explain each difference. Seal it in scratch, and run its cases on the engine.
5. Plant mistakes in its rules and artifacts, and see that each one is noticed.
6. The owner reads it, answers the open questions and commits.
7. The switch: the domain's translation, ledger, diff and decision log go, and each planted fault that edits one gets a new place. The owner approves the rules with `generate.py approve`, and the manifest keeps the approval.

**RI-2 is built ground up here, as it was the first time.** Nothing stays compatible with the old tools. `conform.sh` builds each domain from its rules.

**A later change stands on the ones before it.** Its folder holds only the files and rules that it changes. A rule under a heading that an earlier change used takes the place of that rule. So does a case under an earlier name, and a line of the bindings. A child that already exists names only its workflow at the top.

**Each domain taught the generator something.** web_contacts took three steps: `CR_0`, then `CR_1` on top of it, then the switch. web_mail_client keeps no record, so an outside system does its work, and the generator also writes the component that asks it. In web_wallet one event starts several workflows, a ban keeps people from acting for themselves, and a duty names what must follow. So the player follows each event, checks each ban, and `tools/rules/duties.py` says what a running domain still owes. In web_shop an event can come too early, so the generator works out what an order still waits for. A unit is free again once its order ends, and two roles stay apart. web_fun works out a sequence. The rules say how one number follows from another and what ends it, and the generator writes the component. The player works the sequence out by itself, so each case holds the component to the rules.

| Check, in `tools/rules/checks/` | It shows |
|---|---|
| `check_catalog.py` | The code and `catalogs/RULE_CATEGORIES.md` hold the same patterns and words |
| `seal_and_run.py` | Construction accepts each release on top of the one before it. The engine passes each case, and each store then holds exactly what the rules leave there |
| `check_planted.py` | Each planted mistake stops the build, fails a case or shows in a store. Construction refuses a fault that breaks one of its conditions, under that condition. A workflow that fails leaves its part of a duty owed |

A case runs twice. A player runs it on the rules alone, and the engine runs it on the sealed artifacts. Both must say the same.

Before the close, the slice also brings the check that holds a change request to its template, the rule design, and new authoring guidelines.

## 4. The close

**Every domain builds from rules, and no domain uses the old tools.** Their checks still run, on web_fun's old dossier in `pgc-ri2-conformance/old_form/`, because the platform's constitutions cite them. The steps below remove both.

1. The domain ledger's template, laws, schema, translation form and tools go. Each of the template's 34 questions has a home first.
2. Three things that read a ledger follow the rules: the release package, the diagrams beside each change request, and `tools/release/build_packages.py`, which generates web_contacts' release 0 for PyPI. `doc/DOSSIER_PROCESS.md` and the runbook follow too.
3. 17 kind definitions and 17 constitution rows of the platform name the ledger. They name the rules instead, with one new genesis seal. The platform's behavior stays. The platform and the federation keep their own ledgers.
4. The owner cuts instance 13.

D150 keeps a published change request as it is. This slice is an exception, and its decision will say so.

# Writing a domain

**A domain is written as rules, in its change requests.** The owner answers questions in plain words. A worker turns the
answers into rules. A machine builds the domain from the rules, and the owner approves them.

This document takes you from the first question to a running domain. The five domains in `pgc-ri2-conformance` are its
examples. `web_fun` is the smallest, and `web_contacts` the one that other domains rely on.

## 1. What you write

| File, in the domain's `dossier/change_requests/cr_<n>/` | Holds |
|---|---|
| `CR_<n>_PARENT_<DOMAIN>.md` | What concerns the domain or several workflows: the shared answers, the shared rules, and where test cases start |
| `CR_<n>_<WORKFLOW>.md`, one for each workflow | What concerns that workflow alone: its answers, its rules and its test cases |
| `CR_<n>_BINDINGS_<DOMAIN>.yaml` | What carries the rules out on the platform. It decides nothing that the owner decides |
| `CR_<n>_WORK_<WORD>.rs`, one for each computation | The algorithm, in Rust, when a rule has something computed. Most domains have none |

The parent and each child start as a copy of `catalogs/CR_PARENT_TEMPLATE.md` or `catalogs/CR_CHILD_TEMPLATE.md`.

**One line divides each parent and child.** Above `## Authoritative` stand questions and answers, for people. Below it stand
the rules and cases, which bind. The machine builds only from what stands below the line.

`dossier/MANIFEST_<DOMAIN>.yaml` lists the changes of the domain, and keeps the owner's approval of each.

## 2. Who does what

| Role | Does |
|---|---|
| **Owner** | Decides every answer, and approves the rules |
| **Worker**, a person or a model | Asks, writes the answers down, drafts the rules, the cases and the bindings, and asks about each gap |
| **Machine** | Writes each rule's sentence, checks that the rules fit together, plays every case, and builds the domain |

**The owner decides.** The worker brings each open point with a proposed answer and its reason.

## 3. Start with what the domain remembers

**You cannot say what a workflow does before you know what it changes.** So the parent comes before its children, in this order:

1. **Name the functions.** The parent's first table lists each workflow with one line on why it exists.
2. **Define the information model.** Say what the domain remembers, which values are valid, and which moves each record may make.
3. **Write each workflow.** It makes a move that the model allows, and says who may, when, and what people read.

**One question tells what is shared: does the domain remember it after the run?** If it does, it belongs in the model, even when one workflow uses it. If it does
not, it stays in the workflow.

**A new function may need a new stage or a new move.** Change the model first, and then the workflow.

## 4. Ask the questions

The parent asks 11 questions. A child asks eight of them again, about its own workflow. In the parent, what we keep (Q6) and when two are the same (Q5)
follow the purpose (Q2), so the numbers do not run in order.

- **Q1, Q2 and Q9 stand only in the parent:** the name, the purpose, and what stays out. Every first change holds them. A later
  change leaves out Q1.
- **The parent holds another question when several workflows share the answer, or when it says what the domain remembers.** Any other answer about one
  workflow stands in its child.
- **A child answers all eight.** Where it adds nothing, it says `None of its own.`, so a reader sees that nobody forgot it.
- **Each answer has a number,** such as `Q4.2`, and a rule names the answers it rests on. A number belongs to one file in a
  change.
- **A `Clarify` table records what the worker asked,** and which answer settled it.

The build holds each file to its template: the questions, their words and their order.

## 5. Write the rules

**A rule is the smallest decision that its owner can change by itself.** Each belongs to one of ten categories.
`catalogs/RULE_CATEGORIES.md` defines them, with every pattern a rule may take.

| In a child | In the parent |
|---|---|
| Grant, Trigger, Guard, Action, Response | Definition, Constraint, Ban, Duty, Trust |

**The parent holds its rules in two blocks:** `### Information model`, and `### Shared rules` for people, cards, limits, bans, duties and trust.
`RULE_CATEGORIES.md` §2 says which pattern stands where.

```yaml
# The contact must be at "registered".
We check · registered:
  category: Guard
  must be at:
    record: contact
    stages: [registered]
  otherwise: "You cannot change your email at this stage."
  from: [Q4.21, Q4.39]
```

- **You write the fields, and the machine writes the sentence above them.** The build stops when the two disagree.
- **A heading is permanent.** The owner may change what a rule says and keep its heading. A new heading makes a new rule.
- **A rule speaks in the words of the business.** The build refuses one that names an identity a machine builds.
- **Workflows that differ in one value share one text.** One child holds the rules. Another says `works as`, and names that child and its own value, as
  *Open ETH wallet* does with *Open USD wallet*. `RULE_CATEGORIES.md` §3.6 gives the form.
- **What the owner has not decided stays visible.** A `question` line under a rule says what is open and what the worker proposes.
  The build refuses a domain with an open question.

## 6. Write the test cases

**A case tells one request and what must come of it.** It stands with the workflow it tests. Its people come from the shared cast,
`pgc-ri2-conformance/cast/CAST.json`.

**Each case runs twice.** A player works it out from the rules alone, and RI-2's engine runs it on the sealed domain. Both must agree
on the outcome, the words, the event, the answer, and every record that is left. The build names each rule that no case meets.

## 7. Write the bindings

**The bindings give names and doors.** What the owner decides stands in the rules, and what the platform decides stands in the platform:

| Entry | Says |
|---|---|
| `platform` | The platform that runs the domain |
| `workflows` | The name that a caller uses for each workflow |
| `records` | How the store gives each record its identifier |
| `signs in through` | The service of another member that signs a person in |
| `services`, `needs` | The words that another domain's requests carry, and the other answers it may give |
| `outside`, `asks` | The system outside, the platform's door to it, and what each answer of the door is called in the rules |

A worker proposes them, and the builder answers for them. The owner's approval covers them too, so none of them changes unseen.

## 8. Build, seal and approve

```sh
W=~/protocol-governed-computing-ri2
R=$W/pgc-ri2-transformation/tools/rules
CR=$W/pgc-ri2-conformance/web_contacts/dossier/change_requests/cr_0
Q=$(mktemp -d)
python3 -I $R/generate.py say $CR
python3 -I $R/generate.py build $CR --ri2 $W --into $Q/built --trial
python3 -I $R/checks/seal_and_run.py $W $Q/sealed $Q/built
```

1. `say` writes the sentence above each rule.
2. `build` checks the rules, plays every case, and writes the domain's artifacts, components and cases. With `--trial` it needs no
   approval, and takes the proposed answer to each open question.
3. `seal_and_run.py` seals the result in a new store, and runs every case on the engine.
4. The owner reads the rules and approves them:

```sh
python3 -I $R/generate.py approve $CR --ri2 $W --key $KEY
```

**The approval is a signature.** The owner makes a private key once, in a file outside every repository, and nobody else
reads it:

```sh
KEY=$HOME/.pgc-ri2/approver.key
python3 -I $R/generate.py key $KEY --ri2 $W
```

The file has no password, so keep a copy in a safe place. `pgc-ri2-platforms/OWNER.pub` holds the owner's public key, outside every domain.

**The owner says who approves.** Before a domain's first approval, the owner signs the appointment of one public key. It may be their own:

```sh
python3 -I $R/generate.py appoint $CR $(cat $W/pgc-ri2-platforms/OWNER.pub) --ri2 $W --key $KEY
```

The manifest then names the key and holds the owner's signature over it, with one signature for each approved change. The build
refuses a key that the owner did not appoint. To hand the approval to somebody else, appoint the public key that `generate.py key`
prints for them. They then approve every change again.

**The approval covers what the machine reads:** the rules, the cases, where cases start, the bindings, and the source of each computation. It names their digest. The
build refuses a rule that changed after its approval. An answer above the line may gain a clearer word and move no approval.

**People write no code for a workflow.** The generator writes each component that calls an outside system. **An algorithm is code, and
somebody writes it:** a Definition says what it takes, what it gives and how it can end (`RULE_CATEGORIES.md` §4.1), and
`CR_<n>_WORK_<WORD>.rs` does the work. The test cases judge it, so choose cases that a wrong algorithm would fail.

## 9. Plant mistakes

**A check counts only when it notices a mistake.** `verification/defects/` holds mistakes in the rules and in the artifacts. Each
one must stop the build, make construction refuse, fail a case, or show in the store.

```sh
python3 -I $R/checks/check_planted.py $CR $W/pgc-ri2-conformance/web_contacts/verification/defects/RULE_DEFECTS_CR_0.yaml --ri2 $W --scratch $Q/planted
```

## 10. Change a domain

**Until an instance publishes a release, change its rules in place,** and approve them again. After that, every new requirement goes
into a later change (D150), so a store that ran the release can upgrade.

**A later change holds only what it changes.** Its folder stands beside the earlier ones.

- A rule under an earlier heading takes the place of that rule. So does a case under an earlier name, and a line of the bindings.
- A child that already exists names only its workflow at the top.
- Everything that the change does not name stays as it was. A later change cannot take a rule away yet.

The generator builds each release from every change up to it. The second release of `web_contacts` shows this, in `cr_1`.

## 11. After it runs

**Every artifact names the rules it came from,** by address and digest. So the inspector shows, for each artifact of a release, the rule
and the change request behind it. The runbook gives the commands (`RUNBOOK.md` §6 and §8).

**A duty stays owed until somebody meets it.** `tools/rules/duties.py` reads a running domain's data, and names what is still owed, since
when, and who answers for it.

## 12. Where each fact of a domain stands

| Fact | Asked in | Stated by |
|---|---|---|
| The domain's name, and whether it is new | Q1, the problem table | `domain`, and the folder `cr_<n>` |
| What it is for | Q2 | `why` |
| What it leaves out, and what waits | Q9 | Nothing. It belongs to a later change |
| Who decides, and why | The problem table, Q2 | `owner`, `owner decides because`, and the approval in the manifest |
| The federations it may join | Q2 | `federation` |
| Who may call, how we know them, and how long that lasts | Q3 | Definition `known`. The platform's boundary says what each proof shows |
| What a stranger reads | Q4 | Ban `nobody may ask` |
| Which subdomain keeps which record | Q6 | Definition `subdomain` |
| Who may start each workflow | Q3, Q4 | Grant `may` |
| The domains it relies on | Q3 | Guard `must answer`, Trust |
| Acts and roles kept apart | Q3 | Ban `nobody may`, `nobody may hold` |
| What a workflow does | Q4 | Action |
| What a request must meet | Q4, Q5 | Guard, Constraint |
| What an event, a request, an answer or time starts | Q4, Q7 | Trigger |
| What people see at the end | Q4 | Response |
| What it works out | Q4 | Action `worked out`, Definition `computed`, and its source |
| What it keeps, how records point at each other, and which moves each may make | Q6 | Definition `kept` |
| What it asks of a system outside | Q4, Q6 | Definition `reached`, `comes from`; Action `asked`; one Response for each answer |
| Who may learn a protected value, and who never may | Q6 | Grant `may learn`, Ban `nobody may see` |
| Who reads the activity trail | Q3 | `trail read by`. The platform keeps the trail for every domain |
| What it announces | Q7 | Action `announced` |
| What must follow, and by when | Q7 | Duty |
| What it answers to other domains, by when, and whether they wait | Q3, Q4 | Trigger with `answer within` and `the asker`, Response `answers` |
| Its words, and the values each may take | Q8 | Definition |
| Examples | Q10 | `### Test cases` |
| What the owner has not decided | Q9 | `question` under a rule |
| What no question asked for | Q11 | Nothing, until the owner makes it a rule |

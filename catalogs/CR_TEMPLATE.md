# CR_<n> Problem Statement · `<domain>`

| Domain | Change | Workflow | Confirmed by |
| --- | --- | --- | --- |
| `<domain>` | `CR_<n>` — <what changes> | <workflows in scope> | <the domain owner> |

| Part | Questions | Leads | Consulted |
| --- | --- | --- | --- |
| 1 · The domain | Q1, Q2 | <domain owner> | <subsystem architect>, <federation steward> |
| 2 · The workflows and their records | Q3, Q4, Q5, Q6, Q8, Q10 | <business architect>; <software architect> for Q6's privacy, retention and activity trail | <end users>, <software administrator>, <software architect>, <privacy officer>, <delivery platform architect> |
| 3 · Between domains and systems | Q7 | <software architect> | <federation steward>, <the other domain's software architect> |
| 4 · How it runs | Q11 | <delivery platform architect> | <platform architect>, <platform operator> |
| 5 · What waits | Q9 | <domain owner> | every lead |

## How to use this form

Copy this form to `<domain>/dossier/change_requests/cr_<n>/CR_<n>_REQUEST_<DOMAIN>.md`.
[Design 2c](../design/2c_design_system_actors_framework.md) defines each role.

1. Put a name in each role in the table above. One person may hold several roles.
2. Each part's lead writes that part's answers, with the roles it consults.
3. The domain owner reads every answer and confirms the request.

Follow these rules as you write:

- In **CR_0**, answer every question. Write “None” where nothing applies.
- In **a later change**, answer only what changes, and leave out the other
  questions. Answer Q2 only when the change moves the domain's authority, the
  domains it relies on, or the federations that may include it.
- Each later change adds one new workflow (Design 4b, MR-21). When a dossier
  already groups workflows, cover each workflow the change touches.
- Write in everyday words under each prompt. When several workflows are in
  scope, name the workflow in each answer.
- Replace the sample rows. Remove tables you do not use. Keep the part and
  question headings and the table columns.
- Put each open decision in Q9.
- Before numbering, remove these instructions and the quoted prompts. Leave a
  blank line before each answer.

**What the change request worker does.** The worker writes no answers and makes
no decisions.

1. The worker numbers the lines with `tools/change_request/number_lines.py`. A
   number never changes.
2. For an unclear line, the worker adds a table headed `Clarify` under it. The
   part's lead answers, and the worker puts the answer in place.
3. Once the domain owner confirms every answer, the worker writes the YAML under
   the answers. [Design 4b](../design/4b_design_change_requests.md) and the
   [schema](CR_SCHEMA.md) give the format. Each block cites this CR's lines in
   `from`, or uses `header`.
4. A new element takes a fresh ID and the current `since`. A changed element
   appears in full, with its original ID and `since`. An element the change
   leaves out stays as it was.
5. The worker runs `check_cr.py`. The worker and the domain owner review the
   report and the full package, and the domain owner approves it.

## Part 1 · The domain

> The domain owner answers. The subsystem architect helps. The federation steward
> advises on federations.

## Q1 · What is the domain name?

> CR_0 only. Use lower case letters and underscores.

## Q2 · What problem does this domain solve?

> Who needs the domain? What can they do with it, and why does it matter?
> Which decisions does the domain control?
> Does the domain hold its own authority, or does it act for another authority?
> If another, name it.
> Which other domains does it rely on? What does each one give it?
> Which federations may include the domain, and why?

## Part 2 · The workflows and their records

> The business architect answers, with end users and the software administrator.
> The software architect answers Q6's privacy, retention and activity trail,
> with the privacy officer and the delivery platform architect.

## Q3 · Who takes part?

> List the people, the staff and the calling systems. Each one becomes an actor
> of the domain.
> How does the service recognize each one?
> Which actions need the caller to own a particular record?
> The service knows a calling system only by the name the platform gives it. A
> person can never type that name.

| Who | Identified by | What they may do | What they must never do |
| --- | --- | --- | --- |
| | | | |

## Q4 · What happens from start to finish?

> Walk through each workflow, step by step.
> What starts it? Where does the user enter or see information?
> The service checks permission first. List the other checks next, in order.
> Then say what the service reads or works out, what changes together, and what
> stays the same.

> For each input, give its type, the characters it allows and its limits.
> Say how the service treats spaces, case, missing values and generated names.
> Say what the service stores exactly as typed.

| Field | Required? | When left out | Valid when |
| --- | --- | --- | --- |
| | | | |

> Give the exact result and message for success and for each failure.
> Cover an unknown caller, a caller without permission, a missing record and a
> record in the wrong stage.
> When two checks fail, say which message the caller sees.
> For a list, give the filters, the order, the limit, and what the caller gets
> with no filter.

| Status | When | The sender is told |
| --- | --- | --- |
| | | |

> Which settings can the business change without changing a rule? Give units.

| Value | Current setting |
| --- | --- |
| | |

## Q5 · When are two things the same?

> What identifies a person, a record or a request?
> Give two values that match, and two that differ.
> Do case and spaces matter?
> What happens when a value is already taken?
> What happens when the same request arrives twice?

## Q6 · What do we keep, show and erase?

> **The business architect answers this first part.**
> Name each subdomain, what it owns and the workflows it runs.
> For each record, give its identifier, its fields and their types, and its links
> to other records. How many records can one link join?
> Say which fields are required, fixed, changeable or erased.

| Record | From stage | Workflow | To stage | What changes or disappears |
| --- | --- | --- | --- | --- |
| | | | | |

> **The software architect answers the rest, with the privacy officer and the
> delivery platform architect.**
> Who can see each field?
> What happens when a record closes, or a person asks to be forgotten?
> How long does the service keep each record?
> Which details must never appear in identifiers, events or logs?

> **The software architect and the software administrator** describe the
> activity entry for every request, refusals included.
> What does the service save with each change?
> What does the platform log before the domain runs?
> What else do support staff need to find the cause of a failure?

| Trail or support record | Keeps | Leaves out | Reviewed by | Removed by and when |
| --- | --- | --- | --- | --- |
| | | | | |

> Define each word that could mean more than one thing.

| Term | Meaning | Not to be confused with |
| --- | --- | --- |
| | | |

## Q8 · What names do people and callers use?

> Give the names the business uses. The worker fills in the identifiers.
> Repeat rows as needed. Pair each public name with its workflow.

| Kind | Name |
| --- | --- |
| Workflow | `DBWF_<VERB>_<THING>` |
| Event | `DBEV_<THING>_<VERB-ED>` |
| Actor | `DBAC_<WHO>` |
| Public name | <name a caller uses> |

## Q10 · Which examples show that the rules work?

> Write one row per case, with real sample values.
> Name the caller, and any earlier steps the case needs.
> Show each permission and each rule both passing and failing.
> Give the message, what changed and what ran next.
> In the last column, write “This change”, or name the later change or the
> federation the example needs.

| Given | Request, with values | What happens | Runs in |
| --- | --- | --- | --- |
| | | | This change |

## Part 3 · Between domains and systems

> The software architect answers. The federation steward and the other domain's
> software architect agree each request between domains.

## Q7 · Who hears about success and what happens next?

> Name the one event each workflow announces when it succeeds.
> An event carries only facts that stay true for the record's whole life. It
> carries no personal details.
> Which workflow listens to the event? Which inputs does it take from it? Why
> may it act?

| Workflow | Success event | What it carries | Listener and conditions |
| --- | --- | --- | --- |
| | | | |

> **When domains work together**, describe each request the domain sends or
> serves.
> Who calls whom? Which reference and fields travel each way?
> List each reply, and what it starts or stops.
> Does the caller wait for the reply, or queue the request? How long can it wait?
> What happens on silence, on a repeat delivery, or when retries run out?
> Which federation permits the request?

> **When time starts work**, name the record, the stage it waits in, how many
> seconds it waits, the workflow that starts, and why that workflow may act.

> **For an outside system**, say what the workflow asks it to do.
> List each answer it can give, and the result the caller then sees.
> When the service writes something it never reads back, say when it writes it,
> who removes it, and what happens when the write fails.

> List the follow-up workflows you plan, and what each one needs first.

| Change | Workflow | Plan |
| --- | --- | --- |
| | | |

## Part 4 · How it runs

> The delivery platform architect answers, with the platform operator. When the
> platform cannot meet a need, the platform architect decides what changes.

## Q11 · What other limits or commitments apply?

> What must keep working as before?
> Give the response times, the volumes and the availability the domain needs.
> Say how the domain recovers after a failure.
> Give any settings needed on day one.
> If the machine asks where a capability runs or keeps its data, name the
> capability and the place.
> Put open decisions in Q9.

## Part 5 · What waits

> The domain owner answers, with every lead, and then confirms the whole request.

## Q9 · What is outside this change or still undecided?

**Out of scope for `CR_<n>`**

> List what must wait, and the later change that brings it, if known.
> Name any agreement another domain or the federation steward must make before
> this work can run.

**Not decided yet**

> When an answer is settled, move it to its question. Write “None” when nothing
> is open.

| Question | Current answer, to confirm | Who decides | By when |
| --- | --- | --- | --- |
| | | | |

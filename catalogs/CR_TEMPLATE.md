# CR_<n> Problem Statement · `<domain>`

| Domain | Change | Workflow | Confirmed by |
| --- | --- | --- | --- |
| `<domain>` | `CR_<n>` — <what changes> | <workflows in scope> | <the domain owner> |

| Part | Questions | Leads | Consulted |
| --- | --- | --- | --- |
| 1 · The domain | Q1, Q2 | <domain owner> | <subsystem architect>, <federation steward> |
| 2 · The workflows and their records | Q3, Q4, Q5, Q6, Q8, Q10 | <business architect> | <end users>, <software administrator>, <software architect>, <privacy officer> |
| 3 · Between domains and systems | Q7 | <software architect> | <federation steward>, <the other domain's software architect> |
| 4 · How it runs | Q11 | <delivery platform architect> | <platform architect>, <platform operator> |
| 5 · What waits | Q9 | <domain owner> | every lead |

## How to use this form

Copy to `<domain>/dossier/change_requests/cr_<n>/CR_<n>_REQUEST_<DOMAIN>.md`.
[Design 2c](../design/2c_design_system_actors_framework.md) defines each
role. Name the person in each role in the table above. Each part's lead writes
its answers with the roles it consults, and the domain owner confirms them all.
The questions keep their original numbers, so earlier changes can cite them.

- For **CR_0**, answer every question. Write “None” where nothing applies.
- For **a later change**, describe only what changes, and omit the unchanged
  questions. Answer Q2 only when the change moves the domain's authority, the
  domains it relies on, or the federations that may compose it. Design 4b
  (MR-21) calls for one new workflow per later change. If a dossier already
  groups workflows, cover each affected workflow.
- Write in everyday words below each prompt. Replace sample rows and remove
  unused tables. If several workflows are in scope, name the workflow in each
  answer.
- Put each unresolved decision in Q9. Remove these instructions and the quoted
  prompts before numbering. Leave a blank line before each answer. Keep the part
  and question headings and the table columns.

**The change request worker.** The worker runs
`tools/change_request/number_lines.py` on the CR, and keeps each number it gives.
The worker asks about an unclear line in a table headed `Clarify` beneath it,
and puts the agreed answer in place. Each part's lead confirms the answers in
that part. Once the domain owner confirms them all, the worker writes the YAML
beneath them using [Design 4b](../design/4b_design_change_requests.md) and the
[schema](CR_SCHEMA.md), and cites this CR's lines in `from` or uses `header`.
A new element takes a fresh ID and the current `since`. A changed element is
restated in full, with its original ID and `since`. Omitted elements carry
forward. The worker runs `check_cr.py`, and reviews the report and the full
package with the domain owner, who approves it.

## Part 1 · The domain

> The domain owner answers, with the subsystem architect. The federation steward
> advises on the federations that may compose the domain.

## Q1 · What is the domain name?

> CR_0 only. Use lower case with underscores.

## Q2 · What problem does this domain solve?

> Who needs it, what can they do, and why does that matter? What decisions does
> the domain control? Is the domain an authority of its own, or does it act
> under another authority? Name that authority. Which other domains does it
> rely on, and what do they provide? Which federations may compose it, and why?

## Part 2 · The workflows and their records

> The business architect answers, with end users and the software administrator.
> The software architect and the privacy officer answer Q6's second half.

## Q3 · Who takes part?

> Include people, staff and calling systems. How does the service recognize
> each one? Which actions depend on owning a particular record? A calling
> system is recognized by the name the platform gives it, never by a name a
> person types.

| Who | Identified by | What they may do | What they must never do |
| --- | --- | --- | --- |
| | | | |

## Q4 · What happens from start to finish?

> Walk through each workflow. What starts it? Where does the user enter or see
> information? Check permission first. Then list the checks in order, what the
> service reads or works out, what changes together and what stays unchanged.

> Give each input's type, allowed characters and limits. Explain how to handle
> spaces, case, missing values and generated names. Say what is stored as typed.

| Field | Required? | When left out | Valid when |
| --- | --- | --- | --- |
| | | | |

> Give the exact result and message for success and each failure. Include an
> unknown or unauthorized caller, a missing record and a record in the wrong
> stage where applicable. If two checks fail, which message wins?
> For a list, give the filters, order, limit and result when no filter is given.

| Status | When | The sender is told |
| --- | --- | --- |
| | | |

> Which settings can change without rewriting a rule? Include units.

| Value | Current setting |
| --- | --- |
| | |

## Q5 · When are two things the same?

> What identifies a person, record or request? Give two values that match and
> two that differ. Do case and spaces matter? What happens if a value is already
> taken? What happens if the same request arrives twice?

## Q6 · What do we keep, show and erase?

> **The business architect.** Name each subdomain, what it owns and which
> workflows it runs. For each record, give its identifier, fields, types and
> links to other records. How many can be linked? Which fields are required,
> fixed, changeable or erased?

| Record | From stage | Workflow | To stage | What changes or disappears |
| --- | --- | --- | --- | --- |
| | | | | |

> **The software architect, with the privacy officer.** Who can see each field?
> What happens on closure or a request to be forgotten? Give retention times.
> Which details must stay out of identifiers, events and logs?

> **The software architect, with the software administrator.** Describe the
> activity entry for every request, including refusals. What must be saved with
> the change? What does the platform log before the domain runs? What else do
> support staff need to diagnose a failure?

| Trail or support record | Keeps | Leaves out | Reviewed by | Removed by and when |
| --- | --- | --- | --- | --- |
| | | | | |

> Define words that could mean more than one thing.

| Term | Meaning | Not to be confused with |
| --- | --- | --- |
| | | |

## Q8 · What names do people and callers use?

> Give the business names. The worker fills in the identifiers. Repeat rows as
> needed and pair each public name with its workflow.

| Kind | Name |
| --- | --- |
| Workflow | `DBWF_<VERB>_<THING>` |
| Event | `DBEV_<THING>_<VERB-ED>` |
| Actor | `DBAC_<WHO>` |
| Public name | <name a caller uses> |

## Q10 · Which examples show that the rules work?

> Use one row per case with concrete sample values. Name the caller and any
> earlier steps needed to set up the case. Show each permission and rule passing
> and failing. Include the message, what changed and what ran next. Use “This
> change” or name the later change or federation needed to run the example.

| Given | Request, with values | What happens | Runs in |
| --- | --- | --- | --- |
| | | | This change |

## Part 3 · Between domains and systems

> The software architect answers. The federation steward and the other domain's
> software architect agree each request between domains.

## Q7 · Who hears about success and what happens next?

> Name the one event each workflow announces on success. Include only facts
> that stay with the record for life. Leave out personal details. Which workflow
> listens, what inputs does it take from the event and why may it act?

| Workflow | Success event | What it carries | Listener and conditions |
| --- | --- | --- | --- |
| | | | |

> **When domains work together**, describe each request sent or served. Who
> calls whom? Which reference and fields travel each way? Give each reply and
> what it starts or stops. Does the caller wait or queue the request? How long
> can it wait? What happens on silence, repeat delivery or exhausted retries?
> Which federation permits the request?

> **When time starts work**, name the record, waiting stage, seconds to wait,
> workflow to start and reason it may act.

> **For an outside system**, what does the workflow ask it to do? Give each
> answer and the result the caller sees. If the service writes something it
> never reads back, say when, who removes it and what happens if writing fails.

> List planned follow-up workflows and what each needs first.

| Change | Workflow | Plan |
| --- | --- | --- |
| | | |

## Part 4 · How it runs

> The delivery platform architect answers, with the platform operator. The
> platform architect decides each need the platform does not yet meet.

## Q11 · What other limits or commitments apply?

> What must keep working as before? Give the response times, volumes and
> availability the domain needs, and how it recovers after a failure. Give any
> day-one settings. If the machine asks where a capability runs or keeps its
> data, give the capability and place. Put open decisions in Q9.

## Part 5 · What waits

> The domain owner answers, with every lead, and confirms the whole request.

## Q9 · What is outside this change or still undecided?

**Out of scope for `CR_<n>`**

> List what must wait and the later change, if known. Identify any agreement
> another domain or the federation steward must make before this work can run.

**Not decided yet**

> Move settled answers to the relevant question. Write “None” when all are settled.

| Question | Current answer, to confirm | Who decides | By when |
| --- | --- | --- | --- |
| | | | |

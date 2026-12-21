# CR_<n> Problem Statement · `<domain>`

| Domain | Change | Workflow | Answered by | Confirmed by |
| --- | --- | --- | --- | --- |
| `<domain>` | `CR_<n>` — <what changes> | <workflows in scope> | <contributors and roles> | <domain owner> |

## How to use this form

Copy to `<domain>/dossier/change_requests/cr_<n>/CR_<n>_REQUEST_<DOMAIN>.md`.
Use the [role guide](../design/draft_2c_design_system_actors_framework.md) to pick
a lead for each part. The questions keep their original numbers so existing
references still work.

- For **CR_0**, answer all questions. Write “None” where nothing applies.
- For **later changes**, describe only what changes. Skip Q1 and Q2 and omit
  unchanged questions. Design 4b (MR-21) calls for one new workflow per later
  change. If a dossier already groups workflows, cover each affected workflow.
- Write in everyday words below each prompt. Replace sample rows and remove unused
  tables. If several workflows are in scope, name the workflow in each answer.
- Put unresolved decisions in Q9. Remove these instructions and quoted prompts
  before numbering. Leave a blank line before each answer. Keep the question
  headings and table columns.

**Worker handoff.** Run `tools/change_request/number_lines.py` on the CR. Keep
assigned numbers. Use a table headed `Clarify` under an unclear line and put the
agreed answer in place. Number new lines. Once the owner confirms the answers,
write the YAML beneath them using [Design 4b](../design/4b_design_change_requests.md)
and the [schema](CR_SCHEMA.md). Cite this CR's lines in `from` or use `header`.
Give new elements fresh IDs and the current `since`. Restate a changed element in
full with its original ID and `since`. Omitted elements carry forward. Run
`check_cr.py` and review the report and full package with the owner before approval.

## Stakeholder staff requirements

> The domain owner answers with the system and subsystem architects.

## Q1 · What is the domain name?

> CR_0 only. Use lower case with underscores.

## Q2 · What problem does this domain solve?

> CR_0 only. Who needs it, what can they do, and why does that matter?
> What decisions does the domain control? If it acts under another authority,
> name that authority. Which other domains does it rely on and what do they provide?
> Which federations may include it, and why?

## Q9 · What is outside this change or still undecided?

**Out of scope for `CR_<n>`**

> List what must wait and the later change, if known. Identify any agreement
> another domain must make before this work can run.

**Not decided yet**

> Move settled answers to the relevant question. Write “None” when all are settled.

| Question | Current answer, to confirm | Who decides | By when |
| --- | --- | --- | --- |
| | | | |

## Front office staff requirements

> The forward-deployed business architect writes the answers with end users.

## Q3 · Who takes part?

> Include people, staff and calling systems. How does the service recognize
> them? Which actions depend on owning a particular record?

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

## Q10 · Which examples show that the rules work?

> Use one row per case with concrete sample values. Name the caller and any
> earlier steps needed to set up the case. Show each permission and rule passing
> and failing. Include the message, what changed and what ran next. Use “This
> change” or name the later change or federation needed to run the example.

| Given | Request, with values | What happens | Runs in |
| --- | --- | --- | --- |
| | | | This change |

## Back office staff requirements

> The forward-deployed software architect leads Q6–Q8 with the administrators.
> The forward-deployed platform architect checks delivery and leads Q11.

## Q6 · What do we keep, show and erase?

> Name each subdomain, what it owns and which workflows it runs. For each
> record, give its identifier, fields, types and links to other records. How
> many can be linked? Which fields are required, fixed, changeable or erased?

| Record | From stage | Workflow | To stage | What changes or disappears |
| --- | --- | --- | --- | --- |
| | | | | |

> Who can see each field? What happens on closure or a request to be forgotten?
> Give retention times. Which details must stay out of identifiers, events and logs?

> Describe the activity entry for every request, including refusals. What must
> be saved with the change? What does the platform log before the domain runs?
> What else do support staff need to diagnose a failure?

| Trail or support record | Keeps | Leaves out | Reviewed by | Removed by and when |
| --- | --- | --- | --- | --- |
| | | | | |

> Define words that could mean more than one thing.

| Term | Meaning | Not to be confused with |
| --- | --- | --- |
| | | |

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

> **When time starts work**, name the record, waiting stage, seconds to wait,
> workflow to start and reason it may act.

> **For an outside system**, what does the workflow ask it to do? Give each
> answer and the result the caller sees. If the service writes something it
> never reads back, say when, who removes it and what happens if writing fails.

> List planned follow-up workflows and what each needs first.

| Change | Workflow | Plan |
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

## Q11 · What other limits or commitments apply?

> What must keep working as before? Include any remaining operating constraints,
> recovery steps or day-one settings. If the machine asks where a capability runs
> or keeps its data, give the capability and place. Put open decisions in Q9.

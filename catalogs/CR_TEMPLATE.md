# `CR_<n>` · [domain name]

> Copy this file to `<domain>/dossier/change_requests/cr_<n>/CR_<n>_REQUEST_<DOMAIN>.md`, and replace each hint
> with your answer. Then the worker, in order (D-56): numbers every line with `number_lines.py`; clarifies
> the lines with you in `Clarify` tables, until you sign; and writes the package as YAML blocks under
> the lines they rest on (`CR_FORMAT.md`).

| Domain | Change | Workflow | Answered by | Confirmed by |
| --- | --- | --- | --- | --- |
| | `CR_<n>`: what this change brings | | The subject-matter expert | The domain owner |

## How to answer

- **The forward-deployed business analyst answers,** in consultation with the business staff as
  required.
- **Use plain business words,** as you would to a new colleague.
- **`CR_0` creates the domain and its first workflow.** Answer every question.
- **`CR_1` onwards adds one workflow, and holds only what it changes** (D57). Skip the questions
  marked *[CR_0 only]*. A new element takes a new id. To change an element, restate it whole under
  its id, with its `since` unchanged. An element the CR leaves out stays as it was.
- **Every question gets an answer.** "None" is a good answer. Put anything not decided yet in Q9,
  with who decides. A blank is not an answer.
- **The analyst reviews the answers with you,** proposes what this form does not ask (such as
  hosting, time limits, day-one lists and who approves changes), and edits the CR once you
  agree. The CR holds only the current answers.

---

## Q1 · What is the domain name? *[CR_0 only]*

*One name, in lower case with underscores.*

## Q2 · What is the domain for? *[CR_0 only]*

*Who it serves, what it lets them do, and why that matters. A short paragraph.*

## Q3 · Who takes part?

*Each kind of person or outside system. Think of end users, the staff who run the service, and
anyone who decides on someone else's case. From `CR_1` onwards, name only those new to the
domain.*

| Who | What they do | What they must never be able to do |
| --- | --- | --- |
| | | |

## Q4 · How does the interaction start and end?

*Tell it step by step, as the user lives it: what the user gives, each check the service makes,
what the service keeps when it succeeds, and what the user is told at each end. If something other
than a person starts it, such as another workflow's announcement or a time of day, say what.*

| Field | Required? | When left out | Valid when |
| --- | --- | --- | --- |
| | | | |

| Status | When | The sender is told |
| --- | --- | --- |
| | | |

*If more than one status can apply, say which comes first. Include the status for a sender the
service will not serve, such as one it cannot tell apart, and what that sender is told: the service
checks who is asking before anything else.*

*How is each entry kept: as typed, or cleaned up? When entries are compared, do spaces at either
end and letter case count? Does an entry of spaces only count as left out? Which characters may each
entry hold: letters from any script, digits, punctuation? May an entry, such as an email address,
hold a space inside it? If the service builds a name or label from what the user enters, such as a
handle, say how it treats spaces inside a name, letters from other scripts, and letter case.*

**Values.** *Settings the business may change without changing the rules, such as a longest name or
a time limit.*

| Value | Current setting |
| --- | --- |
| | |

## Q5 · When are two the same?

*What makes two users, or two of anything the service keeps, the same? Do letter case and spaces
matter? What happens when the same request arrives twice?*

## Q6 · What does the service keep, and what must stay private?

*What it keeps for good, and which items may change. Which personal details must never appear in
an identifier, in an announcement to others, or in the record of requests? Who may see what? How
does a record end: is it ever removed, and what happens when a person asks to be forgotten? How
long are personal details kept after a record closes? Every request, admitted or refused, adds an
entry to the activity trail: say what an entry holds, with no personal details. Add any word a
reader could take two ways to the terms table. If the domain splits into parts that each keep their own
records, such as identity and wallet, name each part and what it covers, and say which part keeps
each record and runs each workflow.*

| Term | Meaning | Not to be confused with |
| --- | --- | --- |
| | | |

## Q7 · Who should hear about it, and what comes next?

*When the interaction succeeds, who else learns of it? Which later workflow picks it up? List the
workflows the business intends.*

| Change | Workflow | Plan |
| --- | --- | --- |
| `CR_0` | | This change |
| | | |

## Q8 · What does the business call this workflow, the request, what happened, and the people?

*Plain words are enough. The worker writes each one in its kind's form.*

| Kind | Name |
| --- | --- |
| Workflow | `DBWF_<VERB>_<THING>` |
| Event | `DBEV_<THING>_<VERB-ED>` |
| Actor | `DBAC_<WHO>` |
| Public name | The name a caller uses, such as `collatz.sequence` |
| Others | As needed by the system |

## Q9 · What is out of scope, and what is not decided yet?

*List what is out of scope, under **Out of scope for `CR_<n>`:**, and say which later change adds
each item. Then list what is not decided yet. A final CR has nothing left in this table.*

| Question | Current answer, to confirm | Who decides | By when |
| --- | --- | --- | --- |
| | | | |

## Q10 · Can you give examples?

*At least one success and one refusal, with real values. Each becomes one of the workflow's run
cases. Most examples run in this change. An example that needs a later change's stages may stay
here, when the rule it shows holds from this change: name that change under **Runs in**, and it runs
there.*

| Given | Request, with values | What happens | Runs in |
| --- | --- | --- | --- |
| | | | This change |

## Q11 · Would you like to add any other information about this problem?

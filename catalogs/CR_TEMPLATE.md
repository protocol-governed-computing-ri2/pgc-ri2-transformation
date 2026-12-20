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

> The domain owner answers this part, with help from the subsystem architect. Ask the federation
> steward about anything that involves federations.

## Q1 · What is the domain name?

> You only answer this once, in CR_0. Pick a short name in lower case, with underscores between
> the words, such as `book_library`.

## Q2 · What problem does this domain solve?

> Imagine explaining this to someone who has never heard of it. Who needs it, what can they do with
> it, and why does that matter to them?
>
> Then tell us where its responsibility begins and ends. Which decisions are the domain's own to
> make? If it acts on someone else's authority, say whose. If it depends on other domains, name each
> one and say what it gives you.
>
> Finally, which federations may include this domain, and why is that all right?

## Part 2 · The workflows and their records

> The business architect answers this part, with the people who will use the domain and the software
> administrator. The software architect takes the privacy, retention and activity trail questions in
> Q6, with the privacy officer and the delivery platform architect.

## Q3 · Who takes part?

> Who will use this, and who runs it behind the scenes? Include any other system that calls it. Each
> one you list becomes an actor of the domain.
>
> For each one, tell us how we'd know it's really them, and whether they may touch everything or only
> what's theirs. A customer, for example, might cancel their own order but nobody else's.
>
> Another system is a special case. We know it only by the name the platform gives it, and no person
> can ever type that name to pretend to be it.

| Who | Identified by | What they may do | What they must never do |
| --- | --- | --- | --- |
| | | | |

## Q4 · What happens from start to finish?

> Tell the story of each workflow from beginning to end. What sets it off? Where does the person type
> something in, and where do they see the result?
>
> We always check first that the caller is allowed to do this. After that, list your other checks in
> the order you want them made. Then tell us what gets looked up or worked out, what changes
> together, and what must stay as it was.

> Now look at each thing a person types in. What kind of value is it, which characters are allowed,
> and how long or how large can it be?
>
> People leave stray spaces, mix capitals and skip boxes, so tell us what to do when that happens. If
> we make up a name or number for them, say how. And if something must be kept exactly as they typed
> it, say so.

| Field | Required? | When left out | Valid when |
| --- | --- | --- | --- |
| | | | |

> What does the person see when it works, and what do they see when it doesn't? Give us the exact
> words for each case.
>
> Don't forget the awkward ones: someone we don't know, someone who isn't allowed, a record that
> isn't there, and a record at the wrong stage, such as an order that has already shipped. If two
> things are wrong at once, which message wins?
>
> If the workflow shows a list, tell us how people can narrow it down, what order it comes in, how
> many entries it shows at most, and what they get when they don't narrow it at all.

| Status | When | The sender is told |
| --- | --- | --- |
| | | |

> Which numbers might you want to adjust later without rewriting a rule? “An unpaid order waits 1
> hour” is a good example. Include the units.

| Value | Current setting |
| --- | --- |
| | |

## Q5 · When are two things the same?

> Think of two people registering as `Ann@example.org` and `ann@example.org`. Is that one person or
> two? Tell us how you'd decide, for each person, record or request you need to tell apart. Give one
> pair that matches and one that doesn't, and say whether capitals and spaces matter.
>
> Then say what should happen when someone uses a value that's already taken, or clicks Send twice.

## Q6 · What do we keep, show and erase?

> **The business architect answers this first part.**
>
> If the domain has distinct areas of work, we call each one a subdomain. Name each one, the records
> it looks after and the workflows it runs.
>
> Then describe each record as if you were designing a paper form. What tells one from another? Which
> boxes does it have, and what goes in each? Which must be filled in, which can change later, which
> never change, and which get erased?
>
> If one record points to another, say how many it can point to. A customer may have many orders, for
> example, but each order belongs to one customer.

| Record | From stage | Workflow | To stage | What changes or disappears |
| --- | --- | --- | --- | --- |
| | | | | |

> **The software architect answers the rest, with the privacy officer and the delivery platform
> architect.**
>
> Go through the fields and ask who should be able to see each one. How long do we keep each record,
> and what happens to it when it closes?
>
> Now imagine a person asks us to forget them. What goes, and what stays? Are there details, such as
> an email address, that must never turn up in an identifier, an event or a log?

> **The software architect and the software administrator** answer this one together.
>
> Picture someone asking next month, “What happened to my request?” What would you need to have
> written down to answer them? Describe the entry we keep for every request, including the ones we
> turned away, and what we save along with each change.
>
> Some requests never reach the domain, because the platform stops them first. What should it note
> about those? And what else would help support staff find out why something failed?

| Trail or support record | Keeps | Leaves out | Reviewed by | Removed by and when |
| --- | --- | --- | --- | --- |
| | | | | |

> Which words might two people here understand differently? Say what you mean by each one, and what
> people tend to confuse it with.

| Term | Meaning | Not to be confused with |
| --- | --- | --- |
| | | |

## Q8 · What names do people and callers use?

> Use the names your business already uses. The worker turns them into the identifiers below, so
> don't worry about the format. Add as many rows as you need, and show which workflow each public
> name belongs to.

| Kind | Name |
| --- | --- |
| Workflow | `DBWF_<VERB>_<THING>` |
| Event | `DBEV_<THING>_<VERB-ED>` |
| Actor | `DBAC_<WHO>` |
| Public name | <name a caller uses> |

## Q10 · Which examples show that the rules work?

> Show us the rules at work, using real-looking values, such as “Ann orders unit `T-001`”. Use one
> row for each example. Say who is asking, and anything that must have happened first.
>
> For every permission and every rule, we need one example that gets through and one that gets turned
> away. Tell us the message the person sees, what changed, and what happened next as a result.
>
> In the last column, write “This change” if it works now. Otherwise, name the later change or the
> federation it has to wait for.

| Given | Request, with values | What happens | Runs in |
| --- | --- | --- | --- |
| | | | This change |

## Part 3 · Between domains and systems

> The software architect answers this part. When two domains talk to each other, agree each request
> with the federation steward and with the other domain's software architect.

## Q7 · Who hears about success and what happens next?

> When a workflow succeeds, it announces one event, like a short notice on a board. What does the
> notice say, and who acts on it?
>
> Other parts of the system may keep that notice for good. So put in only facts that will always be
> true of the record, and never anyone's personal details.
>
> If another workflow picks it up, tell us what it takes from the notice, and why it's allowed to act
> without a person asking.

| Workflow | Success event | What it carries | Listener and conditions |
| --- | --- | --- | --- |
| | | | |

> **When domains work together,** describe each conversation between them. Who asks whom, and for
> what? Which reference and details go over, and what comes back? List each possible reply and what
> it sets in motion or brings to a stop.
>
> Does the one asking wait for an answer, or leave the request in a queue and carry on? How long is
> too long?
>
> Then think about a bad day. What if nobody answers, the same message arrives twice, or we've run
> out of tries? Finally, name the federation that allows this conversation.

> **When time starts work,** such as cancelling an order nobody paid for, tell us which record is
> waiting, at which stage, and for how many seconds. Then say which workflow starts, and why it may
> act without anyone asking.

> **For an outside system,** such as a mail server, tell us what you ask it to do. List every answer
> it might give, and what the person then sees.
>
> Sometimes we write something out and never look at it again, such as an export file. If you do
> that, say when we write it, who clears it away, and what happens if the writing fails.

> What do you expect to build next? List each follow-up workflow, and what has to be in place before
> it can start.

| Change | Workflow | Plan |
| --- | --- | --- |
| | | |

## Part 4 · How it runs

> The delivery platform architect answers this part, with the platform operator. If the platform
> can't do something you need, the platform architect decides what changes.

## Q11 · What other limits or commitments apply?

> What would upset people if it stopped working the way it does today? Start there.
>
> Then tell us how fast it needs to be, how busy it will get, and how much downtime people can live
> with. If it does go down, how does it get back on its feet? Mention any settings it needs on the
> first day.
>
> You may be asked where a particular capability runs or keeps its data. If so, name the capability
> and the place. Anything you're still unsure about goes in Q9.

## Part 5 · What waits

> The domain owner answers this part with every lead, and then confirms the whole request.

## Q9 · What is outside this change or still undecided?

**Out of scope for `CR_<n>`**

> What are you leaving for later, so that nobody expects it now? If you know which change will bring
> it, say so.
>
> Also mention anything we're waiting on from others, such as another domain or the federation
> steward having to agree before this can run.

**Not decided yet**

> It's fine not to know everything yet. Put each open question here, with your best guess so far. Once
> it's settled, move the answer to the question it belongs to. If nothing is open, write “None”.

| Question | Current answer, to confirm | Who decides | By when |
| --- | --- | --- | --- |
| | | | |

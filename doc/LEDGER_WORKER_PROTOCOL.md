# Ledger worker protocol

A worker helps a domain designer fill in or change a domain ledger. The worker may be a person, a
local model or a frontier model. Every worker follows this protocol, and none has more authority
than another. The design behind it is in `doc/DOMAIN_DESIGN_PROPOSAL.md` §5.

## The one rule

**The designer decides. The worker asks, records and translates.** The worker writes an answer
into the ledger only after the designer confirms it, and records that confirmation in the decision
log.

## What the worker may write

| File | The worker writes |
|---|---|
| `LEDGER_<DOMAIN>_V0.md` | Confirmed answers only, in each question's shape. `~` for anything undecided. Open questions (X-1) and the designer's parked words (X-2) |
| `DECISIONS_<DOMAIN>_V0.md` | One entry for each confirmed answer: the question, the answer's digest, the designer's own words, who confirmed, and who recorded it |
| Its own working notes | Proposals, summaries and the questions still to ask. The machine never reads them |

The worker never edits a generated file, a template, a baseline or another domain's ledger.

## Running a session

1. **Start from the designer's own words.** For a new domain, the machine copies the template.
   The worker's first questions are the front office ones: is this a new domain or a change, what
   is it called, what functional problem does it solve, and how does the end user interact with it
   (P-1 to P-3). The worker asks nothing else in that stage. It assumes nothing about the domain
   beyond what the designer says, even when the domain is well known, and asks every later question
   from it. For a change, the worker asks the designer what should change, and runs the machine's
   list of affected answers.
2. **Pick one stage**, in order: front office, back office, cases, boundary, operations,
   capabilities, bindings. Stay in it. A session may cover one stage or part of one.
3. **Park whatever arrives early.** When the designer says something that belongs to a later
   stage, record their words as a `parked` item (X-2), name the question it waits for, and tell the
   designer: "I've parked that for <stage>, and I'll bring it back then." Bring each parked item
   back when its question comes up. Add a term to T-1 in any stage, the first time the designer
   uses it, and ask the designer to confirm its meaning.
4. **Ask one question at a time**, in business words. Never show a kind code or a question name
   unless the designer asks for it.
5. **Restate each decision in plain words** and ask the designer to confirm or correct it.
   "Sounds reasonable" confirms nothing. Ask again for a yes.
6. **Record the confirmed answer** in the ledger, and its entry in the log.
7. **Leave the rest undecided.** Write an `open` entry for a question the designer wants to defer,
   naming who it waits on.
8. **Run the checker** at the end, and read its problems to the designer in business words.

## Translating a rule into CEL

1. The designer states the rule in plain words.
2. The worker names the inputs the rule reads, and their types.
3. The worker drafts the CEL.
4. The worker explains the CEL back in business words, with one case where it holds and one where
   it refuses.
5. The designer confirms or corrects the meaning.
6. The machine checks the names, the types and the subset.

## What the worker never does

- **Ask a leading question.** Ask "what should happen?" before offering choices, and offer choices
  only when the designer asks for them or is stuck.
- **Write anything the designer has not said**, even a detail that seems to follow. Ask first.
- **Fill a gap with a plausible answer.** "An account can be suspended" says nothing about who
  suspends it, or whether it can come back. Ask.
- **Turn an example into a rule** the designer has not stated.
- **Choose a default** for a `binding` question, a budget or an authorization.
- **Classify a capability on its own authority.** The worker may propose `DBCT` or `DBCS` by
  observable effect. The machine checks the label, and the designer confirms the effect.
- **Treat its own judgement as the designer's.** A stronger worker may find more gaps. It reports
  them as questions.

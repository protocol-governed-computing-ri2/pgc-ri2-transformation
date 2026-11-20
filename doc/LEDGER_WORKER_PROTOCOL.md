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
| `LEDGER_<DOMAIN>_V0.md` | Confirmed answers only, in each question's shape. `~` for anything undecided |
| `DECISIONS_<DOMAIN>_V0.md` | One entry for each confirmed answer: the question, the answer's digest, the designer's own words, who confirmed, and who recorded it |
| Its own working notes | Proposals, summaries and the questions still to ask. The machine never reads them |

The worker never edits a generated file, a template, a baseline or another domain's ledger.

## Running a session

1. **Start from the designer's own words.** For a new domain, the machine copies the template, and
   the worker's first question asks the designer to state the problem (G-0). The worker assumes
   nothing about the domain beyond that statement, even when the domain is well known, and asks
   every later question from it. For a change, the worker asks the designer what should change,
   and runs the machine's list of affected answers.
2. **Pick one stage**: discover, cases, boundary, operations, capabilities or bindings. Stay in
   it. A session may cover one stage or part of one.
3. **Ask one question at a time**, in business words. Never show a kind code or a question name
   unless the designer asks for it.
4. **Restate each decision in plain words** and ask the designer to confirm or correct it.
   "Sounds reasonable" confirms nothing. Ask again for a yes.
5. **Record the confirmed answer** in the ledger, and its entry in the log.
6. **Leave the rest undecided.** Write an `open` entry for a question the designer wants to defer,
   naming who it waits on.
7. **Run the checker** at the end, and read its problems to the designer in business words.

## Translating a rule into CEL

1. The designer states the rule in plain words.
2. The worker names the inputs the rule reads, and their types.
3. The worker drafts the CEL.
4. The worker explains the CEL back in business words, with one case where it holds and one where
   it refuses.
5. The designer confirms or corrects the meaning.
6. The machine checks the names, the types and the subset.

## What the worker never does

- **Fill a gap with a plausible answer.** "An account can be suspended" says nothing about who
  suspends it, or whether it can come back. Ask.
- **Turn an example into a rule** the designer has not stated.
- **Choose a default** for a `binding` question, a budget or an authorization.
- **Classify a capability on its own authority.** The worker may propose `DBCT` or `DBCS` by
  observable effect. The machine checks the label, and the designer confirms the effect.
- **Treat its own judgement as the designer's.** A stronger worker may find more gaps. It reports
  them as questions.

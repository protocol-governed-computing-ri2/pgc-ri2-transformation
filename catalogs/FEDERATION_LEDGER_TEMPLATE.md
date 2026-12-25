# FEDERATION_LEDGER_TEMPLATE

identity: `platform::FEDERATION_LEDGER_TEMPLATE`

This template holds every question a federation ledger asks. The process that answers it is
`design/4a_design_dossier_process.md`. The machine starts each new ledger as a copy of it, as
`CR_0_FULL_FEDERATION_LEDGER_<FEDERATION>.md`, and fills in only the federation's name and identity.
The federation's steward answers each question by replacing its `~` with an answer. A machine reads
the answers and the store, and writes the federation's profile, its manifest and, when it creates a
duty, its constitution. Nobody edits what the machine writes.

A federation decides two things: which domain releases compose, with the interactions it admits
between them, and which duties the members owe together. Each member keeps its own ledger, so no
question here asks about a member's insides.

## How to read a question

Each question has a heading, one line of facts, the fields an answer holds, and its answer.

| Mark | Meaning |
|---|---|
| `value` | One answer |
| `many` | A list of answers. `[]` means none |
| `~` | Not answered yet. The machine generates nothing that depends on it |
| seeds | The artifact kinds the answer feeds |
| traces | Where the question comes from |

## Rules

1. Every question stays in every ledger, answered or not.
2. A ledger holds headings, fact lines and answers. All prose goes inside the answers.
3. The machine refuses a ledger whose questions differ from this template's.
4. The same ledger and the same store always give the same manifest.

## F. Federation

### F-1 · federation · What is the federation, who stewards it, and which platform judges it?
`value` · seeds `FPNP` · traces design 2a §2.3
fields: `name`; `purpose`; `steward`, the role that proposes each manifest version; `platform`, the platform profile whose policy judges the manifest
```yaml
~
```

### F-2 · members · Which domain releases does the federation compose?
`many` · seeds `FPMF` · traces design 2a §7.1
fields: `domain`; `release`, the release name, as `<domain>.<m>@<platform>.<n>`. The machine looks up the identity of its executable seal in the store: its binding, or its behavior when the release binds no component
```yaml
~
```

### F-3 · subscriptions · Which published events does one member take from another?
`many` · seeds `FPMF` · traces design 2a §7.1
fields: `publisher`, a member that publishes the event; `event`, the event's word; `subscriber`, the member whose event path takes it. The relay copies each listed event, and nothing else
```yaml
~
```

### F-4 · requests · Which services may one member ask of another?
`many` · seeds `FPMF` · traces design 2a §7.4
fields: `caller`, a member whose workflow requests or asks the service; `provider`, the member that serves it; `service`, the C-7 service of the provider. The relay carries only these queued requests and their replies, and a caller asks only these interactive services
```yaml
~
```

### F-5 · duties · Which duties do the members owe together?
`many` · seeds `FPCN` · traces design 2a §7.5
fields: `duty`, its name; `rule`, one sentence: what each bound member must do; `concerns`, the class of data, kind of record or operation it is about; `covers`, one sentence: what that class covers; `action`, one of erase, keep, disclose, notify, withhold, perform or refrain; `recipient`, who learns something, for a duty to disclose, notify or withhold; `starts`, the `member` and its O-4 `event` that start the duty; `binds`, each member the duty binds, with the `service` of that member that takes the request and the reply outcome it `owes`; `within`, a whole number of seconds the bound members have; `exceptions`, the other duties that come before this one; `answers`, the actor of the starting member who answers for a missing reply; `reason`, why the members owe the duty. The starting member asks each bound member and joins the answers
```yaml
~
```

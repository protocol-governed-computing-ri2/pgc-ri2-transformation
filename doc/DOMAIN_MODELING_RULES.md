# Domain Modeling Rules

The owner accepted these rules in D-79. D-77 and D-78 settled MR-17, MR-19, MR-20 and MR-23.

These rules find a domain's workflows, put them in order and pick the genesis workflow. Each later
workflow builds on the snapshot that the earlier ones leave. The rules rest on D-3 to D-7:

- the workflow is the unit of change;
- workflows connect only through events;
- genesis is the DNP and its genesis workflow together.

Each rule has an id, `MR-n`, and the id never changes.

---

## 1. What one workflow needs from another

Workflow A **needs** workflow B when A can run, or be useful, only after B exists.

| Rule | Need | Example |
| --- | --- | --- |
| MR-1 | **A value the user must first be shown.** The user learns the input only from another workflow's answer | Open message needs a message id. Only list inbox shows one |
| MR-2 | **A record.** The workflow reads or changes a record that another workflow creates | Change a profile needs the account that registration creates |
| MR-3 | **A state.** The workflow moves a record out of a state that another workflow puts it in | Approve needs an application that submit puts in "submitted" |
| MR-4 | **An event.** The workflow starts from another workflow's event | Notify the sender starts from "message delivered" |
| MR-5 | **An actor.** The workflow serves an actor whom another workflow admits | Sign in needs a person whom registration admits |

An input the user already knows, such as the address to write to, needs no other workflow.

## 2. Finding the workflows

The analyst runs every sweep below. The workflow list is complete when every sweep turns up only
workflows already on it. The owner confirms each workflow found, or rules it out of scope and gives
the reason.

| Rule | Sweep | It finds |
| --- | --- | --- |
| MR-6 | **Walk each actor's journey,** from first contact to leaving. Each step where the actor asks the service for something is an intent | The workflows people start |
| MR-7 | **Trace every input to its source** (MR-1). An input whose value comes from no workflow's answer marks a missing workflow | The chicken-and-egg gaps |
| MR-8 | **Walk each record's lifecycle.** A workflow creates every record. A workflow or a timer makes every transition. Every state except a final one has a way out | Create, change and close workflows |
| MR-9 | **Ask who hears each event.** Each listener is a workflow (MR-4). Every workflow announces one event (MR-19). An event with no listener yet waits for one | The follow-on workflows |
| MR-10 | **Give each waiting state a clock,** or record how long it waits as an open question | The workflows that time starts |
| MR-11 | **For each refusal a user can fix, name the remedy,** or record that there is none | Correct, retry and appeal workflows |
| MR-12 | **Ask what staff do:** review the trail, correct a record, answer a request to be forgotten | The staff workflows |

## 3. Putting them in order

| Rule | Order |
| --- | --- |
| MR-13 | **Each workflow comes after every workflow it needs** (MR-1 to MR-5). The needs form a graph without loops. A loop marks a type-3 coupling: the checker refuses it, and the analyst rewrites it as type-2 workflows that events connect (D-4) |
| MR-14 | **When several workflows are ready, the one that the most workflows need goes first.** The count includes needs that pass through other workflows |
| MR-15 | **On a tie, the actor's journey decides.** The step the actor takes first goes first |
| MR-16 | **On a further tie, a workflow that only reads goes before one that changes a record.** A change the user can undo goes before a permanent one |
| MR-17 | **On a final tie, the owner decides,** and the record gives the reason |

## 4. The genesis workflow

| Rule | Genesis |
| --- | --- |
| MR-18 | **Genesis is the first workflow in the order** (MR-13 to MR-17). It therefore needs nothing, and the most workflows depend on it |
| MR-19 | **Genesis is type-1** (D-7). It has one trigger and makes one all-or-nothing change. Like every workflow, it announces exactly one event, on success (D-77). The event leaves out personal details, and the activity trail keeps the audit (D-19) |
| MR-20 | **Genesis brings what its dependents need** (D-78): the record they read or change, the value they are shown, or the actor they serve. In a domain that keeps records, genesis creates the root record (D-7). A domain without records skips this step |

## 5. Every later workflow

| Rule | A later change |
| --- | --- |
| MR-21 | **Each change adds one workflow** (D-3). It builds on the snapshot that the earlier changes leave |
| MR-22 | **A change uses only what earlier snapshots declare and what it declares itself:** a new record, actor, term or event |
| MR-23 | **A change needs only workflows that come earlier** in the order |
| MR-24 | **A change declares its sister workflows,** the ones that events connect to it. It changes only its own workflow and those sisters (D-5) |
| MR-25 | **The machine expands a type-2 workflow into type-1 units** before construction (D-4). MR-13 to MR-17 place each unit in the order, and events connect the units |

## 6. Webmail, worked

| Workflow | Needs | Needed by |
| --- | --- | --- |
| `DBWF_LIST_INBOX`, announces `inbox listed` | Nothing | Open message, mark message (MR-1: the message id) |
| `DBWF_OPEN_MESSAGE`, announces `message opened` | List inbox (MR-1) | Nothing |
| `DBWF_MARK_MESSAGE`, announces `message marked` | List inbox (MR-1) | Nothing |
| `DBWF_SEND_MESSAGE`, announces `message sent` | Nothing: the user knows the address | Nothing |

- **Ready first:** list inbox and send message. Both need nothing.
- **MR-14 picks list inbox:** two workflows need it, and none needs send message.
  **Genesis: `DBWF_LIST_INBOX`.**
- **Then:** open, mark and send are all ready. No workflow needs any of the three, so MR-14 ties
  them.
- **MR-15 puts open before mark,** because a user reads a message before marking it. Sending is a
  journey of its own.
- **MR-16 settles the rest:** open only reads, the user can undo a mark, and a sent message is
  permanent.
- **Each is type-1** (D-77), with its own event.
- **Order:** `CR_0` list inbox, `CR_1` open message, `CR_2` mark message, `CR_3` send message.

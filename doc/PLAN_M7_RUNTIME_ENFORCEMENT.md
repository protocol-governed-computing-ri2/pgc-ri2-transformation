# Plan: M7, runtime enforcement

M7 makes the runtime the last line of defense for a domain's records. M7 is accepted when no
undeclared or unauthorized state change occurs, through any path. It ends with a small address book
page, served through the existing web edge, where the account owner also reviews their request log.

## 1. Where RI-2 stands

The runtime already enforces these rules before or during a run:

- **The authorization and the account check** run before any step. A caller with no account is
  refused, unless the operation creates the account.
- **Record authorization** refuses a request that names another account's record, or an unknown
  one (G3).
- **The scope** lets a module write only declared types and fields. The platform writes the owner
  field and the sign-in name. A link may only join records the caller reaches.
- **One commit per run.** A refusal or a failure discards the run's changes.

The runtime leaves four rules to the generated modules, which a faulty module can break:

| Gap | Example | Law |
|---|---|---|
| A step writes a type its operation never changes | `add contact` also removes a group | K5 |
| A change takes no declared transition | `view contact` updates the contact | K2 |
| A change breaks a declared field rule | two contacts of one account share an email address | C-1 `unique_within` |
| A removal leaves a link behind | `remove contact` keeps its group memberships | C-4 link ends |

A fifth path lies outside any run: a person edits `state/webmail/records.json` by hand. Today the
next run reads the edited store as if construction had produced it.

## 2. What M7 builds

### A. Each change takes a declared transition

The runtime grants each run only the changes its operation declares.

- **The grant comes from the intent's `affects`.** Construction already checks each entry against
  the object type's lifecycle (K2). An entry with no `from` creates a record, one that keeps its
  state updates it, and one into a final state removes it. A link has no state, so its entry says
  in `link` whether the operation `adds` or `ends` it.
- **The door refuses any other write.** The run ends in a closure failure, and the store discards
  its changes. The entry in the request log records the failure.
- **A read operation gets an empty grant.** `view contact` and `list contacts` change nothing.

### B. The store keeps its declared rules at commit

Before it commits, the runtime checks the run's net changes against the declared model:

- every `unique_within` field is unique within its owner;
- every link joins two records that exist;
- every required field holds a value.

A breach ends the run in a closure failure and commits nothing. The modules keep their own checks,
so a person still sees the declared message, such as "Another contact already uses this email
address." The runtime's check catches only a faulty module.

### C. The store matches its last commit

- **Each commit first writes a guard beside the store,** `records.guard`, which names the store's
  digest before and after the commit.
- **The store opens only when its digest is one of the two.** A commit cut short between the two
  writes still opens. A store changed by hand stops the run before any step.

The guard needs no platform change and no new evidence field.

### D. Planted defects, one per path

Each rule gets a planted defect that must fail, run by `run-cases` beside the 19 cases:

| Planted | Must end in |
|---|---|
| `add contact` also removes a group | closure failure, store unchanged |
| `view contact` updates the contact | closure failure, store unchanged |
| `add contact` skips its email check | closure failure, store unchanged |
| `remove contact` keeps its memberships | closure failure, store unchanged |
| a hand-edited store | closure failure before any step |
| the same requests through the web edge | the same outcomes and the same store as `run-cases` |

### E. Webmail CR_1: list groups and review activity

The page needs two read operations that the `CR_0` ledger lacks:

- **list groups.** P-3 says a person sees their own groups, but no operation lists them, so the
  page cannot offer a group to remove.
- **review activity.** C-5 says the account owner reviews the request log. The operation reads the
  caller's own entries and returns them, newest first.

The webmail designer answers both in `CR_1`. Mail, parked in X-2 for `CR_1` and `CR_2`, moves to the
next two change requests.

### F. The address book page

The web edge serves the page from the sealed snapshot, never from code written for webmail:

- **A person gives their name once.** The page carries it to every form, and the platform takes it
  on trust (C7-2).
- **The page shows the caller's contacts and groups** by running `list contacts` and `list groups`,
  and their activity by running `review activity`.
- **Each operation has a form.** A field that names a record offers the caller's own records to
  choose from.
- **Each answer shows its declared message,** from P-3.

Every view and every form runs a declared operation, so the page reaches the store only through the
runtime.

## 3. Order of work

| Step | Delivers | Proves |
|---|---|---|
| 1 | The transition grant (A) | Unit tests, and the planted defects for K5 and K2 fail |
| 2 | The commit check (B) | The planted defects for uniqueness and link ends fail |
| 3 | The store guard (C) | A hand-edited store stops the next run. Collatz passes unchanged |
| 4 | Webmail CR_1 (E) | The ledger checks, the lanes regenerate, and the new cases pass |
| 5 | The page (F), and the web-edge cases (D) | The same requests give the same outcomes through the page |

Each step ends with `regression.sh --clean` run twice, and a SOTU entry.

## 4. What M7 leaves out

- **Account closing**, and with it the removal of an account's log entries. They wait on X-1.
- **Real sign-in.** The name stays taken on trust until mail arrives.
- **One command for the build.** It is M8.

# Plan: M6, the stateful webmail slice

M6 runs the `webmail` `CR_0` model for real. A person signs in, keeps contacts and groups, and every
run case asserts the outcome and the state it leaves behind. M6 is accepted when the `CR_0` model
and its transitions pass their run cases.

## 1. Where RI-2 stands

- **The runtime runs a sealed plan.** It checks the request, runs the authorization, runs each step
  and routes each outcome. Every run writes an execution record.
- **Components run as WebAssembly modules under fuel.** A domain side effect reaches the world only
  through the platform's effect module, which may only append: to the intents-and-receipts log, and
  to the place a side effect is bound to.
- **Nothing reads state back.** Collatz writes a result log and never reads it. No store holds a
  record that a later request can read, change or remove.
- **The platform already declares what M6 needs, without building it.** Its state-and-storage
  artifact lists the store class `mutable_record` and the commit rule `one_transaction_per_execution`.
- **`webmail` has its model, and no behavior beyond its intents.** Its 4 object and link types and
  10 intents meet their laws, but nothing seals or runs them.

## 2. What M6 builds

### A. The genesis reseal

The new kinds and the store capability change the genesis, so M6 starts with a reseal. It seals:

- the vocabulary, listing `object_type` and `link_type`;
- the four staged kind contracts: `PPKC_KIND_CONTRACT_V1`, `PPKC_OBJECT_TYPE_V0`, `PPKC_LINK_TYPE_V0`
  and `PPKC_INTENT_V1`;
- the domain record store and its capability (part B).

Collatz redrafts against the new genesis, and its run cases must pass unchanged.

### B. The governed record store

The platform gains one store class in use: **a record store per domain.**

- **It holds records by object type and identifier.** One file per domain under `state/<domain>/`
  holds them.
- **Each execution commits once, or not at all.** The runtime stages every write in memory. It
  commits only when the run ends in a declared outcome, by writing a new file and renaming it over
  the old one. A refusal or a closure failure commits nothing (SM-7a, K6).
- **The service assigns each identifier from a counter the store keeps.** The record keeps the value,
  so a replay gives the same identifier (EX-17).
- **A platform capability serves the store,** as a module like the effect module. The host links
  only that module to the store's primitives: read a record, list records, stage a write. A domain
  never touches the store directly.
- **Record authorization runs before any step.** For each input that `on_record` names, the runtime
  reads the record and refuses with "Not authorized." unless its owner field names the caller's
  account. An unknown record gets the same answer (G3).
- **The caller's account comes from the caller's identity.** The runtime looks the account up by
  sign-in name, never by an identifier in the request.

### C. The behavior lane for many operations

The behavior generator handles one operation today. It grows to write the whole `webmail` lane:

- one actor, and one ingress and one egress per operation;
- one workflow per operation, built from the ledger: the input rules of O-2, record authorization,
  uniqueness checks from C-1, and one store step per entry of the intent's `affects`;
- capability contracts for the store steps, and one domain side effect for each kind of change,
  generated as a small WebAssembly module that reaches the records only through the platform's door.

Collatz's lane must still regenerate byte for byte.

### D. Run cases that assert state

Each O-5 case gains:

- **a state it starts from,** reached by running earlier requests through the same door. "ann's
  account, holding Carol" becomes: sign in as ann, then add Carol;
- **the state it leaves behind,** checked by reading the store after the run.

`run-cases` grows to run the setup requests, the case's request, and the state check. Every
transition of every object type is taken by at least one case. A planted defect, such as a store
step that writes outside its declared fields, must fail its case.

### E. The operation record

The execution record holds every request, answered or refused. It must leave out content (C-5): a
contact's name and email address, and the sign-in name. The record keeps a digest of each input the
domain marks as content, in place of its value.

## 3. Order of work

| Step | Delivers | Proves |
|---|---|---|
| 1 | The reseal (A) | Collatz passes on the new genesis. The new kinds are admitted |
| 2 | The record store and its capability (B) | Unit tests: a commit is whole or absent, and a replay assigns the same identifier |
| 3 | Record authorization and the account lookup (B) | A request for another account's record is refused before any step |
| 4 | The `webmail` behavior lane (C) | Construction admits it, and Collatz is unchanged |
| 5 | One module per operation, linked to the store door, and run cases with state (D) | The component checks pass. The 15 cases pass, and each transition runs at least once |
| 6 | The operation record (E) | The record shape check finds no content |

## 4. What M6 leaves out

- **The web page for contacts.** It is M7.
- **Laws K1, K3 to K5, and G2.** They wait for M4 and M5 to resume.
- **Mail and any provider.** They arrive with `CR_1`.

## 5. The owner's decisions

1. **The reseal is narrow.** It seals only what M6 needs: the vocabulary, the four staged kind
   contracts and the record store. R9 to R11, the constitution renames, the shared constitution
   folder and the end of artifact versions follow in a later reseal. Collatz redrafts twice.
2. **A case reaches its starting state through earlier requests,** through the same door a person
   uses. The worker restates each O-5 `given` as requests, and the owner confirms each one.
3. **The operation record keeps a digest of each content input,** in place of its value. A checker
   can match two requests without reading their content.
4. **Each domain declares its own store side effects, and Architecture §15 holds.** `webmail`
   declares one side effect for each kind of change, as small generated modules. Each reaches its
   records only through the platform's door, `PBCS_STORE_RECORDS`, as Collatz's side effect reaches
   the world only through the effect module. The capability map lets `mutable_record` imply that door.

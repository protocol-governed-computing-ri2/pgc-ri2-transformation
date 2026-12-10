# TI_ and TE_ — Transport Ingress and Egress of a Domain Atom

TI_ declares how a run starts. TE_ declares what a run returns. Neither persists data.

## 1. Roles

| Artifact | Declares | RI-2 kind |
|---|---|---|
| WF_ intent | The input schema, once | `DBWF` |
| TI_ | Each activation path, and how it fills the intent's inputs | `DBTI` |
| TE_ | Each outcome's result class, and what the caller receives | `DBTE` |

- Each DA has exactly one TI_ and one TE_. Its workflow names both.
- TI_ and TE_ are contractual. They reference nothing operational (rule GO-5).

## 2. TI_ — activation paths

A TI_ declares one or more paths. Each path fills every required input of the intent.

### 2.1 Command path

An actor asks for the action. This is RI-2's ingress today.

| Field | Holds |
|---|---|
| `operation_identity` | The public name a caller uses |
| `authorization` | The actor rule, its refusal message, and the caller's account and owned records |
| `normalization` | How each entry the caller sent becomes an input |

### 2.2 Event path

Another DA's event starts the run. This is new.

| Field | Holds |
|---|---|
| `event` | The event that starts the run |
| `authorized_by` | The standing policy that authorizes the action |
| `inputs` | For each input, the carried value it comes from |

Rules:

- Every required input is mapped. Construction refuses a gap.
- No mapping is inferred from matching names.
- The event grants no authority. `authorized_by` does.
- The run processes each event once, by event identity.

### 2.3 Example

```yaml
declaration:
  paths:
    - command:
        operation_identity: coverage.enroll_dependent
        authorization: {when: 'actor.name == "clerk"', refuses_with: "Only a clerk may enroll."}
        normalization:
          - {input: dependent, from: "the dependent's person id"}
          - {input: guardian, from: "the guardian's person id"}
    - event:
        event: nhc.identity::DBEV_GUARDIANSHIP_ESTABLISHED
        authorized_by: nhc.coverage::DPCN_COVERAGE#dependents_of_a_covered_guardian
        inputs:
          - {input: dependent, from: child}
          - {input: guardian, from: guardian}
```

## 3. TE_ — outcomes and outputs

| Field | Holds |
|---|---|
| `result_classes` | Each outcome's result class, and the sentence a person sees |
| `normalization` | How each output becomes what the caller receives |

- Every outcome maps to a class: accepted, refused, invalid or unavailable.
- Missing data never implies an outcome.
- An output may reference a State Atom the run created or changed.

## 4. Values

- Each input and output is a typed value in the field language.
- A value may be a reference to a State Atom: `{type: reference, of: <record type>}`.
- A reference grants no access. The reader resolves it under its own declared reads.

## 5. The run's path

```
command or event
      │
     TI_   picks the path, authorizes, fills the intent's inputs
      │
     WF_   runs its steps; each step calls a CC_, realized by a CT_ or CS_
      │    CS_ steps make the transitions the intent declares
      │
     TE_   maps the outcome and outputs
      │
     EV_   one instance on success (D-77)
```

## 6. Run record

Each run records:

- its run identity, its DA and its snapshot;
- the path taken;
- the initiating actor, or the triggering event's identity;
- the authority basis and its decision;
- the input digest, the outcome and the transitions made.

RI-2's run record holds most of these today. The path and the triggering event are new.

## 7. RI-2 today and the change

| Part | Today | Change |
|---|---|---|
| Input schema | WF_ intent (D60) | None |
| Command path | The ingress's three fields | Moves under `paths` as `command` |
| Event path | None | New, with mapping and standing policy |
| TE_ | Result classes and normalization | None |
| Deferred outcome | None | Waits for asynchronous runs |

## 8. Invariants

1. The WF_ intent holds the input schema. TI_ only maps paths onto it.
2. Every path fills every required input. No mapping is inferred.
3. Each path names who authorizes the action.
4. TI_ and TE_ never persist data.
5. A reference grants no access.
6. Each run records its path and its trigger.

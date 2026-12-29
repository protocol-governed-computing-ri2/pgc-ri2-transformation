# The short form of a translation

A change's contracts say in words what a domain does. Its translation says the same in fields, so that the
machine can project a ledger from it. In the short form, a person writes each thing once: what the operations
share stands at the top, and each operation says only what is its own.

`tools/change_request/translation_to_package.py` reads the short form as the full package of `doc/CHANGE_REQUESTS.md` §2.
The package, the digest its owner approves and everything projected from it are the same as if each
element stood in full.

**The tool hides no default.** A field that an operation leaves out comes from the file's own `shares`, or it
stays out. The few defaults of the form itself, such as `type: text`, stand in the tables of sections 3 to 5.

## 1. One operation

```yaml
workflow.change_contact_email:
  public_name: contacts.change_email
  who: themselves
  reason: only the person asks for their own new current email
  does: change
  thing: contact
  may_change: the waiting email
  inputs:
    contact: {means: "the contact's current email address", by: current email, enters: false}
    waiting email: the new email address
  rules:
    valid_email: {uses: valid_address, address: waiting email}
  outcomes:
    new email waiting: Sign in with your new address, and confirm it. Until then, nothing changes.
    refused, wrong stage: You cannot change your email at this stage.
    refused: Not authorized.
  finds: {contact: {missing: refused, out_of_state: "refused, wrong stage"}}
  affects: {contact: {change: waiting email, from: registered, to: registered}}
  updates: the waiting email
  event: {event: new email waiting, carries: [contact]}
  cases_rest_on: testing.cast, testing.defaults, testing.notation, testing.after_notice, policy.found_by_email
  rests_on: step.wait, policy.waiting_email, input.start, contact, waiting_email, rule.permission, rule.stage, end.waiting
```

It gives three elements: the workflow, its rule `change_contact_email/rule.valid_email` and its event
`event.new_email_waiting`.

## 2. What operations share

The file starts with `form: short 1`. Five sections may follow, before the elements.

| Section | Each entry | Used by |
| --- | --- | --- |
| `shares` | One value that every operation takes for a field it leaves out | Operations, events and cases |
| `groups` | People or members who may start the same operations | `who` of an operation |
| `rules` | One condition that several operations check | `uses` in an operation's `rules` |
| `waits` | The states a listener waits for, and its answer in every other state | `when` of a listener |
| `starts` | A situation that several cases start from | `start` of a case |

**`shares`** takes these fields. A value may also differ by what the operation `does`, as in
`updates: {read: nothing, query: nothing}`.

| Field | Fills in |
| --- | --- |
| `subdomain`, `type`, `sisters` | The same field of the operation |
| `saved_together` | What a commit holds beside the records that the operation affects |
| `refuses_with`, `trail`, `checked` | The grant's message, what the trail keeps, and when the platform checks it |
| `through`, `sees`, `updates` | The same field of the operation's interface |
| `carries`, `heard_by` | The same field of each event |
| `cases_rest_on` | The clauses that cases rest on, beside their own |
| `refused_keeps` | What a refused case leaves behind |

**A group** gives its `actors`, or its name is the actor. It gives the facts they prove in `needs`, and `account: true`
when they must have one. `limited_to` is a condition that holds for this group alone, as in *their own contact*. When an
operation admits a limited group beside roles without a limit, the tool writes the guard that lets those roles
pass:

```yaml
groups:
  themselves: {actors: [person], needs: [controls the address], limited_to: contact.current_email == actor.name}
  staff: {actors: [contacts administrator], needs: [controls the address]}
```

`who: themselves, staff` then gives the guard
`actor.role == 'contacts administrator' || contact.current_email == actor.name`. The tool refuses two groups that each
have a limit, because either could then pass on the other's condition. Such an operation writes its own `guard`.

**A shared rule** names in `takes` what it needs, and each operation says which input fills it:

```yaml
rules:
  valid_address:
    takes: [address]
    holds: address.matches('^ *[^@ ]+@[^@ ]+[.][^@ ]+ *$') && !blank_inside(address)
    refuses_with: Please check your current email.
```

An operation may give a `refuses_with` or a `reason` of its own beside `uses`.

## 3. The fields of an operation

`doc/CHANGE_REQUESTS.md` and `CR_SCHEMA.md` give the meaning of each field. The short form writes these
in another way. Every other field stands as it does in full.

| Field | Write | When it is left out |
| --- | --- | --- |
| `who` | Groups or actors, each parted by a comma | The tool refuses the operation |
| `needs`, `account`, `guard` | Only when they differ from what the groups give | The groups' own |
| `reason` | Why these may start it | No reason |
| `inputs` | A name and what it means. Or a mapping, with `type`, `required`, `when_empty`, `by`, and `enters` for the words a person sees | `type` is `text`, `required` is true, and `enters` is what the input means. `enters: false` says that nobody enters it |
| `outcomes` | A list. Or a mapping from each outcome to the words a person reads | An outcome is `refused` when its name starts so, and `accepted` otherwise. A mapping with `class` says otherwise |
| `rules` | Each rule by its name, in full or with `uses` | The operation has no rule of its own |
| `event` | The event's name, or a mapping with what it means and carries | Name in `announces` an event that stands elsewhere |
| `cases_rest_on` | The clauses its cases rest on, beside their own | What `shares` gives |

An operation that only members start always says `through` itself: a value shared by web pages would be wrong there.

The operation's own name gives `operation` and the intent. `package_to_ledger.py` works out the rest.

## 4. Cases

The section `cases` lists the run cases in the order of the story.

```yaml
cases:
  change_contact_email/case.invalid_email:
    caller: bachi.peachy@omnibachi.org
    start: registered
    request: {contact: bachi.peachy@omnibachi.org, waiting email: bachi.peachy@omnibachi}
    refused_by: valid_email
    because: the domain holds no dot
```

| Field | Write | When it is left out |
| --- | --- | --- |
| `start` | A situation from `starts` | Give `after` and `given` in the case |
| `refused_by` | The rule that refuses it, or `grant` | Give `then` |
| `then` | The outcome | It is `refused`, when `refused_by` stands |
| `shows` | What the person sees beside the message | The message of the rule, the grant or the outcome. An empty `shows` says that no message is expected |
| `keeps` | What the case leaves behind | `refused_keeps`, when the case is refused |

## 5. Every other element

Terms stand in the section `terms`, each with its meaning. Every other element stands under its permanent
name, with the fields of its value. An element whose value is a list gives it under `items`.

Any element may say four things about itself:

| Field | Write | When it is left out |
| --- | --- | --- |
| `title` | A short sentence for people. The drawn views of the rules and the run cases show it | The words of its name |
| `rests_on` | The clauses it rests on, each parted by a comma. In an operation, a rule or a case, a name means the operation's own contract first | The clause of its own name. A listener rests on its operation's clause |
| `feeds` | The questions it answers | The questions of its kind (`doc/CHANGE_REQUESTS.md` §3) |
| `label` | `accepted default`, `popular choice` or `platform constraint` | `decision` |

An element always rests on the clause of its own name, when a contract holds one. Every clause still needs an
element, so nobody can add a clause and forget to translate it.

## 6. A later change

A later change reads everything the changes before it share. It may declare a shared entry again, with
the clause that asks for it:

```yaml
form: short 1
groups:
  staff: {actors: [contacts administrator, contacts clerk], needs: [controls the address], rests_on: policy.clerk}
```

The tool then replaces each earlier element this changes, here every operation the staff may start. Each rests on the
clause that the entry names. `translation_to_package.py reach` lists them, and the change's diff shows each answer that moves.

## 7. What the tool refuses

It names each mistake: a field or section the form does not know, a name that nothing declares, a shared
entry that nothing uses, an operation that announces no event, and an element that rests on no clause. It also
refuses one operation for two groups that must prove different facts, because one grant asks everybody for the
same.

## 8. Commands

| Command | Does |
| --- | --- |
| `translation_to_package.py full <parent> <transformation>` | Prints the translation in full |
| `translation_to_package.py reach <parent> <transformation>` | Lists each earlier element that a shared entry of this change replaces |

A translation in full stays valid. A person may write one change in full and the next in the short form.

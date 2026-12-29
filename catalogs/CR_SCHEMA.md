# CR Schema

> Drawn by `template_to_schema.py` from RI-2. Do not edit: run it again when RI-2 changes. An analyst writes a
> package from the CR, `doc/CHANGE_REQUESTS.md` and this schema, and never reads RI-2
> (D-33).

| RI-2 source | Digest |
| --- | --- |
| `catalogs/DOMAIN_LEDGER_TEMPLATE.md` | `4b6e9ce1b02dface` |
| `catalogs/DOMAIN_LEDGER_LAWS.md` | `8044e3a3b736888c` |
| `pgc-ri2-snapshot/SPECIFICATION.md` | `3ef2a4da852ed893` |
| `doc/DECISIONS.md` | `897f40410e9c2e1b` |
| `pgc-ri2-conformance/web_contacts/dossier/CR_0_FULL_DOMAIN_LEDGER_WEB_CONTACTS.md` | `6ab1247d3c0ce221` |
| `pgc-ri2-conformance/web_fun/dossier/CR_0_FULL_DOMAIN_LEDGER_WEB_FUN.md` | `495dea5112cd0250` |
| `pgc-ri2-conformance/web_shop/dossier/CR_0_FULL_DOMAIN_LEDGER_WEB_SHOP.md` | `a687d299c50012a7` |
| `tools/lib/ledger.py` | `ec59f1f253b69369` |
| `tools/lib/model_view.py` | `5522e59a4697f8a4` |
| `tools/lanes/ledger_to_run_cases.py` | `4bbd139a9d768f5d` |
| `tools/lanes/ledger_to_behavior.py` | `6c4ba2326eb6fdda` |
| `KIND_DEFINITION/PPKD_RECORD_TYPE.md` | `b515876793f16fd5` |
| `KIND_DEFINITION/PPKD_RELATION_TYPE.md` | `e65d62432ee02035` |
| `KIND_DEFINITION/PPKD_ATOMIC_WORKFLOW.md` | `3a7243fc4a2bfd90` |
| `KIND_DEFINITION/PPKD_TRANSFORM.md` | `90fe364872e0b211` |
| `KIND_DEFINITION/PPKD_SIDE_EFFECT.md` | `4ab5cd662fbbef54` |
| `KIND_DEFINITION/PPKD_SERVICE_CONTRACT.md` | `6804585d3b729a4f` |

## 1. Each block kind, and the RI-2 answers it gives

A block's YAML holds the fields its question names. Any other key stays in the package, and the
projection drops it. `many` means a list of items, `value` one mapping, `one` exactly one of the
listed answers.

### DN

- **P-1 · domain** · `value`: Is this a new domain or a change to an existing one, and what is it called?
  - fields: `change`, either `new` or `existing`; `name`, suggested for a new domain
- **P-2 · problem** · `value`: What functional problem does the domain solve, in the designer's own words?
  - fields: `statement`, `leaves_out`, `clarified`, each question the worker asked, with the lines that answer it. A worker may copyedit the statement only with the designer's confirmation, and asks every later question from it.
- **P-4 · platform_support** · `many`: What do support staff need from the platform to run the domain?
  - fields: `need`, such as a console log for troubleshooting; `for`; `kept`
- **P-5 · application_support** · `many`: What does the domain keep or do for support staff that the end user never sees?
  - fields: `need`, `keeps`, `reviewed_by`, `removed_by`
- **B-1 · owner** · `value`: Who decides this ledger?
  - fields: `owner`
- **B-2 · authority_claim** · `one`: Is the domain an authority, or a concern of one?
  - answers: `authority`, with its `basis` and optionally its `owner`, the principal who owns the domain, holds the role `domain owner` without a holding record and assigns every other role; or `concern`, with the authority it is a concern `of`
- **B-3 · depends_on** · `many`: Which other domains does it read, through what they declare?
  - fields: `domain`, `surface`
- **B-8 · federations** · `many`: Which federations may compose the domain?
  - fields: `federation`, the federation's name; `reason`, why the domain's authority lets it compose the domain. A federation's manifest may list the domain only when its sealed profile names that federation. `[]` means none may

### AC

- **B-4 · actor** · `many`: Who may call the domain, and how does the platform identify them?
  - fields: `actor`; `kind`, one of `person` (any signed-in principal acting as themselves), `role` (a principal acts in it only while they hold it) or `member` (another member of the federation, which never calls by command); `identified_by`, the method by which the platform knows them, one of `a mailed link`, `a member's key`, `a sign-in through a member` or `a declared name`; `signs_in_through`, for a sign-in through a member, that member and its service, `from` and `service`, so the domain sees the caller only under the reference that service gives; `proves`, the facts about the caller that the method proves, among `controls the address`, `holds the key` and `one principal per person`, or `[]` for a declared name; `lasts`, how long one identification lasts, and what ends it; `trusts`, what the method takes on trust: `covers`, `looked_at`, what the owner looked at before they decided to trust it, and `look_again`, when to look again

### TM

- **T-1 · terms** · `many`: What does each term the domain uses mean?
  - fields: `term`, `means`. The worker adds a term when the designer first uses it, and the designer confirms its meaning.

### SD

- **B-7 · subdomain** · `many`: Which parts of the domain own their own records?
  - fields: `subdomain`; `purpose`, one sentence: the part of the business it covers. When the answer names subdomains, each C-1 state, C-4 link and O-1 operation names its one subdomain. An empty answer means the domain is one subdomain, named after the domain

### SP

- **B-9 · separation** · `many`: Which acts does the domain keep apart, so nobody decides too much alone?
  - fields: `roles`, two or more roles that one principal never holds together; or `operations`, each operation that a role may command and that changes a record about a person, with `own_record`, either `refused` or `allowed`, whether the role's holder may act there on a record about themselves; `refuses_with`, for `refused`, what the holder reads; `reason`, why the domain keeps the acts apart, or lets one person do both. Construction refuses the domain while such an operation has no answer

### DS

- **B-10 · disclosure** · `many`: Who may learn each protected value, and why?
  - fields: `classes`, one or more classes that protect a C-1 field, or `operation` with `outcome`, an outcome that reveals that a protected value is already in use; `to`, the B-4 actor who may learn it; `about`, either `themselves` or `anyone`, whose values the actor may learn; `reason`, why the actor needs it. Construction refuses the domain while an operation shows a protected value to an actor without one, and while a disclosure opens a value that no operation shows

### RC

- **C-1 · state** · `many`: What does the domain remember?
  - fields: `state`; `identity`, a field, several fields, or an identifier the service assigns, from a counter or as a keyed address; `subdomain`, the B-7 subdomain that owns it; `fields`, each with its `type`, `role` (identity, attribute or lifecycle), `required`, `unique_within`, `held_in`, the lifecycle states in which a record holds its unique value, when a state such as cancelled frees it, `refuses_with`, `numbered_within`, the other fields within whose values the store numbers it, `normalize`, `lower case trimmed` for a value the platform stores and compares in that form, `names_principal`, `true` for a field that holds the name or the reference the domain knows a person by, `awaits_proof`, `true` for a field that holds a name a person asked for and has not proved yet, which a B-5 `guard` may compare with the caller and which decides nothing else, and `protected`, the classes that protect the field, in the domain's own words, for a value that reaches a person or a member only by a disclosure B-10 states; `same_when`, how two identities compare, either exactly or ignoring case and repeated spaces; `key`, the field unique within the service that keys the view people read; `reserves`, the fields that share one reservation, so a value held in any of them is unavailable to every other record in any of them; `object_owner`, the field that names the owning account; `lifecycle`, with its `states`, `initial`, `final` and `transitions`, each `from`, `to` and `by`; `written_by`

### LC

- **C-1 · state** · `many`: What does the domain remember?
  - fields: `state`; `identity`, a field, several fields, or an identifier the service assigns, from a counter or as a keyed address; `subdomain`, the B-7 subdomain that owns it; `fields`, each with its `type`, `role` (identity, attribute or lifecycle), `required`, `unique_within`, `held_in`, the lifecycle states in which a record holds its unique value, when a state such as cancelled frees it, `refuses_with`, `numbered_within`, the other fields within whose values the store numbers it, `normalize`, `lower case trimmed` for a value the platform stores and compares in that form, `names_principal`, `true` for a field that holds the name or the reference the domain knows a person by, `awaits_proof`, `true` for a field that holds a name a person asked for and has not proved yet, which a B-5 `guard` may compare with the caller and which decides nothing else, and `protected`, the classes that protect the field, in the domain's own words, for a value that reaches a person or a member only by a disclosure B-10 states; `same_when`, how two identities compare, either exactly or ignoring case and repeated spaces; `key`, the field unique within the service that keys the view people read; `reserves`, the fields that share one reservation, so a value held in any of them is unavailable to every other record in any of them; `object_owner`, the field that names the owning account; `lifecycle`, with its `states`, `initial`, `final` and `transitions`, each `from`, `to` and `by`; `written_by`

### LK

- **C-4 · link** · `many`: How does one thing the domain remembers link to another?
  - fields: `link`; `from` and `to`, each a state C-1 declares; `cardinality`, one of one to one, one to many or many to many; `when_from_goes` and `when_to_goes`, each one of ends the link, removes the other or refuses; `subdomain`, the B-7 subdomain that owns it

### EV

- **O-4 · announces** · `many`: Which events does each operation announce?
  - fields: `operation`; `event`, named once in the domain; `carries`, the C-1 states the operation affects whose identifiers the event carries; `meaning`, one sentence for the fact the event reports; `subject`, the carried state the fact is about, when the event carries more than one; `fields`, for each carried state, the fields the event carries with it; `published`, `yes` when other members of a federation may subscribe to the event

### LS

- **O-6 · listens** · `many`: Which operation does an event start?
  - fields: `operation`, the O-1 operation the answer starts; one of `event`, `request` or `reply`, what starts it; `from`, the member whose event, request or reply it is; `by`, for another member's event, the operation there that announces it; `outcome`, for a reply, the reply's outcome; `inputs`, one for each input of the operation the answer fills, each with `input` and one of `carried`, `field`, `value` or `about`; `when`, for a join, the `carried` state or the record a reply is about, and the lifecycle states it must stand `in`, and `otherwise`, for each other state the arrival can find the record in: the states `in`, the `answer`, `a later path starts it` or `it no longer matters`, and the `reason`; `holds` in CEL over `event`, the values the event carries, when the domain acts only on some of them; `refuses_with`, with `holds`; `reason`, why the domain lets the answer start the operation. An `event` is an O-4 event another operation announces, or with `from` an event another member of a federation publishes: each input then names `carried`, one of the C-1 states the event carries, and `field`, one of the fields O-4 says the event carries with that state, or none for the state's identifier, or `value`, a fixed text in place of `carried`. A `request` names a C-7 service the domain serves, with `from`, the member whose requests start the operation: each input then names `field`, one of the fields the service takes, or `value`, a fixed text. A `reply` names the C-7 service of the member `from` that the domain asked, with `outcome`, the reply's outcome: each input then names `about`, which takes the record the request was about, or `field`, one of the fields the reply gives; and `when` names only `in`, the lifecycle states that record must stand in. The event, request or reply grants no authority: the answer is the owner's grant. The machine writes it as a start path of the operation's workflow, and its reason as a row of the domain constitution

### DL

- **O-7 · waits** · `many`: Which operation does time start?
  - fields: `operation`, the O-1 operation time starts, which changes an existing record of the C-1 state `record`; `record`; `state`, a lifecycle state of the record that is not final; `after`, a whole number of seconds the record may stand in the state; `reason`, why the domain lets time start the operation. The run takes only the record that waited. The answer is the owner's grant. The machine writes it as a start path of the operation's workflow, and its reason as a row of the domain constitution

### WF

- **O-1 · operation** · `many`: What does the domain do when asked?
  - fields: `operation`, `does`, one of create, change, read, query or compute; `thing` it acts on, which in a domain that remembers state is one C-1 state, one C-4 link or the C-5 record; `subdomain`, the B-7 subdomain it belongs to; `creates`; `may_change`; `keeps`; `inputs` as name and type, and for an optional input `when_empty`, the value it takes when left empty, and for an input named after a C-1 state `by`, a field of that state unique within the service, whose value the input gives in place of the record's identifier; `outcomes`; `refuses`, each outcome that reports a value already used, and what it names: a C-1 field of `thing`; a C-1 state the operation affects, whose identity the value already holds; or a one to one C-4 link the operation adds, which the found record already has; `finds`, each input that names a record by its identifier, with `missing`, the outcome when no record has it, and `out_of_state`, the outcome when the record is in none of the `from` states of `affects`, or, for a record the operation does not change, in none of the states `in` lists; `works_out`, the C-2 computation the operation runs before it changes anything; `filters`, for a query: `match`, each input and the field it matches; `same_when`; `states`, the lifecycle states it lists; and `when_none_given`, either lists nothing or lists every record; `shows`, for a read, each C-4 link whose records it shows beside the record; `visible`, for a read or a query, the C-1 fields of `thing` it shows, and no other; `at_most`, for a query, the most records it shows, in the order they were created; `answers`, for a query, the name under which it answers only whether a record matches, and nothing else; `ends`, each capability outcome and the operation outcome it ends with, or `goes on` for an outcome of `works_out` after which the operation continues; `routes`, each with `when` in CEL and `to`; `affects`, each state or link the operation changes, with its `change`, and for a state the `from` and `to` lifecycle states, where `from` lists every state a change leaves when it leaves several, `sets`, the fixed values a created record takes, `copies`, each field the record takes from one of the operation's inputs or, in a change to one record, from another field of that record when no input has its name, and `erases`, the fields of the changed record it erases, each an optional attribute that no O-4 event carries, and `every`, for a change to all the records of one owner, the C-1 reference field that holds the owner, whose record the operation takes as an input; and for a link `link`: adds or ends, and the whole set commits as one atomic change; `requests`, each queued service request the operation makes when it ends in `on`, one of its outcomes: `from`, the member that serves it; `service`, the C-7 service there; `about`, the C-1 state the operation affects that the request is about; and `takes`, each field the service takes and where it comes from: one of the operation's inputs, where an input that names a record crosses as the member's own reference for it, or `reference`, the member's own reference for the record; `asks`, the interactive request the operation makes before it acts: `from`, the member that serves it; `service`, the C-7 service there; `takes`, each field the service takes and the operation input it comes from; `gives`, each reply field the operation uses, with its `type`, and `as`, the input of the action it fills; and `ends`, each reply outcome and `no reply`, with `goes on` or the operation outcome it ends with. A queued request commits with the run. An interactive request waits for its reply inside the run, and the run keeps none of the reply's fields
- **B-5 · authorization** · `many`: Who may start each operation, and what must the platform know about them?
  - fields: `operation`; `actors`, each person and role that may command the operation, and each member whose request or reply starts it (O-6); `needs`, for an operation a person or a role may command, the facts about the caller that the platform must have proved, in the words of B-4's `proves`; `account`, true when the platform finds the caller's account by their name before the operation runs, so the operation reaches only the records that account owns; `on_record`, the inputs that name a record the caller's account must own; `guard` in CEL, over the caller's name or role and the record the operation names, which the state operation checks (`3f` §4); `refuses_with`, `keeps`, `checked`, `reason`
- **B-6 · public_operation** · `many`: Which operations are offered from outside?
  - fields: `operation`, `public_name`, `result_classes`, each outcome with its result class; `says`, for an outcome a rule or the authorization does not refuse, the sentence a person sees (P-3); `adds`, for such an outcome, the words its sentence gains when a condition in CEL over the inputs holds, each with `when` and `words`
- **P-3 · interface** · `many`: How does the end user interact with the domain?
  - fields: `through`, such as a web page; `enters`; `sees`; `updates`; `messages`

### CP

- **C-2 · computation** · `many`: Which values does the domain work out?
  - fields: `value`, `types`, each value's type; `by`, `from`, `reads_only`, `budget`, `outcomes`

### EF

- **C-3 · effect** · `many`: What does the domain write out that it never reads back?
  - fields: `effect`, `by`, `after`, `writes`, each field with its `type` and what it `means`; `reads`, `mode`, `removed_by`; `when_it_fails` and `when_unknown`, each with the `outcome` the operation then ends with and what it `shows`: the first when nothing was written, the second when nobody can say whether it was

### OS

- **C-6 · outside** · `many`: Which outside system does an operation reach, and what does it ask there?
  - fields: `operation`; `reaches`, an outside system the platform offers, such as a mail server; `asks`, what the operation asks of it, one of list, open, mark or send; `answers`, each answer the system gives and the operation outcome it ends with; `gives`, each output of the answer, with its `type` and what it `means`

### SV

- **C-7 · serves** · `many`: Which requests does the domain serve for other members?
  - fields: `service`, a word, named once in the domain; `takes`, each field a request holds, with its `type`; a field named `reference` holds the caller's own reference for the record its request is about; `replies`, each reply outcome, with the fields it `gives`, each with its `type`; `delivery`, `queued`, delivered at least once, retried and then parked, or `interactive`, which keeps its caller waiting; `reply_within`, a whole number of seconds a caller waits for a reply; `rule`, one sentence for the delivery class's rule, which the machine writes as a row of the domain constitution; `reason`, why the domain serves the request. An O-6 answer names which operation each request starts

### RQ

- **C-5 · request_record** · `many`: What does the domain record about every request, answered or refused?
  - fields: `record`, `holds`, `leaves_out`, `reviewed_by`, `removed_by`; `atomic_with`, the operations whose entry commits with their change; `platform_records`, the requests the platform refuses before the domain runs

### RU

- **O-2 · rule** · `many`: What must an operation meet?
  - fields: `applies_to`, `holds` in CEL, `refuses_with`, `reason`

### VL

- **O-3 · table** · `many`: Which named tables do the rules look up?
  - fields: `table`, `columns`, `rows`

### RN

- **O-5 · case** · `many`: Given a state, which outcome does a request give, and why?
  - fields: `when`, `caller`, `holding`, when `caller` names a role: `held`, the default, `none` or `revoked`; `known_as`, when `caller` names a role and the domain's people sign in through another member, the reference that member gives for the caller; `signed_in_as`, the address this person signed in with, when it is not the actor's `sample_name`; `given` for a state, `request`, `then`, `gives`, `shows`, `keeps`, `finds_nothing`, `yes` when the request names a record the domain does not hold and still ends in the operation's success outcome, so the run changes nothing, `delivers`, the outcomes of the runs the case's own events start, in order, `because`. Asked right after the problem.

### BD

- **M-1 · binding** · `many`: Where does a capability run, or keep its state?
  - fields: `capability`, `place`. Answer only when the machine asks. `[]` means it has not asked.

### Answered by no block

- **X-1 · open**: Which questions wait on someone? The projection writes `[]`.
- **X-2 · parked**: What did the designer say that belongs to a later question? The projection writes `[]`.
- **X-3 · unplaced**: What did the designer say that no question can hold? The projection writes `[]`.

## 2. Closed values

Each list is drawn from the kind definition named. Use one of its values, spelled as the last column says.

| Answer | Values | Kind definition | Spelled |
| --- | --- | --- | --- |
| `same_when`, how two identities compare | `exactly`, `ignoring case and repeated spaces` | `PPKD_RECORD_TYPE` | as listed |
| A C-2 `reads_only`, what a computation reads | `its inputs`, `its inputs and the domain's secret` | `tools/lib/ledger.py` | as listed. The second makes the computation a side effect through the platform's keyed-hash door, not a transform |
| A C-6 `reaches`, the outside system an operation reaches | `a mail server` | `tools/lib/ledger.py` | as listed |
| A B-4 `identified_by`, how the platform knows a caller | `a mailed link`, `a member's key`, `a sign-in through a member`, `a declared name` | `tools/lib/ledger.py` | as listed |
| A B-4 `proves` and a B-5 `needs`, the facts about a caller | `controls the address`, `holds the key`, `one principal per person` | `tools/lib/ledger.py` | as listed |
| A C-1 field's `type` | `text`, `identifier`, `whole_number`, `yes_no`, `reference` | `PPKD_RECORD_TYPE` | as listed, with the underscore: `whole_number` |
| A C-1 field's `role` | `identity`, `attribute`, `lifecycle` | `PPKD_RECORD_TYPE` | as listed |
| A C-1 field's `unique_within` | `service`, `owner` | `PPKD_RECORD_TYPE` | `the service` for `service`; for `owner`, the name of the record's `object_owner` field |
| A C-4 link's `cardinality` | `one_to_one`, `one_to_many`, `many_to_many` | `PPKD_RELATION_TYPE` | with spaces: `one to many` |
| A C-4 link's `when_from_goes` and `when_to_goes` | `ends_the_link`, `removes_the_other`, `refuses` | `PPKD_RELATION_TYPE` | with spaces: `ends the link` |
| An O-1 `affects` entry for a link: `link` | `adds`, `ends` | `PPKD_ATOMIC_WORKFLOW` | as listed, beside its `change` |
| A B-6 `result_classes` value | `accepted`, `refused`, `invalid`, `unavailable` | `PPKD_ATOMIC_WORKFLOW` | as listed |

- **A C-1 field** holds only `type`, `of`, `role`, `required`, `unique_within`, `refuses_with`, `numbered_within`, `normalize`, `held_in`, `names_principal`, `protected`, `awaits_proof`.
- **A lifecycle** holds `states`, `initial`, `final` and `transitions`, each `from`, `to` and `by`, the operation
  that takes it. That operation's `affects` names the same `from` and `to`.

### The shape of each answer

A worked example of each shape, drawn from a domain ledger RI-2 builds. Write the same shape.

- **O-1 `inputs`**, an operation's inputs, each with `type` and `required`. From `web_contacts`:

  ```yaml
  inputs:
    first name:
      type: text
      required: true
      means: the person's first name
    middle name:
      type: text
      required: false
      when_empty: ""
      means: the person's middle name
    last name:
      type: text
      required: false
      when_empty: ""
      means: the person's last name
    current email:
      type: text
      required: true
      means: the email address the person registers from
    web wallet:
      type: yes_no
      required: false
      when_empty: false
      means: true when the person wants a wallet
  ```

- **O-1 `affects`**, a record an operation changes. From `web_contacts`:

  ```yaml
  affects:
    contact:
      change: created
      to: awaiting notice
      copies:
        registration email: current email
  ```

- **O-1 `affects`**, a link an operation changes, with `change` and `link`: no RI-2 ledger answers it yet.

- **O-1 `refuses`**, an outcome that refuses a value already in use, and what it names. From `web_contacts`:

  ```yaml
  refuses:
    refused, email already registered: current email
  ```

- **O-1 `ends`**, how a computation's outcomes end the operation. From `web_fun`:

  ```yaml
  ends:
    reaches 1: append the run, then sequence computed
    step budget runs out: stopped by the step budget
    loop detected: stopped by a loop
    number too large: stopped, number too large
  ```

- **O-5 `given`**, a run case's starting state. From `web_contacts`:

  ```yaml
  given: no contacts
  ```

- **O-5 `request`**, a run case's request. From `web_contacts`:

  ```yaml
  request:
    first name: Bachi
    last name: Peachy
    current email: bachi.peachy@omnibachi.org
    web wallet: true
  ```

- **O-5 `shows`**, what a run case shows; a refused case shows its rule's message under `message`. From `web_contacts`:

  ```yaml
  shows:
    message: Thank you for registering. We will send another email after a wallet is set up.
  ```

- **B-4 `trusts`**, what a method of identification takes on trust. From `web_contacts`:

  ```yaml
  trusts:
    covers: only the person opens mail sent to their address
    looked_at: the link works once, within 15 minutes, and the browser keeps only the session's random identifier
    look_again: when web_contacts keeps more about a person than their names, addresses and KYC grounds
  ```

- **B-5 `needs`**, the facts an operation needs about its caller. From `web_contacts`:

  ```yaml
  needs:
    - controls the address
  ```

- **B-9 `roles`**, roles nobody holds together. From `web_shop`:

  ```yaml
  roles:
    - shopkeeper
    - warehouse
  ```

- **B-9 `operations`**, the operations one answer about a holder's own record covers. From `web_contacts`:

  ```yaml
  operations:
    - forget contact
    - retry notice
    - confirm non-delivery
  ```

- **B-10 `classes`**, the protected classes one actor may see. From `web_contacts`:

  ```yaml
  classes:
    - names
    - contact details
  ```

- **B-10 `outcome`**, an outcome that reveals a protected value in use. From `web_contacts`:

  ```yaml
  outcome: refused, email already registered
  ```

- **B-6 `result_classes`**, each outcome's result class. From `web_contacts`:

  ```yaml
  result_classes:
    contact registered: accepted
    refused, email already registered: refused
    refused: refused
  ```

- **B-6 `says`**, the sentence an outcome shows. From `web_contacts`:

  ```yaml
  says:
    contact registered: Thank you for registering.
    refused, email already registered: This address belongs to an existing registration. Sign in with your current address.
  ```

- **B-2**, whether the domain is an authority, or a concern of one. From `web_contacts`:

  ```yaml
  authority:
    basis: web_contacts holds people's names and email addresses, so its owner decides every change to its rules.
    owner: owner@omnibachi.org
  ```

- **C-1 `identity`**, a record's identity, assigned by the service. From `web_contacts`:

  ```yaml
  identity: an identifier the service assigns at registration; it never changes
  ```

- **C-1 `identity`**, a record's identity, as a list of its fields: no RI-2 ledger answers it yet.

- **C-1 `lifecycle`**, a lifecycle; a creation transition leaves `from` out. From `web_contacts`:

  ```yaml
  lifecycle:
    states:
      - awaiting notice
      - registered
      - notice failed
      - notice uncertain
      - deleted
    initial:
      - awaiting notice
    final:
      - deleted
    transitions:
      - to: awaiting notice
        by: register contact
      - from: awaiting notice
        to: registered
        by: complete registration
      - from: awaiting notice
        to: notice failed
        by: fail notice
      - from: awaiting notice
        to: notice uncertain
        by: mark notice uncertain
      - from: notice failed
        to: awaiting notice
        by: retry notice
      - from: notice uncertain
        to: notice failed
        by: confirm non-delivery
      - from: registered
        to: registered
        by: change contact email
      - from: registered
        to: registered
        by: confirm contact email
      - from: registered
        to: deleted
        by: forget contact
      - from: awaiting notice
        to: deleted
        by: forget contact
      - from: notice failed
        to: deleted
        by: forget contact
      - from: notice uncertain
        to: deleted
        by: forget contact
  ```

- **C-2 `value`**, the values a computation gives. From `web_fun`:

  ```yaml
  value:
    - start
    - step budget
    - sequence
    - largest value
  ```

## 3. How RI-2 reads the answers

Facts no closed list states. Each names the RI-2 file it comes from.

| Topic | Fact | Source |
| --- | --- | --- |
| Names | Every operation input, P-3 entry, run-case request entry, C-2 `from` entry and C-3 written field is a term that T-1 defines. Every outcome a run case, B-6 or C-3 names is one O-1 declares. | `tools/lib/ledger.py` |
| Identity | A C-1 `identity` is a list of the record's field names, or words that say `the service assigns` it. | `tools/lib/model_view.py` |
| What a rule reads | A rule reads only the inputs of the operation it `applies_to`, each by its name with every space written as `_`: `last name` is `last_name`. It reads no record, no O-3 table and no clock. A limit a rule checks is written into the rule; a VL block keeps the business's view of it. | `tools/lib/ledger.py` |
| The order of the checks | The runtime checks a request in this order: the facts about the caller, the role, the caller's account, the records the request names, the separations of B-9, then the operation's rules in the order O-2 lists them, which is the order of the RU ids. A guard comes last. It stops at the first check that fails. | `tools/lanes/ledger_to_run_cases.py` |
| What a refusal is called | A request that the authorization or a rule stops ends in the outcome `refused`, and shows the rule's `refuses_with`. So every operation with a rule declares `refused`, and a run case a rule stops says `then: refused`. An outcome whose name starts with `refused` is a failure; every other outcome is a success. An outcome that `refuses` a value already in use starts `refused, `. | `tools/lanes/ledger_to_run_cases.py`, `tools/lanes/ledger_to_behavior.py` |
| Computations | A C-2 `value` is a list of the values it gives, and `types` gives each one's type. `by` names the computation. An operation's `works_out` names a C-2 `by`; its `ends` names each C-2 outcome once, with at least one `goes on`; and every C-2 `from` entry is one of the operation's inputs. | `tools/lib/ledger.py`, `tools/lib/model_view.py` |
| Changes an operation makes | An O-1 `affects` entry for a record gives `change`, and `to`, with `from` once the record exists. A change that leaves several states lists them all in `from`, and C-1 declares a transition from each. A change to every record of one owner names in `every` the field that holds the owner. `copies` names each field that takes its value from an input. In a change to one record, a field also takes the value of another field of that record, when no input has its name: the run reads that field first, under the operation's own `guard`. `erases` then empties it. An entry for a link gives `change` and `link`. | `tools/lib/ledger.py` |
| Time | No run reads a clock: each log entry carries its position in the log. A time enters only through a side effect that declares it `captures` the clock. | `doc/DECISIONS.md` D23, `KIND_DEFINITION/PPKD_SIDE_EFFECT.md` |
| Who may call | Every authorization gives its `actors` and `refuses_with`, the message a caller it refuses sees. A person or a role commands the operation, and `needs` lists the facts about the caller that the platform must have proved. A member never commands one: an O-6 answer names the request or the reply by which it starts the operation, and the authorization then gives no `needs`. | `tools/lanes/ledger_to_behavior.py`, `tools/lanes/ledger_to_run_cases.py` |
| A caller's own record | A record is about a person when a field with `names_principal` holds their name or reference, or when its `object_owner`'s record does. Construction refuses an operation that a role may command and that changes such a record, until one B-9 answer says whether the role's holder may act on their own. A field with `awaits_proof` holds a name a person asked for and has not proved yet, so it makes no record their own. Only a `guard` may compare it with the caller. | `KIND_DEFINITION/PPKD_ATOMIC_WORKFLOW.md` |
| A protected value | A C-1 field with `protected` reaches an actor only by a B-10 answer. Construction requires the mark on each field that names a person, that awaits their proof or that an operation erases. It then refuses each operation that shows a marked field to an actor, or tells an actor that a marked value is in use, until a B-10 answer says so. `themselves` covers only what a guard, or the caller's own account, limits to the caller. | `PLATFORM_CONSTITUTION/PPCN_MODEL_RULES.md` |
| A guard on a create | A create's `guard` may compare the caller with a field the new record takes, as in `contact.current_email == actor.name`. It runs before the search for a value in use, so its refusal says nothing about anybody else's value. | `KIND_DEFINITION/PPKD_ATOMIC_WORKFLOW.md` |
| Every check is shown | RI-2's coverage law: over the run cases that feed O-5, each rule and each authorization refuses some case and passes another, and removing it changes some case. `check_cr.py` applies it. | `tools/lanes/ledger_to_run_cases.py` |
| Run cases that start from records | RI-2 runs each case from an empty store. A case that starts from records names, in `after`, the run cases whose requests make them, in order, and each ends in its operation's one success outcome. The actor block names, in `sample_name`, the person who calls in run cases. Both keys stay in the package: `package_to_ledger.py` restates the cases as the requests RI-2 runs. | `tools/lanes/ledger_to_run_cases.py` |
| Matching forms | `same_when` cannot say "spaces at either end and letter case" alone. The nearest is `ignoring case and repeated spaces`; a package that uses it for that reason labels the block `platform constraint`. | `tools/lib/ledger.py` |

## 4. The rule language

Rules (`holds`, `when`) are written in RI-2's condition language. Its subset:

- **Values:** whole numbers, strings in single or double quotes, `true`, `false`, `null`, lists
  `[a, b]` and maps `{"k": v}`.
- **Reading:** a field `x.declaration`, an entry `list[0]` or `map[key]`, and `has(x.field)` to
  test that a field is present.
- **Operators:** `!`, `&&`, `||`, `==`, `!=`, `<`, `<=`, `>`, `>=`, `in`, `+` on numbers, strings
  and lists, `-`, `*`, `/`, `%`, and `c ? a : b`.
- **Macros:** `list.all(v, e)`, `list.exists(v, e)`, `list.filter(v, e)` and `list.map(v, e)`.
- **Functions:** `size`, `string`, `get(v, "a.b")` reads a path and gives `null` where any step is
  absent, `lookup(list, key, value, field)` reads the last entry whose `key` equals `value`, `keys`,
  `values`, `as_list`, `join`, `sorted`, `distinct`, `duplicates`, `count`, `flatten`, `upper`,
  `starts_with`, `identity_name`, `identity_namespace`, `references(declaration, skip)`, `artifacts(kind)`, and
  `reachable(edges, starts)`, which gives every value reached from `starts` along a list of
  `[from, to]` pairs, the starts first.
- **Matching text:** `text.matches(pattern)`, with a pattern from the subset below. `blank_inside(text)`
  says whether white space of any kind stands inside a text, between two other characters. White space is what
  Unicode's property `White_Space` holds, so a tab, a line break and a no-break space count too.
- **Reading an expression without evaluating it:** `readable(text)` says whether an evaluator can run a text as
  an expression: it parses, each function in it exists and gets as many values as it takes, and each pattern
  written in it lies in the subset below. `names_in(text)` gives the names it takes from outside, sorted, and
  leaves out the name a comprehension binds.

### The pattern subset

**`matches` searches the text for the pattern, as RE2 does.** A pattern matches anywhere in the
text unless `^` anchors its start or `$` anchors its end. It holds:

| Part | Means |
|---|---|
| A character | That character |
| `.` | Any character but a new line |
| `[a-z0-9]`, `[^0-9]` | One character in, or not in, the listed characters and ranges |
| `*`, `+`, `?` after a part | Zero or more, one or more, or zero or one of it |

Every pattern in the subset is valid RE2 and keeps the same meaning. Other syntax, such as
groups, alternation, counts in braces, or a backslash, faults. Both readers implement the subset
themselves, with no regular expression library, so they cannot drift apart.

`matches` takes text on both sides. Anything else faults.

## 5. The laws a projected ledger must meet

### Across questions (`DOMAIN_LEDGER_LAWS.md`)

| Law | A ledger meets it when |
|---|---|
| K3 | Every outcome an operation declares has a result class in B-6 |
| K5 | Once the machine asks M-1, every operation that changes state, and every C-3 effect, has a capability bound in M-1 |
| K8 | An operation never refuses on a record whose identity holds the identity of another record it creates and refuses on, compared at least as loosely. The smaller identity always answers first, so the larger refusal is never reached |
| K11 | C-1 names the operation that takes each transition, and that operation's `affects` names the same two states. The two answers agree both ways: the record type then lists the move, and the workflow claims it |
| K7 | Each M-1 binding of an operation that keeps its state in the domain's records places it in `domain_records` |
| B-6 | Every sentence B-6 `says` belongs to one of its operation's result classes |
| P-3 | Every message a person sees has a source: a B-5, B-9 or O-2 `refuses_with`, or a B-6 `says`. A message may add words after its source |
| S1 | A change operation that keeps its record writes neither the key of the record it changes nor a field with the role identity. It writes each input named after a field, each field it copies and each field it erases. A change into a final state may erase the key, as forgetting a person does, and the record then leaves the view it keys |
| E1 | Each operation announces exactly one event in O-4 (D-77). An event that carries nothing takes the name of one of its operation's outcomes, the only outcome it announces on (D53) |

### On the artifacts the blocks become (kind definitions)

Each line is the message RI-2 gives when the law breaks, with `…` where it names the element.

**PPKD_RECORD_TYPE**

- M1: … names the subdomain … , which is not of its own domain
- S8: field … reference … is a reference, and names no record type in of … names a record type in of, and only a reference does
- S13: field … names a person, so it holds text, and it holds
- S13: field … awaits its proof, so it holds text, names nobody yet and is unique within nothing
- S1: identified_by names … , which is not a field with the role identity
- S9: key names … , which is not a field unique within the service in every state
- S10: reserves names a field that is not unique within the service
- S11: … names in held_in a state the lifecycle does not declare, or is unique within nothing
- S11: a new record starts in a state that does not hold its
- S11: a live record, in a state that is not final, does not hold its
- S11: a move leads from a state that freed … to one that holds it
- S10: … shares a reservation, so a record holds it in every state
- S7: … is numbered within … , … ; a numbered field is a whole number, within other fields of its type
- S4: … is not a declared state
- S4: the move to … names a state the lifecycle does not declare
- S4: a new record starts in … , which is not initial
- S4: state … cannot be reached from an initial state
- S4: state … is not final, and no move leaves it
- G1: object_owner … is not one of its fields
- S4: … lists one move twice

**PPKD_RELATION_TYPE**

- M1: … names the subdomain … , which is not of its own domain
- M3: … joins … , which sits in another subdomain; a relation across subdomains is a reference field

**PPKD_ATOMIC_WORKFLOW**

- S1: a step of … names a transform or side effect, a rule check, a state operation or a service it asks, and exactly one
- S1: a step of … takes the form … , which the platform profile does not admit
- S11: a step of … asks a service without naming the fields it uses or routing no_reply, or names gives without asking
- S2: … calls … , and a state step calls a state operation a run calls, on a record type it names
- S2: … checks its request with … , and a check step names the door that realizes a check, and no inputs, since a check reads the whole request
- S3: … calls … on … record_type … , which its intent does not affect
- S3: … reads … record_type … , which its intent neither affects nor reads
- S4: … erases a field of … record_type … that its intent does not erase
- S5: … #GD/ … guards a step that acts on no record … tests something other than the caller, a field of … against the caller, or its state
- S13: … #GD/ … compares the caller with … , and … says neither that it names a person nor that it awaits their proof
- S6: … names a step request, the word an input uses for the request itself
- S6: … routes … to … next … , which is none of its steps
- S12: the step … of … routes … , … , and its operation gives … ,
- S8: … calls … , whose verb does not take the transition its intent declares on … record_type
- S7: … gives … state … an input that is no field of … , or that resolves to nothing
- S9: … calls … , and only a read names the fields it shows and how many
- S9: … shows a field that is no field of
- S10: … guards … with a test on a record or a value it does not have, and with no record it may test only the caller, or a value the step stores
- M1: … names the subdomain … , which is not of its own domain
- M2: … changes … , which belongs to another subdomain
- M5: … reads … , which is not of its own domain; across domains a subdomain reads only its own projections
- E1: … announces … , which carries nothing and takes the name of none of its outcomes, so it never announces
- V1: the event of … carries … declaration.EV.carries … , … , and names no subject
- V2: the event of … carries … , which references no record type the workflow changes
- V3: the event of … carries fields of … that its record type does not declare
- V4: the event of … carries a field of … that a workflow erases, and no event may carry one
- K9: … checks its request in … step … , and its domain constitution states no request rule for … declaration.intent.operation
- K2: … is a link, so it has no state, and says whether the operation adds or ends it
- K2: … is a record type, so it changes by a transition, not as a link
- K2: … lists no move from … from … nothing … to … to … , which … claims
- P1: … erases a field of … that is no attribute of it, or that each record requires
- K1: input … is neither a field of what … affects nor one of those records
- K1: the computation of … gives … , which is no field of what it affects
- I1: … takes … , which references no record type in `of`
- I2: … finds … by a field its record type keeps unique within no service, or frees in some state
- K10: … changes an existing … , and its key names no input that references it
- K10: … changes every … by … , which is no required field of it that holds the record its key names
- K10: … changes every … of one owner, so no event carries one of them and no request is about one
- T1: … holds a start path that is not exactly one command, event, deadline, service or reply, or a command path of another name than command
- T3: … #GS/ … grants a command, so it names people or roles and the facts it needs about them, and no member … grants a service request, so it names the one member that may ask, and nobody else … grants a start that brings no caller, so it names nobody
- T1: … holds two start paths that take the same event, request, reply or deadline, and only one of them would hear it
- T1: the start path … of … leaves a required input of its intent unfilled, or fills an input its intent lacks
- T2: … fills an input of … path … from neither or both a carried record and a fixed value, or waits on the state of another member record
- T2: … takes an input from … service.contract … that names neither or both a field and a fixed value
- T2: … takes an input from … that the event does not carry
- T4: … offers the operation … , and an operation has a name of its own, which no artifact and no other workflow bears
- C1: … starts on … and fills its key from no record the event carries of the type the key takes
- W1: … joins on a record its event does not carry, a state its lifecycle lacks, or a record type it neither reads nor changes
- D1: … waits in a state its record type lacks or cannot leave, for no time, or without its key taking the record
- U3: … #GS/ … path … names a condition its own constitution does not state over the event for its operation
- U2: … #GS/ … command … lets the member … start the workflow by command, and a member starts one by a request, a reply or an event … takes a service request from … , which is no member
- G7: a role may start … , which changes a record about a person, and … no separation … more than one separation … of the constitution says whether its holder may act on their own
- S13: … #GS/ … path … finds the caller account by … , which its record type does not say names a person
- K4: optional input … states no when_empty value
- Q1: … requests … on … about … , and rests on an outcome, a record type or an input it does not have

**PPKD_SIDE_EFFECT**

- asks … , which no door the side effect uses answers
- target_permits_it: … is … , and a domain may only … declaration.domains_may
- a_door_reaches_it: … is … declaration.BH.effect.reaches … , and uses no door that reaches it that way
- X1: … changes an outside system and is unsafe to repeat, and names no failing outcome for a change nobody can confirm
- reads the domain secret, so it uses exactly the keyed_hash door and is deterministic
- uses the keyed_hash door, so its effect reads domain_secret

**PPKD_SERVICE_CONTRACT**

- R1: … gives its caller no positive time to wait
- R2: … names a rule that is no row of its own domain constitution
- R3: … gives two replies one outcome

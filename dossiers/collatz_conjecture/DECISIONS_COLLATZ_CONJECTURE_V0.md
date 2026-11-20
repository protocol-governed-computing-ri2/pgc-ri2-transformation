# DECISIONS_COLLATZ_CONJECTURE_V0

identity: `collatz_conjecture::DECISIONS_COLLATZ_CONJECTURE_V0` · ledger `collatz_conjecture::LEDGER_COLLATZ_CONJECTURE_V0`

Each entry records one answer the designer confirmed. The worker adds an entry when it writes a
confirmed answer into the ledger. The machine refuses a ledger answer whose digest has no entry
here. `designer_said` holds the designer's own words, as given.

```yaml
- question: G-0
  answer_digest: 1ab9de3df50109988ce59fd515a3fa4744fd37c098d3b4c61b07800cd23046a0
  designer_said: >-
    I want to cretae a new domain "collatz_conjecture". It is a well known conjecture which will
    always end up with computed postitive integer of 1 when any positive integer is halved if even
    or triled if odd and with addition of 1. I want a simple web interface that allows me to enter
    the interger which need to be validated. The intergace shoudl allow me to add cap on number of
    steps and need to be protected against infinite loops. Asked the worker to copyedit it to be
    crisp and grammatically correct, then confirmed the edit: "Yes, confirm".
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
- question: G-1
  answer_digest: 7459d1ecdb6bab5a76c3706d41411b489dcc4f4bbbc8b90a01dd78aac8609c07
  designer_said: >-
    In addition to what was said, need an interactve web interface to input a number that needs to
    be validated and seuence geberated. Confirmed the restated wording: "Yes, confirm".
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
- question: G-4
  entry: {term: step}
  answer_digest: be56b409e377ba42b42d19165aeb50a05a1f3f4693259ab22fae6d26f72753a1
  designer_said: >-
    Is the budget the user can enter? if so is it number of steps. Confirmed the restated wording,
    which says one step applies the Collatz rule once: "Yes, confirm".
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
- question: G-4
  entry: {term: step budget}
  answer_digest: 38ca194f3b623331665af54cfb62848cc1d3ada1cee4af00e2549bbf7c63bcda
  designer_said: >-
    If, so add a default some reasonable large number say 1000? The cap is what the user enters
    (no limit), default is when he does not entr a cap. Confirmed the restated wording: "Yes,
    confirm".
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
- question: G-2
  answer_digest: 58683c33e27fbc056cfb0eb8fd4c73e029cc70da5065f933a1d53532146449cc
  designer_said: >-
    Confirmed the restated wording, which says the designer holds both roles, recorded as the
    collatz owner and the collatz designer: "Yes, confirm".
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
- question: G-4
  entry: {term: start}
  answer_digest: 790a65e3ed0455aab14d17719e59781a54561cf224d12d3ca0fbb35669400f62
  designer_said: 'Confirmed the restated wording: "Yes, confirm both".'
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
- question: G-4
  entry: {term: sequence}
  answer_digest: ecee333ff504e163d6e819dff2abbd2fb67b66fae3b4b8ea5994e1dacc1f4bb5
  designer_said: 'Confirmed the restated wording: "Yes, confirm both".'
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
```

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
- question: O-5
  entry: {request: {start: 7}}
  answer_digest: d91c7e5a15f2f40bb135f45eba1a9b067f303b03674791faf59fee4da5c25bfe
  designer_said: >-
    7 shows the sequence. Confirmed the restated case, with the sequence the step gives: "Yes,
    confirm both".
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
- question: O-5
  entry: {request: {start: 0}}
  answer_digest: a538b0ccdc36988c28c7b94c95d8a401151d5676a8061f2b056d47cf96ea563a
  designer_said: >-
    0 is refused. Confirmed the restated case, which gives the reason as 0 is not a positive whole
    number: "Yes, confirm both".
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
- question: G-0
  answer_digest: a923fb45515b381d3eb77d5b31be66260ef38ef3f081bc2eabe2ad1523db3ffb
  designer_said: >-
    I forgot to talk about displaying results and persisting them to exercise DBCS/DBCT capability.
    Display and persist follwing items after completion of a run Integer sequence. Display only a
    graph of sequence with max and min values. Confirmed the added sentence: "Yes, confirm both".
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
- question: G-1
  answer_digest: a6645b8415dba4e578932eba2daec01d1afd13fa426903899cd8b70f26523803
  designer_said: >-
    Same words as the G-0 entry above. Confirmed removing "remembering past answers" from what the
    domain leaves out: "Yes, confirm both".
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
- question: G-0
  answer_digest: 1e97deec29ff82db2962b85f32578a16d97fb0ba95bf48f17c1a648797c40b96
  designer_said: >-
    Chose "Mark largest only" for the graph, because a run that reaches 1 always has 1 as its
    smallest value. Confirmed changing G-0 to "a graph of it marking its largest value": "Yes,
    change G-0".
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
- question: O-5
  entry: {request: {start: 27, step budget: 50}}
  answer_digest: 304e1eb616dbe67b72075f068e255c963d7f3c238f2e3169ad353b96b7fa0b15
  designer_said: >-
    27 with cap 50 stops. Chose "Note + last number" for what the page shows, "Don't keep it" for a
    run the step budget stops, and "Graph too" on the restated case.
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
- question: O-5
  entry: {request: {start: 7}}
  answer_digest: 4d2385bc3d85940564ab10f44ec719801fa66bb2de30c8147b70d75f10ada576
  designer_said: >-
    Confirmed case 1 updated with the graph marking the largest value, 52, and the run appended to
    the result log: "Yes, confirm".
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
- question: O-5
  entry: {request: {start: 1}}
  answer_digest: f2088fa1b1ddd543915c253b3befd7d7f0afd20eb4122c1de1b4ef39bda0bfcc
  designer_said: >-
    Confirmed the restated case for a start of 1: "Yes, confirm".
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
- question: O-5
  entry: {request: {start: "-3"}}
  answer_digest: d55848bf74dd5dfcfe8c41ffd422caba300c94455789e3f08202b0ff7c0ea7fe
  designer_said: >-
    one message for all: enter a positive integer. Confirmed the four cases, and the same message for 0: "Yes, same for 0".
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
- question: O-5
  entry: {request: {start: "7.5"}}
  answer_digest: e16485b1fb2f2720de5f7731e57823ad24e84bb39deff02b020e050ba8443939
  designer_said: >-
    one message for all: enter a positive integer. Confirmed the four cases, and the same message for 0: "Yes, same for 0".
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
- question: O-5
  entry: {request: {start: abc}}
  answer_digest: eb8dcead9e7eef143eaac2dac6822073d2af547217e438547298217d287f93d3
  designer_said: >-
    one message for all: enter a positive integer. Confirmed the four cases, and the same message for 0: "Yes, same for 0".
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
- question: O-5
  entry: {request: {start: ""}}
  answer_digest: ff43ceab9b7cea43b6044a95dfe9a3f8a094914c91524f3b9d62743033025b5f
  designer_said: >-
    one message for all: enter a positive integer. Confirmed the four cases, and the same message for 0: "Yes, same for 0".
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
- question: O-5
  entry: {request: {start: 0}}
  answer_digest: 7aa0d0ddb384e35cb18c4958df39de6799061849eae7d7e354de250262f4cecb
  designer_said: >-
    one message for all: enter a positive integer. Confirmed the four cases, and the same message for 0: "Yes, same for 0".
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
- question: O-5
  entry: {given: the sequence returns to a number it has already seen}
  answer_digest: 8c73aadad30389eec2a2957a5e4d3fbd6124718071c599878f0f421e8b5eeaf5
  designer_said: >-
    stop and show a note: loop detected, keep nothing. Confirmed the restated case: "Yes, confirm".
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
- question: O-5
  entry: {request: {start: 7, step budget: 0}}
  answer_digest: 1e4c8d464698758c40db9124c3e5a0db83a310932d51d9f450e99fa0474588f1
  designer_said: >-
    refuse with same message: enter a positive integer. Confirmed the same refusal for step budgets 7.5 and abc: "Yes, same for those".
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
- question: O-5
  entry: {request: {start: 7, step budget: -5}}
  answer_digest: 7a238a7470dd49b53f8da778acd32aaa3c300063ababd5579c2cc43354f63a83
  designer_said: >-
    refuse with same message: enter a positive integer. Confirmed the same refusal for step budgets 7.5 and abc: "Yes, same for those".
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
- question: O-5
  entry: {request: {start: 7, step budget: "7.5"}}
  answer_digest: 648e1f78336c37e4e81b2c28db213a682222c1a2730321dea998ebf563065e3a
  designer_said: >-
    refuse with same message: enter a positive integer. Confirmed the same refusal for step budgets 7.5 and abc: "Yes, same for those".
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
- question: O-5
  entry: {request: {start: 7, step budget: abc}}
  answer_digest: b57ce326f75e6ddd5b0e69e4845b64ca8d944dc2ed35e4226df4b80cf0bec3ba
  designer_said: >-
    refuse with same message: enter a positive integer. Confirmed the same refusal for step budgets 7.5 and abc: "Yes, same for those".
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
- question: O-5
  entry: {request: {start: 0}}
  answer_digest: c6357208c106c2054e7a62d8bc4fc19f9ca29329548990a03db74f8599570cb2
  designer_said: >-
    Confirmed that a refused request keeps nothing: "Keep nothing".
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
- question: O-5
  entry: {request: {start: "-3"}}
  answer_digest: e77fd8180b0b33020f03b91f14e8341a83dd98c752f769196fd597931fff2f62
  designer_said: >-
    Confirmed that a refused request keeps nothing: "Keep nothing".
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
- question: O-5
  entry: {request: {start: "7.5"}}
  answer_digest: c2bc0a9dd26634f995f19a95459b3cc85d6aa26c21188d51ec49c24cd10ab193
  designer_said: >-
    Confirmed that a refused request keeps nothing: "Keep nothing".
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
- question: O-5
  entry: {request: {start: "abc"}}
  answer_digest: b1cde69383996192360c9b48f08c5a928489a1ce5342279c8a256fc6952020bf
  designer_said: >-
    Confirmed that a refused request keeps nothing: "Keep nothing".
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
- question: O-5
  entry: {request: {start: ""}}
  answer_digest: e6cac43ffbaf2c8e90c96e5a7290ccf7f5155a2f0b2dc955cd63c394533235f0
  designer_said: >-
    Confirmed that a refused request keeps nothing: "Keep nothing".
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
- question: O-5
  entry: {request: {start: 7, step budget: 0}}
  answer_digest: 1e4c8d464698758c40db9124c3e5a0db83a310932d51d9f450e99fa0474588f1
  designer_said: >-
    Confirmed that a refused request keeps nothing: "Keep nothing".
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
- question: O-5
  entry: {request: {start: 7, step budget: -5}}
  answer_digest: 7a238a7470dd49b53f8da778acd32aaa3c300063ababd5579c2cc43354f63a83
  designer_said: >-
    Confirmed that a refused request keeps nothing: "Keep nothing".
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
- question: O-5
  entry: {request: {start: 7, step budget: "7.5"}}
  answer_digest: 648e1f78336c37e4e81b2c28db213a682222c1a2730321dea998ebf563065e3a
  designer_said: >-
    Confirmed that a refused request keeps nothing: "Keep nothing".
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
- question: O-5
  entry: {request: {start: 7, step budget: "abc"}}
  answer_digest: b57ce326f75e6ddd5b0e69e4845b64ca8d944dc2ed35e4226df4b80cf0bec3ba
  designer_said: >-
    Confirmed that a refused request keeps nothing: "Keep nothing".
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
- question: B-2
  answer_digest: 8c0d3cfc56679c4ec261603dc2830ab2b70c57b548d9f0b2c575db0367be7541
  designer_said: >-
    a concern of the platform owner, no rules of its own. Chose "Rules under the owner": its checks stay, under the platform owner's authority, and none can override a platform rule.
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
- question: B-3
  answer_digest: 4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945
  designer_said: >-
    nothing, it reads no other domain
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
- question: O-1
  entry: {operation: compute sequence}
  answer_digest: 92c50645ca3a14c9564f049e31ec9ead0b398b7ed4f6c738702a69f4ec9559ba
  designer_said: >-
    compute sequence. Confirmed the inputs as typed text, checked by the domain's rules; the four outcome names; and one path with no other paths: "Yes, confirm".
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
- question: O-2
  entry: {applies_to: compute sequence, rule: 1}
  answer_digest: a22f85b462c5fa57a806aef51e600457bcc9d02d3f7c94ca0fdc5878edf23b4d
  designer_said: >-
    trim spaces, otherwise plain digits, no leading zero. Confirmed rule 1 as explained back: "Confirm, add cases".
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
- question: O-5
  entry: {request: {start: " 7 "}}
  answer_digest: 6055fe2a28620dff8a5a2b61030c560611a02f4b17824cc0a00f54b0492589c2
  designer_said: >-
    trim spaces, otherwise plain digits, no leading zero. Confirmed adding this entry as a case: "Confirm, add cases".
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
- question: O-5
  entry: {request: {start: "007"}}
  answer_digest: 314aa0809050476c4d1e322dd27d74fb8d705930f7654732148084060e44a6a1
  designer_said: >-
    trim spaces, otherwise plain digits, no leading zero. Confirmed adding this entry as a case: "Confirm, add cases".
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
- question: O-5
  entry: {request: {start: "+7"}}
  answer_digest: 2298b623bdc1315f88edc811fde0076bdbd20e61a34c47e4386a3949fb98b266
  designer_said: >-
    trim spaces, otherwise plain digits, no leading zero. Confirmed adding this entry as a case: "Confirm, add cases".
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
- question: O-5
  entry: {request: {start: "7,000"}}
  answer_digest: b5e9f7ed81d97a67561d78763ffd880f81a17c30c41f6fc1e8ee10380dc5f8ff
  designer_said: >-
    trim spaces, otherwise plain digits, no leading zero. Confirmed adding this entry as a case: "Confirm, add cases".
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
- question: O-5
  entry: {request: {start: "1e3"}}
  answer_digest: fcf311eec45eb66b28b8548c20b1a53b9b5a97e686f5aa1e8e61521914909aa8
  designer_said: >-
    trim spaces, otherwise plain digits, no leading zero. Confirmed adding this entry as a case: "Confirm, add cases".
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
- question: O-2
  entry: {applies_to: compute sequence, rule: 2}
  answer_digest: ce363a278e30c51b96cb282db90a37cbcde25207e4b52211683e86866d2bbedf
  designer_said: >-
    Confirmed rule 2 as explained back, with a budget of only spaces counting as empty: "Yes, confirm".
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
- question: O-1
  entry: {operation: compute sequence}
  answer_digest: 6664a2c5a493f0692fba43683701727545e1adbbc01e3156365828295c2ab168
  designer_said: >-
    Number too large to continue. Show the note and last number, keep nothing. Same note for a start already too large, keep nothing. Confirmed the fifth outcome and cases 19 and 20: "Yes, confirm all".
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
- question: O-5
  entry: {request: {start: "9007199254740991"}}
  answer_digest: e0e7b5ff7075e2d78d4540b86ed5fad3086b4419c8dc7e3699d78a6f8a9de2a5
  designer_said: >-
    Number too large to continue. Show the note and last number, keep nothing. Same note for a start already too large, keep nothing. Confirmed the fifth outcome and cases 19 and 20: "Yes, confirm all".
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
- question: O-5
  entry: {request: {start: "100000000000000000000"}}
  answer_digest: 3e482333745b0cdb856af77c1d4c39029ac21d66cc63e60b00100516166627b7
  designer_said: >-
    Number too large to continue. Show the note and last number, keep nothing. Same note for a start already too large, keep nothing. Confirmed the fifth outcome and cases 19 and 20: "Yes, confirm all".
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
- question: O-3
  answer_digest: 4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945
  designer_said: >-
    no tables; announce nothing
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
- question: O-4
  answer_digest: 4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945
  designer_said: >-
    no tables; announce nothing
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
- question: C-2
  entry: {by: work out the sequence}
  answer_digest: 4f5718a7e0a7b48e9352e61d2ba9d5e40aa5329f355933df45b8647ef1d5004d
  designer_said: >-
    the sequence and its largest value. Confirmed the computation, its name, its four ways to stop, and that it reads nothing but the start and the step budget: "Yes, confirm".
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
- question: C-1
  answer_digest: 4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945
  designer_said: >-
    yes, it remembers nothing
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
- question: C-3
  entry: {effect: append to the result log}
  answer_digest: 6e6c66837ce4faa32ad7b62657890c3a4d15737d47c559b350c47c43886316c5
  designer_said: >-
    Output only. start, step budget, sequence and largest value; no time. Confirmed the restated effect, choosing "Record 1000" for an empty step budget and "The number 7" for a start typed with spaces.
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
- question: P-1
  answer_digest: 81ed20c3895c5c6993480245073464c0a1576002da4ef4301d6b59194aa16482
  designer_said: >-
    Confirmed the restated answer in its new place: "Yes, confirm".
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
- question: P-2
  answer_digest: ada0b43e8d9793c44e4e859df47d2a09c851bc4b46133623e9a3594f8a98ab63
  designer_said: >-
    Confirmed the restated answer in its new place: "Yes, confirm".
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
- question: P-5
  entry: {need: a result log for support staff}
  answer_digest: 3f5886485f00cc268408710090f398a0979443506dfe4ca6717d0f7cdb99e3ed
  designer_said: >-
    Confirmed the restated answer in its new place: "Yes, confirm".
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
- question: B-1
  answer_digest: 58683c33e27fbc056cfb0eb8fd4c73e029cc70da5065f933a1d53532146449cc
  designer_said: >-
    Confirmed the owner under its new question: "Yes, confirm".
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
- question: T-1
  entry: {term: start}
  answer_digest: 790a65e3ed0455aab14d17719e59781a54561cf224d12d3ca0fbb35669400f62
  designer_said: >-
    Confirmed the four terms under their new question: "Yes, confirm all four".
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
- question: T-1
  entry: {term: sequence}
  answer_digest: ecee333ff504e163d6e819dff2abbd2fb67b66fae3b4b8ea5994e1dacc1f4bb5
  designer_said: >-
    Confirmed the four terms under their new question: "Yes, confirm all four".
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
- question: T-1
  entry: {term: step}
  answer_digest: be56b409e377ba42b42d19165aeb50a05a1f3f4693259ab22fae6d26f72753a1
  designer_said: >-
    Confirmed the four terms under their new question: "Yes, confirm all four".
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
- question: T-1
  entry: {term: step budget}
  answer_digest: 38ca194f3b623331665af54cfb62848cc1d3ada1cee4af00e2549bbf7c63bcda
  designer_said: >-
    Confirmed the four terms under their new question: "Yes, confirm all four".
  confirmed_by: the collatz designer
  confirmation: explicit
  worker: Claude, model claude-opus-5-5
```

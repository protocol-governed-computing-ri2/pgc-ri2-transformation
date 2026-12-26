# Profile authoring: what to keep

This note is parked. It keeps the useful part of an earlier toolkit for writing a platform profile. The platform ledger,
`../../catalogs/PLATFORM_LEDGER_TEMPLATE.md`, now does that toolkit's work. The standard's `v1` tag keeps the full toolkit, in
`profile_authoring/`.

Use this note when the platform ledger's questions are next reviewed.

## 1. Four questions the platform ledger may need

| Question | Why it matters | Traces |
|---|---|---|
| **Which kinds must a snapshot use?** | The ledger asks which kinds a platform admits (A-2). A platform that required every kind it admits would refuse a sound snapshot that has no use for one of them | `6a` §2 |
| **Which workflows must be present and reachable?** | The answer must name each workflow by its identity. A description passes every early check, and fails only when construction looks for it | `6a` §2, SN-8 |
| **Which answers does the environment supply, outside the snapshot?** | A signature covers the snapshot alone. A value kept outside, such as a retention period, can change with no declared act. Each such value must also appear in the ledger's answer on facts about the environment (B-10) | `6b` §2 and §6 |
| **Is each required domain an authority, or a concern under another authority?** | Most domains are concerns, and that is the ordinary arrangement. An authority must name a decision that it alone may make | `6c` §4, CA-3, CA-4 |

Before a question joins the ledger, it must pass the ledger's own tests. Two of them decide most cases: a person makes the
decision, and the answer changes an artifact.

## 2. Answers that sound like decisions

A worker who meets one of these asks again.

| Answer | What is wrong with it |
|---|---|
| "Whatever the system decides" | It hands the question back to the system that the profile should limit. Two systems that agree on nothing could both claim the profile |
| "The same as the reference implementation" | A likeness to a working system proves nothing about this one |
| "A minimal platform" | A platform is minimal only in relation to a profile. Say what the platform is for |
| "The snapshot's digest is our trust root" | A digest shows that the bytes stayed the same. It names nobody who vouches for them |
| "We will sign things later" | The platform has no trust root today. The answer is `none` |
| Silence | `none` and `not applicable` are answers. An empty answer is a question still open |

## 3. What a person must write

A tool can draft these three, and the draft will look finished. A person still has to decide them.

- **Each extra rule.** It says what would count as breaking it. A rule that nothing can break has no force.
- **How each claim is shown.** The demonstration must be able to fail. The profile must also allow it: a platform with one
  protocol cannot show that its results stay the same across protocols.
- **Who wrote the profile.** Someone other than the system that claims it must write it (NP-7). When one person writes both,
  record that as a gap.

## 4. Lessons from use

- **Answer the questions for a platform that exists.** This shows whether they reach what a real platform decided.
- **Answer them again for a platform nobody has built.** This found three missing decisions: a trust root, a limited retention
  period, and reading from outside the host.
- **Tell "none" apart from "unanswered".** A checker that treats them alike reports a finished answer as skipped.
- **Record why.** Where a decision could have gone another way, one sentence on the reason lets others review it.

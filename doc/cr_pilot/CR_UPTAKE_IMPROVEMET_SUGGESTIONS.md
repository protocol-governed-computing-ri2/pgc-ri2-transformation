# CR uptake improvement suggestions

The owner should be able to see what the machine understood before approving
a change. After approval, the same inputs should rebuild the same ledger
without asking an LLM to interpret the contract again.

## Recommended changes in priority order

1. **Read the contract once.** Use the same boundary between binding
   requirements and explanatory notes for review, translation and
   approval. Verify that editing a background note leaves the snapshot
   unchanged and that reordering refusals requires fresh approval.
2. **Give each requirement a stable ID.** Assign it once and preserve it
   when rows move. Trace each decision from its parent or child clause to
   the reviewed translation, ledger entry and acceptance evidence.
3. **Compare two independent readings.** Have two LLM sessions interpret
   the same workflow independently. Show the owner where they disagree and
   where either supplied a decision the contract leaves open.
4. **Show the owner what the rules mean.** Generate a plain-language review
   from the translated rules. Include defaults, refusal order and inherited
   policies with their versions. Ask the owner to confirm examples that
   distinguish plausible interpretations.
5. **Keep the approved translation.** Store exact conditions and their
   source IDs as declarative records. Use a shared transformation tool to
   build the ledger. Keep owner-approved expectations independent of the
   logic being tested.

## Example from Collatz

Start at 2 with a budget of one step. The owner expects the sequence
`2, 1` and a completed run. A machine that checks the budget before checking
for 1 will report exhaustion. This one case settles which rule wins, even
if both readers made the same mistake.

## Pilot and measure

Try this first on **Register contact**. Before approval, report unresolved
disagreements, unsupported decisions, untranslated requirements and rules
without an acceptance case. Aim for zero in each category. After the build,
report which cases actually ran and count questions raised after sign-off.

For a later change, such as requiring Collatz players to be registered
contacts, use the stable IDs to show affected workflows, federation
permissions, privacy obligations and tests before the owner approves it.

## Appendix A · Permanent requirement names

Use familiar words across domains. An owner can say “check the positive
start rule” and find it by searching for `rule.positive_start`. The prefix
tells readers what kind of decision they are looking at. The rest names
the business idea. Nobody needs to remember what section 6 means.

### Suggested vocabulary

| What the owner sees | Proposed permanent reference | Existing Collatz package ID |
| --- | --- | --- |
| Actor · Collatz user | `actor.collatz_user` | `AC-1` |
| Workflow · Compute sequence | `workflow.compute_sequence` | `WF-1` |
| Rule · Positive start | `rule.positive_start` | `RU-1` |
| Rule · Valid step budget | `rule.valid_step_budget` | `RU-2` |
| Case · Finish on the last step | `case.finish_on_last_step` | `RN-25` |

Use the same pattern for `purpose`, `record`, `lifecycle`, `privacy` and
`event`. Share the vocabulary across domains. Let each domain name its own
business concepts. Tools add the scope when needed, for example
`web_fun.collatz_conjecture.rule.positive_start`.

### How to keep a reference permanent

1. Suggest a short name at first review. Check that it is unique in its
   scope and save it with the clause. Keep it when the title, wording or
   position changes. Never regenerate it from the latest wording.
2. Keep evaluation order separate. In Collatz, the positive start check is
   the second refusal and maps to `RU-1`. Inserting a new check ahead of it
   changes its position. Cases can still refer to `rule.positive_start`.
3. Keep the name when revising the same requirement. Use the approved
   package digest to identify the exact revision. Give new requirements
   fresh names. Retire old names permanently and link to any successors.
4. Reuse the [existing package IDs](../../design/4b_design_change_requests.md)
   and artifact names. Record which clauses each package element implements.
   One clause may feed several elements. Let readers follow those links
   through the ledger to the sealed artifacts and test evidence.

Pilot this with one child. Insert a refusal, rename a heading and revise
one message. Verify that all existing references still resolve and that
the approval review shows the changed behavior.

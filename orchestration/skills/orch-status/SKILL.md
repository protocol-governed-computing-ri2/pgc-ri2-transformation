---
name: orch-status
description: Report where an orchestration run stands, which checkpoint waits for the person, and its command log. Use when the person asks about a run's progress or its log.
---

# Report a run

1. Run from the workspace root: `python3 -I pgc-ri2-transformation/orchestration/orch.py status <run>`. Runs live in `transformation_log/`, one folder each, named `<system>.CR_<n>.<UTC time>`.
2. Report each checkpoint's state, and the path of the sheet that waits for the person, if any.
3. When the person asks for the commands, run `orch.py log <run>` and give them its output.

Report what the commands print. Change nothing.

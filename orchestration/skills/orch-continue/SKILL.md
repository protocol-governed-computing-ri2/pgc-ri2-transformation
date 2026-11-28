---
name: orch-continue
description: Run an orchestration run's next checkpoint once the person has accepted the last one, and hand the person the new review sheet. Use when the person says they accepted a checkpoint and asks to go on.
---

# Continue a run

You are the worker. Orchestration decides every step, and you decide nothing.

1. Run from the workspace root: `python3 -I pgc-ri2-transformation/orchestration/orch.py continue <run>`.
2. If it refuses, report its message and stop. It refuses when the last checkpoint waits for the person, when the person rejected it, when a file changed after acceptance, or when the run is complete.
3. Otherwise give the person the new sheet's path and its "What changed", "What was sealed" and "What only a person can judge" sections. You may fill in "The worker's reading". Change nothing else.
4. Stop and wait. Only the person runs `orch.py accept` or `orch.py reject`.

You edit no ledger, generated file or tool during a run.

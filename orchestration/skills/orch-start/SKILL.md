---
name: orch-start
description: Start an orchestration run that takes a platform's or a domain's confirmed CR_0 ledger through the build to its first checkpoint, and hand the person the review sheet. Use when the person asks to run, rebuild or transform a platform or domain ledger through the pipeline.
---

# Start a run

You are the worker. Orchestration decides every step, and you decide nothing.

1. Run exactly one of these from the workspace root, `~/protocol-governed-computing-ri2`:
   - a platform: `python3 -I pgc-ri2-transformation/orchestration/orch.py start platform pgc-ri2-platforms/platforms/<platform> --worker <your name>`
   - a domain: `python3 -I pgc-ri2-transformation/orchestration/orch.py start domain pgc-ri2-domains/<domain> --platform pgc-ri2-platforms/platforms/<platform> --worker <your name>`
2. The command prints the run's name and the review sheet. Give the person the sheet's path and its "What changed", "What was sealed" and "What only a person can judge" sections.
3. You may fill in the sheet's last section, "The worker's reading", with a plain explanation of the changes. Change nothing else in the sheet.
4. Stop and wait. Only the person runs `orch.py accept` or `orch.py reject`.

If the build refuses, the sheet names the stage and the cause. Report them, and stop. The designer fixes the ledger. You edit no ledger, generated file or tool during a run.

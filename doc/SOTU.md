# RI-2 handoff · 2026-12-22 · Slice 2 mid-course correction

- We published `dev/7` as `instance-7`. Work continues on `dev/8`.
- We tested parent and workflow contracts with standalone Collatz in `web_fun`.
  The separate `cr_pilot` branches hold the prototype, dossiers and recommendations.
- Snapshot Explorer now browses sealed releases, compares artifacts and shows
  rules across pinned federation members. See the runbook, section 6.
- `dev/8` includes a shared web interface for standalone and federated releases.
  Keep `pgc-ri2-execution/crates/http/src/web/` domain-neutral. The demo guide belongs to
  `pgc-ri2-conformance/testdrive.txt`. Preserve the declared inputs, access checks
  and public results when modernizing CRs. Verify with `conform.sh` and
  `testdrive.sh` on a host that allows local sockets.

**Start with the [revised Slice 2 plan](SLICE_2_PLAN.md).** Resume at step 3
of the pilot report. **Before finalizing the parent and workflow templates,
agree on permanent names for rules and requirements.** Review
[Appendix A · Permanent requirement names](cr_pilot/CR_UPTAKE_IMPROVEMET_SUGGESTIONS.md#appendix-a--permanent-requirement-names).
Pilot the names in standalone `web_contacts` at `CR_0`. Keep the pilot branches unmerged.

Read the report from `pgc-ri2-transformation` without switching branches.

```sh
git show cr_pilot:doc/cr_pilot/CODEX_REPORT_WEB_FUN_REHOST_LEARNINGS.md
```

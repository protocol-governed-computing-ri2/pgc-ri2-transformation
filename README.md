# pgc-ri2-transformation

The human side of RI-2. People define what a platform or a domain must do and what must hold, in
readable artifacts, and transformation turns those definitions into seeds and generated artifacts
for the machine side.

| Path | Holds |
|---|---|
| `doc/` | About building RI-2: the architecture, the session handoff and the design papers |
| `catalogs/` | What every platform or domain shares: the ledger template and the capability map |
| `tools/` | The tools every platform and domain uses. They hold no content: each takes its registry, proposal and case file as arguments |

Platforms live in `pgc-ri2-platforms`, and domains in `pgc-ri2-domains` (Architecture Part VII).
The runbook in `.github` gives every command.

## Acknowledgement

RI-2 is designed and developed with the help of Claude Code, Anthropic's coding assistant.

# pgc-ri2-transformation

The human side of RI-2. People define what a platform or a domain must do and what must hold, in
readable artifacts, and transformation turns those definitions into seeds for the machine side.

| Path | Holds |
|---|---|
| `doc/` | About building RI-2: the architecture and the session handoff |
| `dossiers/<system>/` | What one system requires: its checklist, which a designer owns and edits |
| `dossiers/<system>/seeds/` | Generated from that checklist: one seed per lane, and a deployment file for configuration, which stays out of the snapshot. Nobody edits them |
| `registry/<lane>/<KIND>/` | The authored set: each artifact a person accepts, in the folder of its lane and its kind, such as `registry/platform-policy/PLATFORM_CONSTITUTION/`. The platform lanes move to `pgc-ri2-platforms`, and the domain lanes to `pgc-ri2-domains` (Architecture §22) |
| `tools/checklist_seeds.py` | Generates a checklist's seeds. It uses only the Python standard library |

Regenerate a checklist's seeds from this repository's root:

```bash
python3 tools/checklist_seeds.py dossiers/<system>/CHECKLIST_<NAME>_V0.md dossiers/<system>/seeds
```

## Acknowledgement

RI-2 is designed and developed with the help of Claude Code, Anthropic's coding assistant.

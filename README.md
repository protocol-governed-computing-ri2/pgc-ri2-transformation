# pgc-ri2-transformation

The human side of RI-2. People define what a platform or a domain must do and what must hold, in
readable artifacts, and transformation turns those definitions into seeds for the machine side.

| Path | Holds |
|---|---|
| `doc/RI-2_ARCHITECTURE_DISCUSSION.md` | The architecture |
| `doc/SOTU.md` | The session handoff, newest entry first |
| `doc/CHECKLIST_*.md` | One checklist per platform. A designer owns and edits it |
| `doc/seeds/` | The seeds generated from each checklist, one per lane. Nobody edits a seed |
| `tools/checklist_seeds.py` | Generates a checklist's seeds. It uses only the Python standard library |

Regenerate a checklist's seeds from this repository's root:

```bash
python3 tools/checklist_seeds.py doc/CHECKLIST_<NAME>_V0.md doc/seeds
```

## Acknowledgement

RI-2 is designed and developed with the help of Claude Code, Anthropic's coding assistant.

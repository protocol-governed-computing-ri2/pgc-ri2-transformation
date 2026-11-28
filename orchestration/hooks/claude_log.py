"""Claude Code's hook for orchestration (doc/ORCHESTRATION.md §5 and §6).

    python3 -I orchestration/hooks/claude_log.py guard    (PreToolUse, Bash)
    python3 -I orchestration/hooks/claude_log.py log      (PostToolUse and PostToolUseFailure, Bash|Edit|Write)

Claude Code passes the tool call as JSON on standard input.

`guard` denies any Bash command that runs `orch.py accept` or `orch.py reject`, since only a person
accepts or rejects a checkpoint. It backs the deny rules in the workspace's `.claude/settings.json`,
whose patterns a command can dodge by its spelling.

`log` appends one JSON line for the tool call to the open run's part, `log.claude.jsonl`. The
workspace's `transformation_log/ACTIVE` names the open run. With no open run, it logs nothing.
Orchestration merges the part into the run's `log.jsonl` at its next command.

A hook must never stop the worker by failing, so `log` swallows its own errors. Uses only the
Python standard library.
"""

from __future__ import annotations

import datetime
import json
import re
import shlex
import sys
from pathlib import Path

WORKSPACE = Path(__file__).resolve().parents[3]
LOGS = WORKSPACE / "transformation_log"
# `orch.py` with `accept` or `reject` as its subcommand, with any flags between them
DECIDES = re.compile(r"orch\.py['\"]?(?:\s+--?\S+(?:\s+\S+)?)*\s+['\"]?(accept|reject)\b")


def guard(call: dict) -> int:
    command = (call.get("tool_input") or {}).get("command") or ""
    if DECIDES.search(command):
        print(json.dumps({"hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": "Only a person accepts or rejects a checkpoint (doc/ORCHESTRATION.md §6). "
                                        "Hand the person the review sheet and stop.",
        }}))
    return 0


def log(call: dict) -> int:
    marker = LOGS / "ACTIVE"
    if not marker.is_file():
        return 0
    run = LOGS / marker.read_text().strip()
    if not (run / "run.json").is_file():
        return 0
    tool = call.get("tool_name", "?")
    given = call.get("tool_input") or {}
    line = {"at": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="milliseconds").replace("+00:00", "Z"),
            "source": "claude", "worker": "claude", "checkpoint": None, "tool": tool,
            "exit": 1 if call.get("hook_event_name") == "PostToolUseFailure" else 0,
            "cwd": call.get("cwd"), "session": call.get("session_id")}
    if tool == "Bash":
        command = given.get("command") or ""
        line["command"] = command
        try:
            line["argv"] = shlex.split(command)
        except ValueError:
            line["argv"] = [command]
    else:
        line["file"] = given.get("file_path")
    part = run / "log.claude.jsonl"
    line["seq"] = (sum(1 for _ in part.open()) if part.is_file() else 0) + 1
    with part.open("a") as f:
        f.write(json.dumps(line) + "\n")
    return 0


def main(argv: list[str]) -> int:
    if len(argv) != 2 or argv[1] not in ("guard", "log"):
        print(__doc__, file=sys.stderr)
        return 0
    try:
        call = json.loads(sys.stdin.read() or "{}")
        return guard(call) if argv[1] == "guard" else log(call)
    except Exception as e:  # a hook never stops the worker by failing
        print(f"claude_log.py {argv[1]}: {e}", file=sys.stderr)
        return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

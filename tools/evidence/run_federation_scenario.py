"""Replay a federation's scenario across its members, and write its report.

    python3 -I tools/evidence/run_federation_scenario.py <manifest snapshot> <scenario> --store <snapshots>
        --data <dir> --evidence <dir> --fuel <units> --workspace <dir> --token <file>

- **The manifest names every member.** The runner reads the manifest through the inspector, and runs
  each step on the seal the manifest names for the step's domain. It reads no folder to find a
  member.
- **Each step is one request, and what crosses after it.** The runner runs the step with `run`. It
  then relays with `relay`, and delivers with `deliver` to each subscriber, caller and provider the
  manifest names. It repeats the relay and the deliveries until a round delivers nothing, at most
  five rounds, so a request and its reply both settle within the step. `run` and `deliver` each get
  the manifest, so an ask step reaches each interactive service the manifest permits.
- **A step names what it expects.** `expect` is the step's outcome. `then` lists each delivery the
  relay causes, as an operation and its outcome, and an empty list says nothing crosses. `domain`
  names the member that serves the operation, when its public name starts with another word. `as` keeps
  the step's `id` output, and `@<name>` in a later request gives it back. `role` names the role the
  caller acts in. `signed_in`, in place of `caller`, names a person by the address they signed in
  with, and the step reaches the member under the member's own reference for them, as a page does.
- **The owner assigns each role first.** An `assign` step has the owner, `by`, give `principal` the
  role it names in `domain`, with `roles assign`, before any request acts in it.
- **The data folder starts empty.** The runner refuses a data folder that holds records. It then
  activates each member's release on its empty store with `activate`, as a release does (decision 7).

It writes `<data>/SCENARIO_REPORT.md`, one row per step and one per delivery, each with its execution
record. The report is a view. The records in the evidence folder stay the truth. It prints
`<n> steps, <m> deliveries, every expectation met`, and exits 1 at the first expectation a step
misses. Uses only the Python standard library.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "lib"))
import store as snapshot_store  # noqa: E402

USAGE = __doc__.split("\n\n")[1]
FLAGS = ("--store", "--data", "--evidence", "--fuel", "--workspace", "--token")


def call(args: list) -> str:
    done = subprocess.run([str(a) for a in args], capture_output=True, text=True)
    if done.returncode != 0:
        raise SystemExit(f"refused: {Path(str(args[0])).name} exited {done.returncode}: {(done.stderr or done.stdout).strip()}")
    return done.stdout


def ran(out: str) -> tuple[str, str | None, str]:
    """The first run's outcome, its `id` output when it gives one, and its record."""
    lines = out.splitlines()
    head = next(line for line in lines if ": " in line and not line.startswith(" "))
    outcome = head.split(": ", 1)[1].split(" (", 1)[0]
    ident = next((line.split(": ", 1)[1] for line in lines if line.startswith("  id: ")), None)
    record = next(line.split(" ", 1)[1] for line in lines if line.startswith("record "))
    return outcome, ident, record


def main(argv: list[str]) -> int:
    a, flags = list(argv[1:]), {}
    for f in FLAGS:
        if f in a:
            i = a.index(f)
            flags[f] = a[i + 1]
            del a[i:i + 2]
    if len(a) != 2 or set(flags) != set(FLAGS):
        print(USAGE)
        return 2
    manifest, scenario = Path(a[0]), json.loads(Path(a[1]).read_text())
    snaps, data, evidence, fuel = Path(flags["--store"]), Path(flags["--data"]), Path(flags["--evidence"]), flags["--fuel"]
    ws = Path(flags["--workspace"])
    run, relay, deliver, activate, roles = (ws / "pgc-ri2-execution" / "target" / "release" / b for b in ("run", "relay", "deliver", "activate", "roles"))
    inspect = ws / "pgc-ri2-snapshot" / "target" / "release" / "inspect"
    if data.is_dir() and any(data.glob("*/records.json")):
        print(f"refused: {data} holds records already. A scenario starts from an empty data folder")
        return 1
    data.mkdir(parents=True, exist_ok=True)
    fed = scenario["federation"]
    decl = json.loads(call([inspect, manifest, "--evidence", evidence, "--token", flags["--token"],
                            "platform::PBRO_ARTIFACT_BY_IDENTITY", f"identity={fed}::FPMF_{fed.upper()}"]))["declaration"]
    members = {m["domain"]: snapshot_store.where(snaps, m["seal"]) for m in decl["members"]}
    for m in sorted(members):
        call([activate, members[m], "--data", data])
    subscribers = sorted({s["subscriber"] for s in decl.get("subscriptions") or []}
                         | {r["caller"] for r in decl.get("requests") or []}
                         | {r["contract"].split("::", 1)[0] for r in decl.get("requests") or []})
    kept: dict[str, str] = {}
    link = os.path.relpath(evidence.resolve(), data.resolve())
    rows, crossed = [], 0
    for n, step in enumerate(scenario["steps"], 1):
        if "assign" in step:
            # the owner gives a person a role before the requests that act in it
            if step["domain"] not in members:
                print(f"refused: step {n} assigns a role in {step['domain']}, and the manifest lists no member {step['domain']}")
                return 1
            record = call([roles, "assign", members[step["domain"]], "--data", data, "--evidence", evidence,
                           "--by", step["by"], step["principal"], step["assign"]]).split("record ", 1)[1].split()[0]
            rows.append(f"| {n} | {step['by']} | assign {step['assign']} to {step['principal']} in {step['domain']} | assigned | [{record[:12]}…]({link}/{record}.json) |")
            continue
        domain = step.get("domain") or step["operation"].split(".", 1)[0]
        if domain not in members:
            print(f"refused: step {n} runs {step['operation']}, and the manifest lists no member {domain}")
            return 1
        # a yes or no value goes as `true` or `false`, the text the runtime reads as one
        inputs = [f"{k}={kept[v[1:]] if isinstance(v, str) and v.startswith('@') else v if isinstance(v, str) else json.dumps(v)}" for k, v in step.get("request", {}).items()]
        role = ["--role", step["role"]] if step.get("role") else []
        # a person who signed in reaches a member as the member knows them (D138)
        caller = ["--signed-in", step["signed_in"]] if step.get("signed_in") else ["--caller", step["caller"]]
        outcome, ident, record = ran(call([run, members[domain], step["operation"], *caller, *role, "--data", data,
                                           "--evidence", evidence, "--fuel", fuel, "--federation", manifest, *inputs]))
        who = step.get("signed_in") or step["caller"]
        who = f"{who}, as {step['role']}" if step.get("role") else who
        rows.append(f"| {n} | {who} | `{step['operation']}` | {outcome} | [{record[:12]}…]({link}/{record}.json) |")
        if outcome != step["expect"]:
            print(f"step {n}: {step['operation']} gave {outcome}, and the scenario expects {step['expect']}")
            return 1
        if step.get("as"):
            if ident is None:
                print(f"step {n}: {step['operation']} gives no id to keep as {step['as']}")
                return 1
            kept[step["as"]] = ident
        got = []
        for _ in range(5):
            call([relay, manifest, "--data", data])
            before = len(got)
            for sub in subscribers:
                for line in call([deliver, members[sub], sub, "--data", data, "--evidence", evidence, "--fuel", fuel, "--federation", manifest]).splitlines():
                    if line.startswith("delivered to "):
                        workflow, rest = line[len("delivered to "):].split(": ", 1)
                        op = f"{sub}.{workflow.split('::DBWF_', 1)[1].lower()}"
                        out = rest.split(" (", 1)[0]
                        got.append({"operation": op, "outcome": out})
                        rows.append(f"|  | relayed | `{op}` | {out} | [{rest.rsplit(' ', 1)[1][:12]}…]({link}/{rest.rsplit(' ', 1)[1]}.json) |")
            if len(got) == before:
                break
        crossed += len(got)
        if sorted(map(json.dumps, got)) != sorted(map(json.dumps, step.get("then", []))):
            print(f"step {n}: the relay caused {got}, and the scenario expects {step.get('then', [])}")
            return 1
    (data / "SCENARIO_REPORT.md").write_text(
        f"# The {fed} scenario\n\n{scenario['about']}\n\n| Step | Caller | Operation | Outcome | Record |\n| --- | --- | --- | --- | --- |\n"
        + "\n".join(rows) + "\n")
    print(f"{len(scenario['steps'])} steps, {crossed} deliveries, every expectation met")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

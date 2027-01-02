"""Run a federation's cases across its members, each on a store of its own, and report each one.

    python3 -I tools/evidence/run_federation_cases.py <manifest snapshot> <cases> --store <snapshots>
        --work <dir> --evidence <dir> --fuel <units> --workspace <dir> --token <file> --secrets <dir>
        [--earlier <manifest snapshot>] [--jobs <n>]

- **Each case starts from nothing.** The runner gives each case a data folder of its own under
  `--work`, copies each member's secret from `--secrets` into it, and starts a stand-in mail server
  for the case. A case's `mailbox` is what the stand-in holds and how it answers, in the form run
  cases name a mailbox's `given`: `"server": "loses_ack"` takes each message and breaks off before
  it acknowledges it. The runner activates each member's release on the empty store.
- **A case states what it expects before it runs.** Each step names one action and what it must
  give:
  - `run`: one request, with `domain`, `signed_in` and `request`. `expect` is its outcome. `gives`
    names response fields and their values. `as` keeps its `id` output, and `@<name>` gives it back.
    `@<domain>.<type>` gives the identifier of the only record of that type the domain's store holds.
    `signed_in` names a person by the address they signed in with, so the run reaches the member under
    the member's own reference for them. `caller`, in its place, only states a name, which proves nothing.
  - `settle`: relay with `relay`, and deliver with `deliver` to every member, until a round delivers
    nothing, at most five rounds. `expect` lists each delivery as an operation and its outcome.
  - `deliver`: deliver to one `domain` once, after one relay, with `now` passed to the scheduler.
    `expect` lists the deliveries.
  - `again`: deliver the latest event the domain's trail relayed in a second time, as a broker might.
  - `stop`: on `run` or `deliver`, sets `PGC_STOP_AT` to `<point>@<operation>`, so the process stops
    there as a crash would. The step then expects the stop, and its own `expect` is not read.
  - `assign` and `revoke`: the owner, `by`, gives `principal` the role the step names in `domain`,
    or takes it away, as `roles assign` and `roles revoke` do. `refused` expects a refusal, with a
    line that holds the text. A `run` step's `role` names the role its caller acts in.
  - `loses_secret` and `regains_secret`: takes a member's secret away, and gives it back. A run that
    must assign a keyed address then stops, so the platform parks the delivery that started it.
  - `unpark`: the operator releases the one event parked at the member it names. `expect` lists
    the deliveries.
  - `activate`: activates one member's release at the revision `ready` reports. With `release`, a
    release name such as `web_contacts.0@local_unsigned.0`, it activates that release instead,
    and with `refused`, the step expects activation to refuse, with a line that holds the text.
  - `upgrade`: a case that names `starts_on: earlier` runs under the `--earlier` manifest and its
    members until this step. The step moves the case to the head manifest, and activates each
    member whose release changed.
  - `check`: `stage` names a record by `domain`, `type` and `id`, and the stage it must stand in;
    `sends` is how many sends the platform's mail door has begun in the case; `sent` lists each letter the
    mail server took, by who it goes `to` and its `subject`; `requests` is how many
    service requests a member's trail holds; `restored` names a `domain` and how many execution
    records its chain holds that a start restored, each for a run no other record in the chain
    names; `log_holds_no` lists values the platform's intents and receipts log must not hold;
    `count` names a `domain`, a record `type` and how many records of it the store holds, or with
    `stage`, how many stand in that stage;
    `store_holds_no` names a `domain` and the `values` its store must not hold.
- **A case may stay open.** A case that names `open`, the reason it is blocked, runs like any
  other. When it misses, the runner prints what it observed and the reason, and counts no failure.
- **Every member runs under the manifest.** `run` and `deliver` each get it, so an ask step reaches
  each interactive service the manifest permits.

The summary separates executed cases from blocked ones. A failure sets exit code 1. The
records in the evidence folder stay the truth. Uses only the Python standard library.
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "lib"))
import store as snapshot_store  # noqa: E402
import stores  # noqa: E402
from seat import seat  # noqa: E402

USAGE = __doc__.split("\n\n")[1]
FLAGS = ("--store", "--work", "--evidence", "--fuel", "--workspace", "--token", "--secrets")
STOPPED = 86


class Missed(Exception):
    """A step gave something other than what the case expects."""


def call(args: list, env: dict | None = None) -> subprocess.CompletedProcess:
    return subprocess.run([str(a) for a in args], capture_output=True, text=True, env={**os.environ, **(env or {})})


def must(args: list) -> str:
    done = call(args)
    if done.returncode != 0:
        raise Missed(f"{Path(str(args[0])).name} exited {done.returncode}: {(done.stderr or done.stdout).strip()}")
    return done.stdout


def deliveries(out: str, domain: str) -> list[dict]:
    got = []
    for line in out.splitlines():
        if line.startswith("delivered to "):
            workflow, rest = line[len("delivered to "):].split(": ", 1)
            got.append({"operation": f"{domain}.{workflow.split('::DBWF_', 1)[1].lower()}", "outcome": rest.split(" (", 1)[0]})
    return got


def same(got: list, want: list) -> bool:
    return sorted(map(json.dumps, got)) == sorted(map(json.dumps, want))


def main(argv: list[str]) -> int:
    a, flags = list(argv[1:]), {}
    for f in FLAGS + ("--earlier", "--jobs"):
        if f in a:
            i = a.index(f)
            flags[f] = a[i + 1]
            del a[i:i + 2]
    if len(a) != 2 or not set(FLAGS) <= set(flags):
        print(USAGE)
        return 2
    manifest, spec = Path(a[0]), json.loads(Path(a[1]).read_text())
    snaps, work, evidence, fuel = Path(flags["--store"]), Path(flags["--work"]), Path(flags["--evidence"]), flags["--fuel"]
    ws = Path(flags["--workspace"])
    bin_ = ws / "pgc-ri2-execution" / "target" / "release"
    inspect = ws / "pgc-ri2-snapshot" / "target" / "release" / "inspect"
    fed = spec["federation"]

    def pins(at: Path) -> dict:
        """The release a sealed manifest version pins for each member."""
        decl = json.loads(must([inspect, at, "--evidence", evidence, "--token", flags["--token"],
                                "platform::PBRO_ARTIFACT_BY_IDENTITY", f"identity={fed}::FPMF_{fed.upper()}"]))["declaration"]
        return {m["domain"]: snapshot_store.where(snaps, m["seal"]) for m in decl["members"]}

    members = pins(manifest)
    # the manifest version each case starts on: the head, or the one `--earlier` names
    starts = {None: (manifest, members)}
    if "--earlier" in flags:
        starts["earlier"] = (Path(flags["--earlier"]), pins(Path(flags["--earlier"])))
    failed = blocked = setup_errors = 0
    # a case names its transports; one with none runs on one platform, and the link runner takes `link`
    cases = [c for c in spec["cases"] if "one" in c.get("transports", ["one"])]
    def one(n: int, case: dict) -> dict:
        """Run one case on its own data folder and stand-in, and give back its counts and lines."""
        res = {"failed": 0, "blocked": 0, "setup": 0, "lines": []}
        say = res["lines"].append
        data = work / str(n) / "data"
        shutil.rmtree(work / str(n), ignore_errors=True)
        (data / "platform" / "secrets").mkdir(parents=True)
        for m in members:
            secret = Path(flags["--secrets"]) / f"{m}.secret"
            if secret.is_file():
                shutil.copy(secret, data / "platform" / "secrets")
        mailbox = work / str(n) / "mailbox.json"
        mailbox.write_text(json.dumps(case.get("mailbox", {"inbox": []})))
        secrets_file = data / "web_mail_client" / "mailbox.secrets"
        stand_in = subprocess.Popen([str(bin_ / "stand-in"), str(mailbox), "--secrets", str(secrets_file), "--sent", str(data / "sent.json")],
                                    stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        kept: dict[str, str] = {}
        on = starts.get(case.get("starts_on"))
        if on is None:
            res['blocked'] += 1
            res['setup'] += 1
            say(f"BLOCK {case['name']}\n      the case starts on {case['starts_on']}, and the runner has no such manifest")
            stand_in.kill()
            return res
        now = {"manifest": on[0], "members": dict(on[1]), "head": (manifest, members), "snaps": snaps}
        started = False
        try:
            for _ in range(50):
                if secrets_file.is_file() and secrets_file.stat().st_size:
                    break
                if stand_in.poll() is not None:
                    raise Missed("the stand-in mail server exited during setup")
                time.sleep(0.1)
            else:
                raise Missed("the stand-in mail server did not start during setup")
            for m in sorted(now["members"]):
                must([bin_ / "activate", now["members"][m], "--data", data])
            started = True
            for k, step in enumerate(case["steps"], 1):
                try:
                    play(step, now, bin_, data, evidence, fuel, kept)
                except Missed as e:
                    raise Missed(f"step {k}: {e}")
            say(f"ok    {case['name']}{'  (an open case that now holds)' if case.get('open') else ''}")
        except Missed as e:
            if not started:
                res['blocked'] += 1
                res['setup'] += 1
                say(f"BLOCK {case['name']}\n      setup failed: {e}")
            elif case.get("open"):
                res['blocked'] += 1
                say(f"open  {case['name']}\n      {e}\n      open because {case['open']}")
            else:
                res['failed'] += 1
                say(f"FAIL  {case['name']}\n      {e}")
        finally:
            stand_in.kill()
        return res

    # the cases are independent, each on its own folder and stand-in, so they run side by side;
    # each case's lines print whole, in case order
    jobs = max(1, int(flags.get("--jobs", os.cpu_count() or 1)))
    with ThreadPoolExecutor(max_workers=jobs) as pool:
        results = list(pool.map(lambda nc: one(*nc), enumerate(cases, 1)))
    for res in results:
        failed += res["failed"]
        blocked += res["blocked"]
        setup_errors += res["setup"]
        for line in res["lines"]:
            print(line)
    print(f"\nfederation one: {len(cases) - blocked} cases, {failed} failed, {blocked} blocked")
    return 1 if failed or setup_errors else 0


def ready_then_activate(bin_: Path, release: Path, data: Path) -> subprocess.CompletedProcess:
    """Activate a release at the revision `ready` reports, as the operator approves it."""
    ready = call([bin_ / "ready", release, "--data", data])
    if ready.returncode != 0:
        return ready
    expect = next((line.split("activate with ", 1)[1].split() for line in ready.stdout.splitlines() if line.startswith("activate with ")), [])
    return call([bin_ / "activate", release, "--data", data, *expect])


def play(step: dict, now: dict, bin_: Path, data: Path, evidence: Path, fuel: str, kept: dict) -> None:
    members, manifest = now["members"], now["manifest"]
    fed = ["--federation", manifest]
    def value(v):
        """A request's value as text: a kept identifier, the only record of a type a store holds, or as given."""
        if not isinstance(v, str) or not v.startswith("@"):
            return v if isinstance(v, str) else json.dumps(v)
        if v[1:] in kept:
            return kept[v[1:]]
        domain, kind = v[1:].split(".")
        held = list(((stores.read(data / domain) or {}).get("records") or {}).get(kind) or {})
        if len(held) != 1:
            raise Missed(f"{domain} holds {len(held)} {kind} records, and {v} names the only one")
        return held[0]
    if "run" in step:
        domain = step["domain"]
        env = {"PGC_STOP_AT": f"{step['stop']}@{step['run']}"} if step.get("stop") else None
        role = ["--role", step["role"]] if step.get("role") else []
        who = ["--signed-in", step["signed_in"]] if step.get("signed_in") else ["--caller", step["caller"]]
        done = call([bin_ / "run", members[domain], step["run"], *who, *role, "--data", data, "--evidence", evidence,
                     "--fuel", fuel, *fed, *[f"{k}={value(v)}" for k, v in step.get("request", {}).items()]], env)
        if step.get("stop"):
            if done.returncode != STOPPED:
                raise Missed(f"{step['run']} should stop at {step['stop']}, and exited {done.returncode}: {(done.stderr or done.stdout).strip()}")
            return
        if done.returncode != 0:
            raise Missed(f"run exited {done.returncode}: {(done.stderr or done.stdout).strip()}")
        lines = done.stdout.splitlines()
        outcome = next(line for line in lines if ": " in line and not line.startswith(" ")).split(": ", 1)[1].split(" (", 1)[0]
        if outcome != step["expect"]:
            raise Missed(f"{step['run']} gave {outcome}, and the case expects {step['expect']}")
        response = {line.strip().split(": ", 1)[0]: line.strip().split(": ", 1)[1] for line in lines if line.startswith("  ") and ": " in line and "→" not in line}
        for field, want in step.get("gives", {}).items():
            if response.get(field) != (json.dumps(want) if isinstance(want, bool) else str(want)):
                raise Missed(f"{step['run']} gives {field} {response.get(field)!r}, and the case expects {want!r}")
        if step.get("as"):
            kept[step["as"]] = response.get("id") or ""
    elif "settle" in step:
        got = []
        for _ in range(5):
            must([bin_ / "relay", manifest, "--data", data])
            before = len(got)
            for m in sorted(members):
                got += deliveries(must([bin_ / "deliver", members[m], m, "--data", data, "--evidence", evidence, "--fuel", fuel, *fed]), m)
            if len(got) == before:
                break
        if not same(got, step.get("expect", [])):
            raise Missed(f"settling gave {got}, and the case expects {step.get('expect', [])}")
    elif "deliver" in step:
        domain = step["deliver"]
        must([bin_ / "relay", manifest, "--data", data])
        env = {"PGC_STOP_AT": step["stop"]} if step.get("stop") else None
        clock = ["--now", step["now"]] if step.get("now") else []
        done = call([bin_ / "deliver", members[domain], domain, "--data", data, "--evidence", evidence, "--fuel", fuel, *clock, *fed], env)
        if step.get("stop"):
            if done.returncode != STOPPED:
                raise Missed(f"delivery to {domain} should stop at {step['stop']}, and exited {done.returncode}: {(done.stderr or done.stdout).strip()}")
            return
        if done.returncode != 0:
            raise Missed(f"deliver exited {done.returncode}: {(done.stderr or done.stdout).strip()}")
        got = deliveries(done.stdout, domain)
        if not same(got, step.get("expect", [])):
            raise Missed(f"delivering to {domain} gave {got}, and the case expects {step.get('expect', [])}")
    elif "loses_secret" in step or "regains_secret" in step:
        secret = data / "platform" / "secrets" / f"{step.get('loses_secret') or step['regains_secret']}.secret"
        away = secret.with_suffix(".away")
        (secret.rename(away) if "loses_secret" in step else away.rename(secret))
    elif "unpark" in step:
        domain = step["unpark"]
        parked = [p["event_id"] for part in (stores.read(data / domain) or {}).get("subdomains", {}).values()
                  for p in (part.get("listener") or {}).get("parked") or []]
        if len(parked) != 1:
            raise Missed(f"{domain} holds {len(parked)} parked events, and an unpark step releases one")
        got = deliveries(must([bin_ / "deliver", members[domain], domain, "--data", data, "--evidence", evidence, "--fuel", fuel, "--release", parked[0], *fed]), domain)
        if not same(got, step.get("expect", [])):
            raise Missed(f"unparking at {domain} gave {got}, and the case expects {step.get('expect', [])}")
    elif "again" in step:
        domain = step["again"]
        log = stores.trail(data / domain)
        ids = [e[k]["event_id"] for e in log for k in ("relayed_request", "relayed_reply", "relayed_event") if k in e]
        if not ids:
            raise Missed(f"{domain}'s trail holds no relayed entry to deliver again")
        out = must([bin_ / "deliver", members[domain], domain, "--data", data, "--evidence", evidence, "--fuel", fuel, "--again", ids[-1], *fed])
        if not out.startswith("dropped 1 "):
            raise Missed(f"a second delivery of {ids[-1]} gave: {out.strip()}")
    elif "assign" in step or "revoke" in step:
        verb = "assign" if "assign" in step else "revoke"
        if step.get("refused") is None:
            seat(bin_, members[step["domain"]], step["domain"], data, evidence, step["by"])
        done = call([bin_ / "roles", verb, members[step["domain"]], "--data", data, "--evidence", evidence,
                     "--by", step["by"], step["principal"], step[verb]])
        said = (done.stdout + done.stderr).strip()
        if step.get("refused") is not None:
            if done.returncode == 0 or step["refused"] not in said:
                raise Missed(f"{verb} {step[verb]} should be refused with {step['refused']!r}, and gave: {said}")
        elif done.returncode != 0:
            raise Missed(f"{verb} {step[verb]} exited {done.returncode}: {said}")
    elif "activate" in step:
        domain = step["activate"]
        release = members[domain]
        if step.get("release"):
            names = {e["name"]: e["identity"] for e in snapshot_store.index(now["snaps"])}
            seal = names.get(f"{step['release']}:binding")
            if seal is None:
                raise Missed(f"the store holds no release {step['release']}")
            release = snapshot_store.where(now["snaps"], seal)
        done = ready_then_activate(bin_, release, data)
        said = (done.stderr + done.stdout).strip()
        if step.get("refused"):
            if done.returncode == 0 or step["refused"] not in said:
                raise Missed(f"activating {step.get('release') or domain} should refuse with {step['refused']!r}, and gave: {said}")
        elif done.returncode != 0:
            raise Missed(f"activating {step.get('release') or domain} exited {done.returncode}: {said}")
    elif "upgrade" in step:
        manifest, head = now["head"]
        for m in sorted(head):
            if head[m] != now["members"].get(m):
                done = ready_then_activate(bin_, head[m], data)
                if done.returncode != 0:
                    raise Missed(f"upgrading {m} exited {done.returncode}: {(done.stderr or done.stdout).strip()}")
        now["manifest"], now["members"] = manifest, dict(head)
    elif "check" in step:
        c = step["check"]
        if "stage" in c:
            records = stores.records(data / c["domain"])
            ids = [value(c["id"])] if c.get("id") else sorted(records.get(c["type"], {}))
            for i in ids:
                stage = records.get(c["type"], {}).get(i, {}).get("stage")
                if stage != c["stage"]:
                    raise Missed(f"{c['type']} {i} stands at {stage}, and the case expects {c['stage']}")
        if "sends" in c:
            log = data / "platform" / "intents_and_receipts"
            sends = sum(1 for line in (log.read_text().splitlines() if log.is_file() else []) if json.loads(line).get("record") == "intent")
            if sends != c["sends"]:
                raise Missed(f"the mail door began {sends} sends, and the case expects {c['sends']}")
        if "sent" in c:
            # the stand-in writes each letter a moment after it took it
            for _ in range(30):
                at = data / "sent.json"
                letters = json.loads(at.read_text() or "[]") if at.is_file() else []
                if len(letters) >= len(c["sent"]):
                    break
                time.sleep(0.1)
            if len(letters) != len(c["sent"]) or any(want["to"] not in got["to"] or want["subject"] != got["subject"] for want, got in zip(c["sent"], letters)):
                raise Missed(f"the mail server took {[(x['to'], x['subject']) for x in letters]}, and the case expects {c['sent']}")
        if "requests" in c:
            log = stores.trail(data / c["requests"]["domain"])
            made = sum(len(e["requested"]) for e in log if "requested" in e)
            if made != c["requests"]["count"]:
                raise Missed(f"{c['requests']['domain']}'s trail holds {made} requests, and the case expects {c['requests']['count']}")
        if "restored" in c:
            # each place of the domain keeps its own chain: the domain's, and each subdomain's
            chain = []
            domain = c["restored"]["domain"]
            for place, _ in stores.trails(data / domain):
                name = f"{domain}.head" if place == "domain" else f"{domain}.{place}.head"
                head = data / "platform" / "heads" / name
                at = head.read_text().strip() if head.is_file() else None
                while at:
                    record = json.loads((evidence / f"{at}.json").read_text())
                    chain.append(record)
                    at = record["observational"].get("previous")
            restored = [r for r in chain if r["observational"].get("restored")]
            if len(restored) != c["restored"]["count"]:
                raise Missed(f"{c['restored']['domain']}'s chain holds {len(restored)} restored records, and the case expects {c['restored']['count']}")
            for r in restored:
                named = sum(1 for x in chain if x["determinative"].get("run") == r["determinative"].get("run"))
                if not r["determinative"].get("run") or named != 1:
                    raise Missed(f"a restored record names run {r['determinative'].get('run')!r}, which {named} records of the chain name")
        if "count" in c:
            records = stores.records(data / c["count"]["domain"])
            stage = c["count"].get("stage")
            n = sum(1 for r in records.get(c["count"]["type"], {}).values() if stage is None or r.get("stage") == stage)
            if n != c["count"]["count"]:
                raise Missed(f"{c['count']['domain']} holds {n} {c['count']['type']} records{f' at {stage}' if stage else ''}, and the case expects {c['count']['count']}")
        if "store_holds_no" in c:
            text = stores.text(data / c["store_holds_no"]["domain"])
            held = [v for v in c["store_holds_no"]["values"] if v in text]
            if held:
                raise Missed(f"{c['store_holds_no']['domain']}'s store holds {held}")
        if "log_holds_no" in c:
            log = data / "platform" / "intents_and_receipts"
            text = log.read_text() if log.is_file() else ""
            held = [v for v in c["log_holds_no"] if v in text]
            if held:
                raise Missed(f"the intents and receipts log holds {held}")
    else:
        raise Missed(f"the step names no action the runner knows: {sorted(step)}")


if __name__ == "__main__":
    sys.exit(main(sys.argv))

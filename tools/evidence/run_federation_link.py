"""Run a federation's link cases: each member on a node of its own, with a store of its own, and the
nodes joined by the encrypted link (D202, SF-13).

    python3 -I tools/evidence/run_federation_link.py <manifest snapshot> <cases> --store <snapshots>
        --work <dir> --evidence <dir> --fuel <units> --workspace <dir> --token <file> --secrets <dir>
        [--port <first port>]

- **It runs each case whose `transports` lists `link`.** The same case file feeds
  `run_federation_cases.py`, which runs each case whose `transports` lists `one`, or names none. So a
  case that lists both states one expectation for the two transports.
- **Each member runs on its own node.** The runner writes a deployment file that puts each member on a
  node named after it, with its own data folder. It copies only that member's secret there, and activates
  the release. It starts each node once, which makes the member's key pair, and copies each public key to the
  other nodes. A stand-in mail server runs in web_mail_client's folder.
- **The members run only while traffic flows.** A step that needs the link starts every member's
  node, on ports from `--port` up, and stops them when the stores stay unchanged for two seconds.
  Between steps every process is down, so a check reads a store at rest.
- **The steps are those of `run_federation_cases.py`, read for two processes:**
  - `run`: one request through the `run` binary, on the member's own folder, with `stop` as there.
  - `settle`: starts the members and waits for quiet. `expect` lists the deliveries; the runner
    compares their outcomes, from the runs the trails record.
  - `deliver` with `stop`: starts the members, the named one with `PGC_STOP_AT` set, and expects
    that process to stop as a crash would.
  - `again`: delivers the latest relayed entry of the member's trail a second time.
  - `check`: as there, over every member's folder.
  - `post`: starts the members and posts `item` to the member `post` over the link, with the key of the member `from`,
    and expects the answer to hold `expect`. The key is one no node holds when `key` is `wrong`, or when `from` is no member.

The summary separates executed cases from blocked ones. A failure sets exit code 1. Uses only
the Python standard library.
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "lib"))
import store as snapshot_store  # noqa: E402
import stores  # noqa: E402
from seat import seat  # noqa: E402

USAGE = __doc__.split("\n\n")[1]
FLAGS = ("--store", "--work", "--evidence", "--fuel", "--workspace", "--token", "--secrets")
STOPPED = 86
QUIET, LONGEST = 2.0, 60.0


class Missed(Exception):
    """A step gave something other than what the case expects."""


def call(args: list, env: dict | None = None) -> subprocess.CompletedProcess:
    return subprocess.run([str(a) for a in args], capture_output=True, text=True, env={**os.environ, **(env or {})})


def must(args: list) -> str:
    done = call(args)
    if done.returncode != 0:
        raise Missed(f"{Path(str(args[0])).name} exited {done.returncode}: {(done.stderr or done.stdout).strip()}")
    return done.stdout


class Pair:
    """The members of one case, each in its own folder, and their `serve` processes while they run."""

    def __init__(self, members: dict, root: Path, bin_: Path, manifest: Path, evidence: Path, fuel: str, port: int):
        self.members, self.root, self.bin, self.manifest, self.evidence, self.fuel = members, root, bin_, manifest, evidence, fuel
        self.ports = {m: port + i for i, m in enumerate(sorted(members))}
        self.procs: dict = {}
        self.deployment = root / "deployment.json"

    def place(self, store: Path, name: str) -> None:
        """Write the deployment, make each member's keys, and give each node the others' public keys."""
        nodes = {m: {"roles": ["worker", "evidence_store"], "members": [m], "link": f"127.0.0.1:{self.ports[m]}", "store": str(store.resolve()),
                     "data": m, "evidence": str(self.evidence.resolve()), "fuel": int(self.fuel)} for m in self.members}
        # one node, that runs no member, takes the roles this test leaves idle
        nodes["idle"] = {"roles": ["boundary", "signer"], "members": [], "store": str(store.resolve()), "data": "idle", "evidence": "idle", "fuel": 1}
        self.deployment.write_text(json.dumps({"deployment": "link_cases", "manifest": name, "nodes": nodes}, indent=1))
        for m in self.members:
            done = call(self.serve(m))
            if done.returncode == 0 or "lacks the public key" not in done.stdout + done.stderr:
                raise Missed(f"{m}'s node should refuse to run without the other nodes' keys, and gave: {(done.stdout + done.stderr).strip()}")
        for m in self.members:
            for p in self.members:
                if p != m:
                    shutil.copy(self.links(p) / f"{p}.pub", self.links(m))

    def serve(self, m: str) -> list:
        return [self.bin / "serve", "--deployment", self.deployment, "--node", m]

    def links(self, m: str) -> Path:
        return self.data(m) / "platform" / "links"

    def data(self, m: str) -> Path:
        return self.root / m

    def start(self, stops: dict | None = None) -> None:
        logs = {m: self.root / f"serve.{m}.log" for m in self.members}
        began = {m: logs[m].stat().st_size if logs[m].is_file() else 0 for m in self.members}
        for m in sorted(self.members):
            env = {**os.environ, **({"PGC_STOP_AT": stops[m]} if stops and m in stops else {})}
            log = open(self.root / f"serve.{m}.log", "a")
            self.procs[m] = subprocess.Popen([str(a) for a in self.serve(m)], stdout=log, stderr=subprocess.STDOUT, env=env)
            # each start appends to the member's log, so a server listens once its own start says so.
            # The next server starts only then, so an ask it makes at start finds every earlier peer listening
            for _ in range(100):
                if self.procs[m].poll() is not None or "linked at " in logs[m].read_text()[began[m]:]:
                    break
                time.sleep(0.1)

    def stop(self) -> dict:
        codes = {}
        for m, p in self.procs.items():
            if p.poll() is None:
                p.terminate()
            codes[m] = p.wait()
        self.procs = {}
        return codes

    def state(self) -> tuple:
        files = [f for m in self.members for f in stores.files(self.data(m) / m)] + [self.data(m) / "platform" / "intents_and_receipts" for m in self.members]
        return tuple((f.stat().st_size, f.stat().st_mtime_ns) if f.is_file() else None for f in files)

    def quiet(self, until=None) -> None:
        """Wait until every store stays unchanged for QUIET seconds, or `until` holds."""
        began, last, since = time.time(), self.state(), time.time()
        while time.time() - began < LONGEST:
            time.sleep(0.3)
            if until and until():
                return
            now = self.state()
            if now != last:
                last, since = now, time.time()
            elif time.time() - since >= QUIET:
                return
        raise Missed(f"the members never came to rest within {LONGEST:.0f} seconds")

    def runs(self) -> dict:
        """Each run an entry of the trail started, as its outcome, from each member's trail: a relayed
        event, request or reply, or a time event. An interactive request's run answers its asker
        inside the asking run, and no entry starts it, so it is no delivery."""
        out = {}
        for m in self.members:
            log = stores.trail(self.data(m) / m)
            started = {v["event_id"] for e in log if "outcome" not in e for v in e.values() if isinstance(v, dict) and "event_id" in v}
            out[m] = [e["outcome"] for e in log if e.get("event") in started and "outcome" in e]
        return out


def main(argv: list[str]) -> int:
    a, flags = list(argv[1:]), {}
    for f in FLAGS + ("--port",):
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
    decl = json.loads(must([inspect, manifest, "--evidence", evidence, "--token", flags["--token"],
                            "platform::PBRO_ARTIFACT_BY_IDENTITY", f"identity={fed}::FPMF_{fed.upper()}"]))["declaration"]
    members = {m["domain"]: snapshot_store.where(snaps, m["seal"]) for m in decl["members"]}
    cases = [c for c in spec["cases"] if "link" in c.get("transports", [])]
    failed = blocked = setup_errors = 0
    for n, case in enumerate(cases, 1):
        root = work / str(n)
        shutil.rmtree(root, ignore_errors=True)
        for m in members:
            (root / m / "platform" / "secrets").mkdir(parents=True)
            secret = Path(flags["--secrets"]) / f"{m}.secret"
            if secret.is_file():
                shutil.copy(secret, root / m / "platform" / "secrets")
        pair = Pair(members, root, bin_, manifest, evidence, fuel, int(flags.get("--port", "7970")))
        mailbox = root / "mailbox.json"
        mailbox.write_text(json.dumps(case.get("mailbox", {"inbox": []})))
        secrets_file = root / "web_mail_client" / "web_mail_client" / "mailbox.secrets"
        stand_in = subprocess.Popen([str(bin_ / "stand-in"), str(mailbox), "--secrets", str(secrets_file)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        kept: dict[str, str] = {}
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
            for m in sorted(members):
                must([bin_ / "activate", members[m], "--data", pair.data(m)])
            pair.place(snaps, json.loads((manifest / "root.json").read_text())["name"])
            started = True
            for k, step in enumerate(case["steps"], 1):
                try:
                    play(step, pair, kept)
                except Missed as e:
                    raise Missed(f"step {k}: {e}")
                finally:
                    pair.stop()
            print(f"ok    {case['name']}  (over the link)")
        except Missed as e:
            if not started:
                blocked += 1
                setup_errors += 1
                print(f"BLOCK {case['name']}\n      setup failed: {e}")
            elif case.get("open"):
                blocked += 1
                print(f"open  {case['name']}  (over the link)\n      {e}\n      open because {case['open']}")
            else:
                failed += 1
                print(f"FAIL  {case['name']}  (over the link)\n      {e}")
        finally:
            pair.stop()
            stand_in.kill()
    print(f"\nfederation link: {len(cases) - blocked} cases, {failed} failed, {blocked} blocked")
    return 1 if failed or setup_errors else 0


def play(step: dict, pair: Pair, kept: dict) -> None:
    value = lambda v: kept[v[1:]] if isinstance(v, str) and v.startswith("@") else v if isinstance(v, str) else json.dumps(v)
    if "run" in step:
        domain = step["domain"]
        env = {"PGC_STOP_AT": f"{step['stop']}@{step['run']}"} if step.get("stop") else None
        role = ["--role", step["role"]] if step.get("role") else []
        done = call([pair.bin / "run", pair.members[domain], step["run"], *(["--signed-in", step["signed_in"]] if step.get("signed_in") else ["--caller", step["caller"]]), *role, "--data", pair.data(domain), "--evidence", pair.evidence,
                     "--fuel", pair.fuel, "--federation", pair.manifest, *[f"{k}={value(v)}" for k, v in step.get("request", {}).items()]], env)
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
        if step.get("as"):
            kept[step["as"]] = response.get("id") or ""
    elif "assign" in step or "revoke" in step:
        # the owner changes a holding in the member's own data folder, as `roles` does
        verb = "assign" if "assign" in step else "revoke"
        if step.get("refused") is None:
            seat(pair.bin, pair.members[step["domain"]], step["domain"], pair.data(step["domain"]), pair.evidence, step["by"])
        done = call([pair.bin / "roles", verb, pair.members[step["domain"]], "--data", pair.data(step["domain"]), "--evidence", pair.evidence,
                     "--by", step["by"], step["principal"], step[verb]])
        said = (done.stdout + done.stderr).strip()
        if step.get("refused") is not None:
            if done.returncode == 0 or step["refused"] not in said:
                raise Missed(f"{verb} {step[verb]} should be refused with {step['refused']!r}, and gave: {said}")
        elif done.returncode != 0:
            raise Missed(f"{verb} {step[verb]} exited {done.returncode}: {said}")
    elif "settle" in step or ("deliver" in step and not step.get("stop")):
        before = pair.runs()
        pair.start()
        pair.quiet()
        got = sorted(o for m, done in pair.runs().items() for o in done[len(before[m]):])
        want = sorted(d["outcome"] for d in step.get("expect", []))
        if got != want:
            raise Missed(f"the link gave runs ending {got}, and the case expects {want}")
    elif "deliver" in step:
        domain, point = step["deliver"], step["stop"]
        pair.start({domain: point})
        proc = pair.procs[domain]
        pair.quiet(until=lambda: proc.poll() is not None)
        if proc.poll() != STOPPED:
            raise Missed(f"{domain}'s server should stop at {point}, and {'kept running' if proc.poll() is None else f'exited {proc.poll()}'}")
    elif "again" in step:
        domain = step["again"]
        log = stores.trail(pair.data(domain) / domain)
        ids = [e[k]["event_id"] for e in log for k in ("relayed_request", "relayed_reply", "relayed_event") if k in e]
        if not ids:
            raise Missed(f"{domain}'s trail holds no relayed entry to deliver again")
        out = must([pair.bin / "deliver", pair.members[domain], domain, "--data", pair.data(domain), "--evidence", pair.evidence, "--fuel", pair.fuel,
                    "--again", ids[-1], "--federation", pair.manifest])
        if not out.startswith("dropped 1 "):
            raise Missed(f"a second delivery of {ids[-1]} gave: {out.strip()}")
    elif "post" in step:
        pair.start()
        to, sender = step["post"], step["from"]
        known = sender in pair.members and step.get("key") != "wrong"
        own = pair.links(sender) / f"{sender}.key" if known else pair.root / "stranger" / f"{sender}.key"
        done = call([pair.bin / "send-link", f"127.0.0.1:{pair.ports[to]}", to, "--trust-key", pair.links(to) / f"{to}.pub", "--as", own, json.dumps(step["item"], ensure_ascii=False)])
        answer = (done.stdout + done.stderr).strip()
        if step["expect"] not in answer:
            raise Missed(f"posting to {to} as {sender} gave {answer!r}, and the case expects {step['expect']!r}")
    elif "check" in step:
        c = step["check"]
        if "stage" in c:
            records = stores.records(pair.data(c["domain"]) / c["domain"])
            ids = [value(c["id"])] if c.get("id") else sorted(records.get(c["type"], {}))
            for i in ids:
                stage = records.get(c["type"], {}).get(i, {}).get("stage")
                if stage != c["stage"]:
                    raise Missed(f"{c['type']} {i} stands at {stage}, and the case expects {c['stage']}")
        logs = [pair.data(m) / "platform" / "intents_and_receipts" for m in pair.members]
        if "sends" in c:
            sends = sum(1 for f in logs if f.is_file() for line in f.read_text().splitlines() if json.loads(line).get("record") == "intent")
            if sends != c["sends"]:
                raise Missed(f"the mail door began {sends} sends, and the case expects {c['sends']}")
        if "requests" in c:
            log = stores.trail(pair.data(c["requests"]["domain"]) / c["requests"]["domain"])
            made = sum(len(e["requested"]) for e in log if "requested" in e)
            if made != c["requests"]["count"]:
                raise Missed(f"{c['requests']['domain']}'s trail holds {made} requests, and the case expects {c['requests']['count']}")
        if "log_holds_no" in c:
            text = "".join(f.read_text() for f in logs if f.is_file())
            held = [v for v in c["log_holds_no"] if v in text]
            if held:
                raise Missed(f"the intents and receipts log holds {held}")
    else:
        raise Missed(f"the step names no action the link runner knows: {sorted(step)}")


if __name__ == "__main__":
    sys.exit(main(sys.argv))

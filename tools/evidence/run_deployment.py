"""Play a federation's story over each deployment file, and check that every one leaves the same records.

    python3 -I tools/evidence/run_deployment.py <scenario> <deployment file>... --store <snapshots>
        --work <dir> --workspace <dir> --secrets <dir> --same-as <data folder> [--port <first port>]

- **Only the deployment file changes.** The runner copies each file into its work folder and changes
  only where things sit: the store, a data folder and an evidence folder per node, and the ports. The nodes, their
  roles and their members stay as the file gives them.
- **Each node starts with the one command,** `serve --deployment <file> --node <name>`. When members run on several
  nodes, the runner starts each node once to make its member keys, checks that it refuses to run
  without the others, and copies the public keys across, as an operator does.
- **People play the story through the pages.** Each person signs in on the node that runs the member, by the
  link the node mails them, and sends the request as a browser does. The owner assigns the roles first, with `roles`.
- **Each step waits for what crosses.** The step's outcome comes from the execution record the page names. The deliveries come from
  the nodes' own logs, and the runner compares them with the step's `then`.
- **The records decide.** At the end the runner stops the nodes and reads each member's records. They
  must equal those in `--same-as`, the data folder the story left when one process ran every member.

The runner plays the deployments side by side. It prints one line per deployment, and exits 1 when one fails. Uses only the
Python standard library.
"""

from __future__ import annotations

import http.client
import json
import re
import shutil
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urlencode

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "lib"))
import store as snapshot_store  # noqa: E402
import stores  # noqa: E402
from seat import seat  # noqa: E402

FLAGS = ("--store", "--work", "--workspace", "--secrets", "--same-as")
LONGEST = 30.0
DELIVERED = re.compile(r"^delivered to (\w+)::DBWF_(\w+): (\w+) ", re.M)


class Missed(Exception):
    """A node or a step gave something other than what the story expects."""


def until(ready, what: str):
    began = time.time()
    while time.time() - began < LONGEST:
        got = ready()
        if got:
            return got
        time.sleep(0.05)
    raise Missed(f"{what} did not happen within {LONGEST:.0f} seconds")


def pinned(snaps: Path, name: str) -> dict:
    """Each member the manifest of this name lists, and the folder of the release it pins."""
    seal = snaps / snapshot_store.folder(name)
    leaves = (x for m in json.loads((seal / "root.json").read_text())["members"] for part in m["parts"] for x in part["leaves"])
    leaf = next(x for x in leaves if x["type"] == "artifact" and x["name"].split("::")[1].startswith("FPMF_"))
    decl = json.loads(snapshot_store.leaf_file(seal, leaf).read_text())["declaration"]
    return {m["domain"]: snapshot_store.where(snaps, m["seal"]) for m in decl["members"]}


class Running:
    """One deployment, its nodes and the people signed in on them."""

    def __init__(self, given: Path, work: Path, flags: dict, port: int):
        self.root, self.bin = work / given.stem, Path(flags["--workspace"]) / "pgc-ri2-execution" / "target" / "release"
        shutil.rmtree(self.root, ignore_errors=True)
        self.root.mkdir(parents=True)
        self.dep = json.loads(given.read_text())
        self.nodes, self.file = self.dep["nodes"], self.root / "deployment.json"
        self.procs: list = []
        self.sessions: dict = {}
        self.snaps = Path(flags["--store"]).resolve()
        for n, node in self.nodes.items():
            at = self.root / n
            node.update(store=str(self.snaps), data=f"{n}/data", evidence=f"{n}/evidence")
            node["pages"] = {"address": f"127.0.0.1:{port}", "signin_mail": f"{n}/signin.secrets"}
            if "link" in node:
                node["link"] = f"127.0.0.1:{port + 1}"
            port += 2
            (at / "data" / "platform" / "secrets").mkdir(parents=True)
            (at / "evidence").mkdir()
            for m in node["members"]:
                secret = Path(flags["--secrets"]) / f"{m}.secret"
                shutil.copy(secret, at / "data" / "platform" / "secrets")
        self.file.write_text(json.dumps(self.dep, indent=1))
        self.home = {m: n for n, node in self.nodes.items() for m in node["members"]}

    def folder(self, member: str) -> Path:
        return self.root / self.home[member] / "data"

    def start(self, args: list, log: Path) -> subprocess.Popen:
        with open(log, "w") as out:
            p = subprocess.Popen([str(a) for a in args], stdout=out, stderr=subprocess.STDOUT)
        self.procs.append(p)
        return p

    def must(self, args: list) -> None:
        done = subprocess.run([str(a) for a in args], capture_output=True, text=True)
        if done.returncode != 0:
            raise Missed(f"{Path(str(args[0])).name} exited {done.returncode}: {(done.stdout + done.stderr).strip()}")

    def serve(self, node: str) -> list:
        return [self.bin / "serve", "--deployment", self.file, "--node", node]

    def open(self, seals: dict, story: dict) -> None:
        """Give each node its mail, its members' stores and the roles of its people, and start it."""
        for n, node in self.nodes.items():
            at = self.root / n
            boxes = [("signin", at / "signin.secrets")]
            if "web_mail_client" in node["members"]:
                boxes.append(("mail", at / "data" / "web_mail_client" / "mailbox.secrets"))
            for name, secrets in boxes:
                (at / f"{name}.json").write_text('{"inbox": []}')
                self.start([self.bin / "stand-in", at / f"{name}.json", "--secrets", secrets, "--sent", at / f"{name}_sent.json"], at / f"{name}.log")
                until(lambda: secrets.is_file() and secrets.stat().st_size, f"the start of {n}'s mail server")
            for m in node["members"]:
                self.must([self.bin / "activate", seals[m], "--data", at / "data"])
        for s in (s for s in story["steps"] if "assign" in s):
            seat(self.bin, seals[s["domain"]], s["domain"], self.folder(s["domain"]), self.root / self.home[s["domain"]] / "evidence", s["by"])
            self.must([self.bin / "roles", "assign", seals[s["domain"]], "--data", self.folder(s["domain"]), "--evidence", self.root / self.home[s["domain"]] / "evidence",
                       "--by", s["by"], s["principal"], s["assign"]])
        if len(self.nodes) > 1:
            self.keys()
        for n in self.nodes:
            p = self.start(self.serve(n), self.root / f"{n}.log")
            until(lambda: "at http://" in self.log(n) or p.poll() is not None, f"the start of node {n}")
            if p.poll() is not None:
                raise Missed(f"node {n} exited {p.returncode}: {self.log(n).strip()}")

    def keys(self) -> None:
        for n in self.nodes:
            done = subprocess.run([str(a) for a in self.serve(n)], capture_output=True, text=True, timeout=LONGEST)
            if done.returncode == 0 or "lacks the public key" not in done.stdout + done.stderr:
                raise Missed(f"node {n} should refuse to run without the other nodes' keys, and gave: {(done.stdout + done.stderr).strip()}")
        for n in self.nodes:
            for m, home in self.home.items():
                if home != n:
                    shutil.copy(self.folder(m) / "platform" / "links" / f"{m}.pub", self.root / n / "data" / "platform" / "links")

    def log(self, node: str) -> str:
        return (self.root / f"{node}.log").read_text()

    def delivered(self) -> list:
        return [(f"{m}.{w.lower()}", outcome) for n in self.nodes for m, w, outcome in DELIVERED.findall(self.log(n))]

    def http(self, node: str, method: str, target: str, form: dict | None = None, cookie: str = ""):
        host, port = self.nodes[node]["pages"]["address"].split(":")
        conn = http.client.HTTPConnection(host, int(port), timeout=LONGEST)
        conn.request(method, target, urlencode(form) if form else None, {**({"Cookie": cookie} if cookie else {}), "Content-Type": "application/x-www-form-urlencoded"})
        answer = conn.getresponse()
        return answer, answer.read().decode()

    def signed_in(self, node: str, who: str) -> str:
        """The person's session on the node, begun by the link the node mails them."""
        if (node, who) not in self.sessions:
            sent = self.root / node / "signin_sent.json"
            letters = lambda: [x for x in (json.loads(sent.read_text() or "[]") if sent.is_file() else []) if who in x["to"]]
            self.http(node, "POST", "/signin", {"name": who, "next": "/"})
            until(letters, f"the sign-in letter to {who}")
            link = next(w for w in letters()[-1]["text"].split() if w.startswith("http://"))
            answer, _ = self.http(node, "GET", "/" + link.split("/", 3)[3])
            self.sessions[node, who] = (answer.getheader("Set-Cookie") or "").split(";")[0]
        return self.sessions[node, who]

    def play(self, story: dict) -> int:
        kept: dict[str, str] = {}
        steps = [s for s in story["steps"] if "assign" not in s]
        for k, s in enumerate(steps, 1):
            m, op, who = s["domain"], s["operation"], s.get("signed_in") or s["caller"]
            before, crossed = len(stores.trail(self.folder(m) / m)), self.delivered()
            given = {f"in.{f}": kept[v[1:]] if isinstance(v, str) and v.startswith("@") else v if isinstance(v, str) else json.dumps(v) for f, v in s["request"].items()}
            cookie = self.signed_in(self.home[m], who)
            answer, page = self.http(self.home[m], "POST", "/op", {"operation": op, **({"as": s["role"]} if s.get("role") else {}), **given}, cookie)
            text = " ".join(re.sub(r"<[^>]*>", " ", page).split())
            named = re.search(r"Execution record ([0-9a-f]{64})", text)
            record = json.loads((self.root / self.home[m] / "evidence" / f"{named[1]}.json").read_text()) if named else {}
            outcome = record["determinative"]["resulting_state"].split(":")[1] if record else None
            if outcome != s["expect"]:
                raise Missed(f"request {k}, {op}, gave {outcome}, and the story expects {s['expect']}: {answer.status} {text[-300:]}")
            if record["observational"]["node"] != self.home[m]:
                raise Missed(f"request {k}, {op}, ran on node {self.home[m]}, and its record names {record['observational']['node']}")
            if s.get("as"):
                ran = [e for e in stores.trail(self.folder(m) / m)[before:] if e.get("operation") == op]
                kept[s["as"]] = next(c["id"] for c in ran[0]["changed"] if c["change"] == "created")
            want = sorted((t["operation"], t["outcome"]) for t in s["then"])
            try:
                until(lambda: len(self.delivered()) >= len(crossed) + len(want), "what crosses")
            except Missed:
                pass
            got = self.delivered()
            for d in crossed:
                got.remove(d)
            if sorted(got) != want:
                raise Missed(f"after request {k}, {op}, the nodes delivered {sorted(got)}, and the story expects {want}")
        return len(steps)

    def close(self) -> None:
        for p in self.procs:
            if p.poll() is None:
                p.terminate()
        for p in self.procs:
            p.wait()
        self.procs = []


def main(argv: list[str]) -> int:
    a, flags = list(argv[1:]), {}
    for f in FLAGS + ("--port",):
        if f in a:
            i = a.index(f)
            flags[f] = a[i + 1]
            del a[i:i + 2]
    if len(a) < 2 or not set(FLAGS) <= set(flags):
        print(__doc__)
        return 2
    story, files = json.loads(Path(a[0]).read_text()), [Path(f) for f in a[1:]]
    snaps, same, first = Path(flags["--store"]), Path(flags["--same-as"]), int(flags.get("--port", "7940"))

    def one(i: int) -> tuple[bool, str]:
        run = Running(files[i], Path(flags["--work"]).resolve(), flags, first + 10 * i)
        where = "; ".join(f"{n} runs {', '.join(node['members'])}" for n, node in run.nodes.items())
        try:
            run.open(pinned(snaps, run.dep["manifest"]), story)
            n = run.play(story)
            run.close()
            if not all(stores.files(same / m) for m in run.home):
                raise Missed(f"{same} holds no store of every member")
            held = 0
            for m in sorted(run.home):
                got, want = stores.records(run.folder(m) / m), stores.records(same / m)
                held += sum(map(len, got.values()))
                if got != want:
                    raise Missed(f"{m}'s records differ from those one process left, in {[t for t in sorted({*got, *want}) if got.get(t) != want.get(t)]}")
            return True, f"ok    {run.dep['deployment']}: {n} requests through the pages, and the {held} records are the same  ({where})"
        except (Missed, OSError, KeyError, StopIteration, subprocess.TimeoutExpired) as e:
            return False, f"FAIL  {run.dep['deployment']}  ({where})\n      {type(e).__name__}: {e}"
        finally:
            run.close()

    with ThreadPoolExecutor(len(files)) as pool:
        done = list(pool.map(one, range(len(files))))
    print("\n".join(line for _, line in done))
    print(f"\n{len(done)} deployments, {sum(not ok for ok, _ in done)} failed")
    return 0 if all(ok for ok, _ in done) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))

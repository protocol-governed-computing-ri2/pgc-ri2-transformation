"""Break each promise the platform makes about its roles, and check that the next start refuses it.

    python3 -I tools/tests/promise_cases.py <execution bin> <member's snapshot> <manifest that pins it> --data <dir>

The environment profile promises what each role does with the signing key, with evidence and with
connections (platform ledger B-4 and B-7). The runtime checks each promise when a process starts. The
tool gives the member a scratch store, runs two requests, and starts the runtime again: once with
every promise kept, then once for each breach:

| Breach | Promise |
|---|---|
| a signing key beside the public key the worker trusts | the worker role never reads the signing key |
| an evidence record changed, and one removed | the worker role adds evidence, and never changes or removes it |
| a member on a link that listens beyond this machine | only the boundary role accepts connections from outside |
| a peer on another node, over the link that carries no encryption | roles on different nodes talk only over an encrypted link |

Two more cases hold beside them: a node refuses a snapshot another operator signed, and the server
listens on this machine alone. `--data` names the data folder beside the store, whose member secret
and trusted key the scratch store copies. It prints one line per case and `<n> cases, <m> failed`.
Uses only the Python standard library.
"""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def main(argv: list[str]) -> int:
    if len(argv) != 6 or argv[4] != "--data":
        print(__doc__)
        return 2
    bin_, snap, manifest, beside = Path(argv[1]).resolve(), Path(argv[2]).resolve(), Path(argv[3]).resolve(), Path(argv[5]).resolve()
    root = json.loads((snap / "root.json").read_bytes())
    domain, platform = root["name"].split(".")[0], root["name"].split("@")[1].split(".")[0]
    results: list[tuple[str, bool, str]] = []
    with tempfile.TemporaryDirectory() as tmp:
        t = Path(tmp)
        data, evidence, trusted = t / "data", t / "evidence", t / "keys" / f"{platform}.pub"
        (data / "platform" / "secrets").mkdir(parents=True)
        trusted.parent.mkdir()
        shutil.copyfile(beside / "platform" / "secrets" / f"{domain}.secret", data / "platform" / "secrets" / f"{domain}.secret")
        shutil.copyfile(beside / "keys" / f"{platform}.pub", trusted)

        def call(tool: str, *args) -> tuple[int, str]:
            try:
                done = subprocess.run([str(bin_ / tool), *map(str, args), "--trust", str(trusted)], capture_output=True, text=True, timeout=30)
            except subprocess.TimeoutExpired:
                return 0, f"{tool} started, and nothing refused it"
            return done.returncode, done.stdout + done.stderr

        def request() -> tuple[int, str]:
            return call("run", snap, "contacts.list", "--caller", "nobody", "--data", data, "--evidence", evidence, "--fuel", 1000000)

        def server(*more) -> tuple[int, str]:
            return call("serve", snap, "--data", data, "--evidence", evidence, "--fuel", 1000000, "--port", 0, *more)

        def refused(name: str, says: str, got: tuple[int, str]) -> None:
            code, said = got
            results.append((name, code != 0 and "refused: " in said and says in said, said.strip()[-300:]))

        code, said = call("activate", snap, "--data", data)
        first, second = request(), request()
        records = sorted(evidence.glob("*.json"), key=lambda f: "previous" in json.loads(f.read_bytes())["observational"])
        ok = code == 0 and first[0] == 0 and second[0] == 0 and len(records) == 2 and request()[0] == 0
        results.append(("a start with every promise kept runs", ok, (said + first[1] + second[1])[-300:]))

        key = trusted.with_suffix(".key")
        key.write_text("0" * 64 + "\n")
        refused("a signing key beside the key the worker trusts stops the start", "worker_role_never_reads_signing_key", request())
        key.unlink()

        promise = "worker_role_adds_evidence_and_never_changes_or_removes_it"
        old = records[0]
        whole = old.read_bytes()
        old.write_bytes(whole.replace(b'"node":"local"', b'"node":"other"', 1))
        got = request()
        refused("a changed evidence record stops the start", promise, got if "was changed" in got[1] else (0, got[1]))
        old.unlink()
        got = request()
        refused("a removed evidence record stops the start", promise, got if "is missing" in got[1] else (0, got[1]))
        old.write_bytes(whole)

        links = data / "platform" / "links"
        links.mkdir()
        (links / "web_mail_client.key").write_text("1" * 64)
        link = ("--federation", manifest, "--peers")
        refused("a member on a link that listens beyond this machine stops the start", "only_boundary_role_accepts_connections_from_outside",
                server(*link, "web_mail_client=9", "--listen", "0.0.0.0"))
        refused("a peer on another node, over a link with no encryption, stops the start", "roles_on_different_nodes_talk_only_over_encrypted_link",
                server(*link, "web_mail_client=192.0.2.1:9"))
        refused("a server that would listen beyond this machine stops the start", "its pages carry no encryption", server("--listen", "0.0.0.0"))

        results.append(("the same store starts again once each breach is gone", request()[0] == 0, request()[1][-300:]))
        trusted.write_text("58" + "66" * 31 + "\n")
        refused("a node that trusts another operator refuses the snapshot", "the verifier trusts", request())

    failed = 0
    for name, ok, detail in results:
        print(f"{'ok    ' if ok else 'FAILED'} {name}")
        if not ok:
            failed += 1
            print(f"       {detail}")
    print(f"\n{len(results)} cases, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

"""Test who may read a sealed snapshot through the inspector (SM-13, AI-18, IN-16).

Run: python3 -I tools/tests/inspector_cases.py <inspect> <snapshot-dir> <registry>

The snapshot must declare one platform actor, `operator`, identified by the operator token, and its
profile must give that actor alone standing, as local_unsigned does. The tool works in a temporary folder: it writes an
operator token, asks the snapshot's reads with and without it, serves the web page once, and checks
every read record against the shape the registry defines (`tools/evidence/check_records.py`). Each
case prints `ok` or `FAIL` with its name. The tool exits 1 when any case fails.

Uses only the Python standard library.
"""
from __future__ import annotations

import json
import os
import socket
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
SELF = "platform::PBRO_SNAPSHOT_SELF"
OPERATOR = "platform::PBAC_OPERATOR"
ABOUT = "platform::PBRO_DETERMINATIONS_ABOUT"


def run(cmd: list) -> subprocess.CompletedProcess:
    return subprocess.run([str(c) for c in cmd], capture_output=True, text=True)


def records(ev: Path) -> list[dict]:
    return [json.loads(p.read_bytes())["determinative"] for p in sorted(ev.glob("*.json"))]


def reads(ev: Path) -> list[dict]:
    return [d for d in records(ev) if d.get("record_type") == "read"]


def asked(ev: Path, cmd: list) -> tuple[subprocess.CompletedProcess, list[dict]]:
    """Run one read, and give the read records it added."""
    before = set(ev.glob("*.json")) if ev.exists() else set()
    done = run(cmd)
    added = sorted(set(ev.glob("*.json")) - before)
    return done, [json.loads(p.read_bytes())["determinative"] for p in added]


def free_port() -> int:
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def get(url: str, cookie: str | None = None) -> tuple[int, str, str]:
    req = urllib.request.Request(url, headers={"Cookie": cookie} if cookie else {})
    try:
        with urllib.request.urlopen(req, timeout=5) as r:
            return r.status, r.headers.get("Set-Cookie", ""), r.read().decode()
    except urllib.error.HTTPError as e:
        return e.code, e.headers.get("Set-Cookie", ""), e.read().decode()


def main(argv: list[str]) -> int:
    if len(argv) != 4:
        print(__doc__)
        return 2
    inspect, snap, registry = Path(argv[1]), Path(argv[2]), Path(argv[3]).resolve()
    results: list[tuple[str, bool, str]] = []
    with tempfile.TemporaryDirectory() as tmp:
        t = Path(tmp)
        ev, token = t / "evidence", t / "operator.token"
        made = run([inspect, "--new-token", token])
        results.append(("the inspector writes an operator token only its owner can read",
                        made.returncode == 0 and token.stat().st_mode & 0o077 == 0, made.stdout + made.stderr))
        again = run([inspect, "--new-token", token])
        results.append(("the inspector never replaces a token", again.returncode != 0, again.stdout))

        # AI-18: reaching the inspector gives no standing
        bare, r = asked(ev, [inspect, snap, "--evidence", ev, SELF])
        ok = bare.returncode != 0 and "has no standing" in bare.stdout and len(r) == 1 \
            and r[0]["consequence"] == "refused_closure_failure" and r[0]["principal"] == "unidentified" and r[0]["standing_ref"] == "none"
        results.append(("inspector: a read without the operator token is refused", ok, bare.stdout))

        claimed, r = asked(ev, [inspect, snap, "--evidence", ev, "--as", "operator", SELF])
        ok = claimed.returncode != 0 and "counts for nothing" in claimed.stdout and len(r) == 1 and r[0]["principal"] == "unidentified"
        results.append(("a reader that only claims to be the operator is refused", ok, claimed.stdout))

        loose = t / "loose.token"
        loose.write_text(token.read_text())
        loose.chmod(0o644)
        open_token, r = asked(ev, [inspect, snap, "--evidence", ev, "--token", loose, SELF])
        ok = open_token.returncode != 0 and "other accounts can read it" in open_token.stdout and len(r) == 1
        results.append(("a token other accounts can read identifies no one", ok, open_token.stdout))

        answered, r = asked(ev, [inspect, snap, "--evidence", ev, "--token", token, SELF])
        last = r[0] if len(r) == 1 else {}
        ok = answered.returncode == 0 and '"snapshot"' in answered.stdout and last.get("consequence") == "admitted" \
            and last.get("principal") == OPERATOR and last.get("standing_ref", "").endswith("#read_surface.readers")
        results.append(("the operator's token reads, and the read names the declared actor and its standing", ok, answered.stdout[-200:]))

        bad_input, r = asked(ev, [inspect, snap, "--evidence", ev, "--token", token, ABOUT])
        ok = bad_input.returncode != 0 and len(r) == 1 and r[0]["consequence"] == "refused_by_rule"
        results.append(("a read the inspector cannot answer is a refusal under its rule", ok, bad_input.stdout))

        # IN-16: every read and every refusal leaves a record
        n = len(reads(ev))
        results.append(("inspector: every read and every refusal writes a record", n == 5, f"{n} read records for 5 reads"))

        first = run([inspect, snap, "--evidence", ev, "--token", token, ABOUT, f"identity={json.loads(answered.stdout)['claimed_profile']}"]).stdout
        second = run([inspect, snap, "--evidence", ev, "--token", token, ABOUT, f"identity={json.loads(answered.stdout)['claimed_profile']}"]).stdout
        results.append(("a read record never changes the answer about what was determined", bool(first) and first == second, first[-200:]))

        shape = run([sys.executable, "-I", HERE.parent / "evidence" / "check_records.py", registry, *sorted(ev.glob("*.json"))])
        results.append(("every read record fits the shape", shape.returncode == 0 and " 0 misses" in shape.stdout, shape.stdout[-300:]))

        # AI-18 at the web page: 127.0.0.1 is reachable from every local process
        refused = run([inspect, snap, "--evidence", ev, "--serve", "--port", str(free_port())])
        results.append(("the page will not start without the operator token", refused.returncode != 0 and "--token" in refused.stdout, refused.stdout))
        port = free_port()
        server = subprocess.Popen([str(inspect), str(snap), "--evidence", str(ev), "--token", str(token), "--serve", "--port", str(port)],
                                  stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        try:
            base = f"http://127.0.0.1:{port}"
            for _ in range(50):
                try:
                    socket.create_connection(("127.0.0.1", port), timeout=0.2).close()
                    break
                except OSError:
                    time.sleep(0.1)
            secret = token.read_text().strip()
            no, _, body = get(f"{base}/")
            results.append(("the page refuses a local reader without the token", no == 403 and "has no standing" in body, f"{no}"))
            raw, _, _ = get(f"{base}/read/{SELF}")
            results.append(("the page's raw reads refuse a reader without the token", raw == 403, f"{raw}"))
            yes, cookie, _ = get(f"{base}/?token={secret}")
            results.append(("the page serves the token once, and keeps it in a cookie", yes == 200 and "ri2_token=" in cookie and "HttpOnly" in cookie, f"{yes} {cookie}"))
            kept, _, _ = get(f"{base}/kinds", cookie=cookie.split(";")[0])
            results.append(("the cookie reads the next page", kept == 200, f"{kept}"))
            wrong, _, _ = get(f"{base}/", cookie="ri2_token=" + "0" * 64)
            results.append(("a wrong token reads nothing", wrong == 403, f"{wrong}"))
        finally:
            server.terminate()
            server.wait(timeout=5)

    failed = 0
    for name, ok, detail in results:
        print(f"{'ok  ' if ok else 'FAIL'}  {name}")
        if not ok:
            failed += 1
            print("      " + detail.strip().replace("\n", "\n      ")[-600:])
    print(f"{len(results)} cases, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

"""The command `pgc-ri2`: seal RI-2 again on this machine and compare the identities, or run the demo.

It reads the six installed packages and copies what construction reads into a workspace folder. It makes the operator key,
the operator token and each domain's secret there. It uses only the Python standard library.
"""
from __future__ import annotations

import argparse
import json
import os
import secrets
import shlex
import shutil
import subprocess
import sys
import tempfile
import time
from importlib.metadata import distribution, version
from pathlib import Path

PLATFORM = "signed_federated"
MEMBERS = ("web_contacts", "web_mail_client", "web_wallet", "web_shop")
LANES = ("POLICY", "BEHAVIOR", "BINDING")
# every seal after the genesis, in order: the folder under pgc-ri2-conformance, then its proposals
SEALS = [(folder, [f"{release.upper()}_{lane}" for lane in LANES]) for folder, release in (
    ("earlier/web_contacts", "web_contacts_0"), ("web_contacts", "web_contacts_1"), ("web_mail_client", "web_mail_client_0"),
    ("web_wallet", "web_wallet_0"), ("web_shop", "web_shop_0"), ("web_fun", "web_fun_0"))]
SEALS += [("earlier/web", ["WEB"]), ("web", ["WEB"])]


class Refused(Exception):
    pass


def package(part: str) -> Path:
    """The folder where pip put one of the six packages."""
    return Path(distribution(f"pgc-ri2-{part}").locate_file(f"pgc_ri2_{part}")).resolve()


def program(part: str, name: str) -> str:
    return str(package(part) / "bin" / name)


def call(argv: list, cwd: Path) -> str:
    r = subprocess.run([str(a) for a in argv], cwd=cwd, capture_output=True, text=True)
    if r.returncode != 0:
        raise Refused(f"{Path(argv[0]).name} refused in {cwd}:\n{(r.stdout + r.stderr).strip()}")
    return r.stdout


def lay_out(w: Path) -> None:
    """Copy what construction reads, so nothing writes into the installed packages."""
    for part in ("platforms", "conformance"):
        shutil.copytree(package(part), w / f"pgc-ri2-{part}", ignore=shutil.ignore_patterns("components", "__pycache__"))
        shutil.copytree(package(part) / "components", w / "component_cache", dirs_exist_ok=True)


def seal(w: Path) -> None:
    construct = program("construction", "construct")
    store = ["--seal", w / "snapshots", "--evidence", w / "evidence", "--components", w / "component_cache"]
    for folder in ("snapshots", "evidence"):
        (w / folder).mkdir()
    platform = w / "pgc-ri2-platforms" / "platforms" / PLATFORM
    call([construct, "--operator-key", w, PLATFORM], platform)
    call([construct, f"construction_proposals/GENESIS_{PLATFORM.upper()}.yaml", *store], platform)
    for folder, proposals in SEALS:
        for p in proposals:
            call([construct, f"construction_proposals/{p}.yaml", "--snapshots", w / "snapshots", *store],
                 w / "pgc-ri2-conformance" / folder)


def compare(w: Path) -> bool:
    """Print each identity sealed here beside the published one. True only if both lists are the same."""
    listed = (w / "pgc-ri2-conformance/web_contacts/verification/IDENTITIES.txt").read_text().splitlines()
    published = dict(line.split() for line in listed if line)
    sealed = {e["name"]: e["identity"] for e in json.loads((w / "snapshots/names.json").read_text())}
    same = 0
    for name in sorted(published.keys() | sealed.keys()):
        ours, theirs = sealed.get(name), published.get(name)
        same += ours == theirs
        print(f"{'same  ' if ours == theirs else 'DIFFER'}  {ours or 'not sealed':64}  {name}")
        if ours != theirs:
            print(f"        {theirs or 'not published':64}  published")
    print(f"{same} of {len(published)} published identities are the same")
    return bool(published) and sealed == published


def verify(keep: str | None) -> int:
    with tempfile.TemporaryDirectory(prefix="pgc-ri2-") as scratch:
        w = Path(scratch).resolve() / "ri2"
        if keep:
            w = Path(keep).expanduser().resolve()
            if w.exists():
                raise Refused(f"{w} exists. Name a new folder")
        print("sealing RI-2 with a new operator key")
        start = time.monotonic()
        lay_out(w)
        seal(w)
        good = compare(w)
        print(f"sealed in {time.monotonic() - start:.0f} seconds" + (f". The snapshots are in {w / 'snapshots'}" if keep else ""))
    return 0 if good else 1


def make_secrets(w: Path) -> None:
    folder = w / "data" / "platform" / "secrets"
    folder.mkdir(parents=True)
    for m in MEMBERS:
        fd = os.open(folder / f"{m}.secret", os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        with os.fdopen(fd, "w") as f:
            f.write(secrets.token_hex(32))


def play_story(w: Path) -> None:
    """Run the federation's scenario, so the demo starts with people, wallets, stock and orders."""
    seed = w / "data" / "federations" / "web"
    shutil.copytree(w / "data/platform/secrets", seed / "platform/secrets")
    mailbox, mail = w / "data/story_mailbox.json", seed / "web_mail_client/mailbox.secrets"
    mailbox.write_text('{"inbox": []}\n')
    with open(w / "data/story_mail.log", "w") as log:
        door = subprocess.Popen([program("execution", "stand-in"), mailbox, "--secrets", mail], stdout=log, stderr=log)
    try:
        for _ in range(100):
            if mail.exists() and mail.stat().st_size:
                break
            time.sleep(0.1)
        else:
            raise Refused(f"the stand-in mail server did not start; see {w / 'data/story_mail.log'}")
        call([program("execution", "run-federation-scenario"), w / "snapshots/federations/web/releases/1/manifest",
              w / "pgc-ri2-conformance/web/verification/SCENARIO_WEB.json", "--data", seed, "--evidence", w / "evidence",
              "--fuel", "1000000"], w)
    finally:
        door.terminate()
        door.wait()


def demo(home: str, choice: list[str]) -> int:
    w = Path(home).expanduser().resolve() / version("pgc-ri2")
    ready = w / "ready"
    if not ready.exists():
        # an earlier first start stopped part way: its folder holds nothing a person made
        if w.exists():
            shutil.rmtree(w)
        w.mkdir(parents=True, mode=0o700)
        print("first start: sealing RI-2 and playing the story, less than a minute", flush=True)
        lay_out(w)
        seal(w)
        if not compare(w):
            raise Refused("this machine sealed other identities than the published ones")
        make_secrets(w)
        play_story(w)
        guide = w / "pgc-ri2-conformance/testdrive.txt"
        guide.write_text(guide.read_text().replace("testdrive.sh", "pgc-ri2 demo"))
        ready.touch()
    # pip may have moved the programs since the last start, so point at them again each time
    release = w / "pgc-ri2-execution/target/release"
    release.parent.mkdir(parents=True, exist_ok=True)
    release.unlink(missing_ok=True)
    release.symlink_to(package("execution") / "bin")
    tools = w / "tools"
    tools.mkdir(exist_ok=True)
    python = tools / "python3"
    python.write_text(f'#!/bin/sh\nexec {shlex.quote(sys.executable)} "$@"\n')
    python.chmod(0o755)
    script = w / "pgc-ri2-conformance/testdrive.sh"
    sys.stdout.flush()
    os.execve("/bin/bash", ["bash", str(script), *choice], {**os.environ, "PATH": f"{tools}:/usr/bin:/bin"})


def main() -> None:
    p = argparse.ArgumentParser(prog="pgc-ri2", description="RI-2, a reference realization of the Open PGC Standard")
    p.add_argument("--version", action="version", version=f"pgc-ri2 {version('pgc-ri2')}")
    sub = p.add_subparsers(dest="command", required=True)
    v = sub.add_parser("verify", help="seal RI-2 on this machine and compare each identity with the published one")
    v.add_argument("--keep", metavar="FOLDER", help="seal into this new folder and keep it")
    d = sub.add_parser("demo", help="serve the web federation at http://127.0.0.1:7879/")
    start = d.add_mutually_exclusive_group()
    start.add_argument("--fresh", action="store_true", help="restore the story's data")
    start.add_argument("--empty", action="store_true", help="start with nothing")
    d.add_argument("--gmail", action="store_true", help="use a real Gmail mailbox")
    d.add_argument("--home", default="~/.pgc-ri2", metavar="FOLDER", help="where the demo keeps its keys and data (default: %(default)s)")
    a = p.parse_args()
    try:
        if a.command == "verify":
            code = verify(a.keep)
        else:
            code = demo(a.home, [f"--{n}" for n in ("gmail", "fresh", "empty") if getattr(a, n)])
    except Refused as e:
        print(f"pgc-ri2: {e}", file=sys.stderr)
        code = 1
    sys.exit(code)

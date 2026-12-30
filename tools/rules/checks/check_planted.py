"""See that each planted mistake is noticed: one in the rules stops the build, and one in an artifact fails a case on the engine,
or leaves something in the store that the rules do not. A mistake that names a construction rule must be refused under that rule.

    python3 -I check_planted.py <folder of the change request> <file of planted mistakes> --ri2 <RI-2 workspace> --scratch <new folder>

It copies the change request, plants one mistake at a time, and writes only into the scratch folder. A mistake in a rule is planted
with its sentences written again, so that only its meaning can give it away.
"""
import re
import shutil
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path[:0] = [str(here.parent), str(here)]
sys.dont_write_bytecode = True
from catalog import Stop  # noqa: E402
from change_request import ChangeRequest, load  # noqa: E402
from domain import Domain  # noqa: E402
from generate import build  # noqa: E402
from seal_and_run import Refused, genesis, leaves, run, seal  # noqa: E402

sys.path.insert(0, str(here.parents[1] / "tests"))
from plant import refused_under  # noqa: E402

folder, planted = Path(sys.argv[1]).resolve(), load(Path(sys.argv[2]).read_text())
ri2, scratch = (Path(sys.argv[sys.argv.index(o) + 1]).resolve() for o in ("--ri2", "--scratch"))
missed = []


def change(path, x):
    text = path.read_text()
    if text.count(x["from"]) != 1 and not (x.get("every") and x["from"] in text):
        sys.exit(f"this check is out of date: {path.name} holds {text.count(x['from'])} of {x['from']!r}")
    (path.with_stem(x["copy as"]) if "copy as" in x else path).write_text(text.replace(x["from"], x["to"]))


def stop_at(at, says):
    """What the generator says about a change request. It writes the sentences first, unless the sentence is the mistake."""
    try:
        if not says.startswith("its sentences"):
            domain = Domain(ChangeRequest(at))
            for f, text in domain.change.texts(domain).items():
                f.path.write_text(text)
        build(at, ri2, trial=True)
        return "nothing"
    except Stop as e:
        return str(e)


def write(made, into):
    for path, text in made.items():
        (into / path).parent.mkdir(parents=True, exist_ok=True)
        (into / path).write_text(text)


for n, (name, x) in enumerate(planted.get("rules", {}).items()):
    at = scratch / f"rules_{n}" / folder.name
    change_requests = sorted(p for p in folder.parent.iterdir() if re.fullmatch(r".*_\d+", p.name))  # a later change needs the ones before it
    for p in change_requests:
        shutil.copytree(p, at.with_name(p.name))
    change(at / x["in"], x)
    said = stop_at(at, x["says"])
    ok = x["says"] in said
    missed += [] if ok else [name]
    print(f"{'ok  ' if ok else 'MISS'} {name}: {said[:230]}")
made, _ = build(folder, ri2, trial=True)


def notice(n, x):
    """Whether a fault in an artifact is noticed, and what construction or the engine says about it."""
    at = scratch / f"artifact_{n}"
    write(made, at)
    for path in list(at.rglob(f"{x['in']}.yaml")):
        change(path, x)
    store = shutil.copytree(base, scratch / f"sealed_{n}/store")
    try:
        snapshot, _, cases = seal(ri2, [at], scratch / f"sealed_{n}", store)
    except Refused as e:
        if "rule" in x:
            return (True, f"construction refuses it under {x['rule']}") if refused_under(x["rule"], str(e)) else (False, f"construction refuses it, and not under {x['rule']}: {str(e)[:1500]}")
        return True, f"construction refuses it: {next((l.strip() for l in str(e).splitlines() if 'refuse' in l), str(e))[:200]}"
    if "rule" in x:
        return False, f"construction admits it, and {x['rule']} should refuse it"
    failed = [m[1] for l in run(ri2, scratch / f"sealed_{n}", snapshot, cases)[1] if (m := re.match(r"FAIL case (\d+)", l))]
    if failed:
        return True, f"{len(failed)} cases fail, the first is {failed[0]}"
    _, wrong = leaves(ri2, scratch / f"sealed_{n}", snapshot, cases)
    return bool(wrong), f"{len(wrong)} stores differ. The first: {wrong[0]}" if wrong else "nobody noticed"


artifacts = planted.get("artifacts", {})
base = genesis(ri2, scratch / "genesis") if artifacts else None
with ThreadPoolExecutor(8) as pool:
    for name, (ok, said) in zip(artifacts, pool.map(notice, range(len(artifacts)), artifacts.values())):
        missed += [] if ok else [name]
        print(f"{'ok  ' if ok else 'MISS'} {name}: {said}")
count = len(planted.get("rules", {})) + len(artifacts)
print(f"{count - len(missed)} of {count} planted mistakes are noticed")
sys.exit(bool(missed))

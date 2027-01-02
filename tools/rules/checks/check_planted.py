"""See that each planted mistake is noticed: one in the rules stops the build, and one in an artifact fails a case on the engine,
or leaves something in the store that the rules do not. A mistake that names a construction rule must be refused under that rule.

    python3 -I check_planted.py <folder of the change request> <file of planted mistakes> --ri2 <RI-2 workspace> --scratch <new folder>

It copies the change request, plants one mistake at a time, and writes only into the scratch folder. A mistake in a rule is planted
with its sentences written again, so that only its meaning can give it away. An artifact may need another one beside it, which `with`
gives by its path. `in` names an artifact, or gives the path of a component's source. A fault with `once bound` goes into a binding after
its component has passed the check, and `gone` takes the binding away. Under `duties`, a fault makes one workflow fail in a story of cases. Its first case announces the event, and `says` holds what `duties.py` must then
report, counted from that event.
"""
import re
import shutil
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path[:0] = [str(here.parent), str(here)]
sys.dont_write_bytecode = True
from catalog import Stop  # noqa: E402
from change_request import ChangeRequest, load  # noqa: E402
from domain import Domain  # noqa: E402
from generate import build  # noqa: E402
from cases import STAKEHOLDER  # noqa: E402
from seal_and_run import Refused, genesis, leaves, run, seal, tell  # noqa: E402
import duties  # noqa: E402
import stores  # noqa: E402

sys.path.insert(0, str(here.parents[1] / "tests"))
from plant import refused_under  # noqa: E402

folder, planted = Path(sys.argv[1]).resolve(), load(Path(sys.argv[2]).read_text())
ri2, scratch = (Path(sys.argv[sys.argv.index(o) + 1]).resolve() for o in ("--ri2", "--scratch"))
missed = []


def change(path, x):
    if "gone" in x:
        return path.unlink()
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
    print(f"{'ok  ' if ok else 'MISS'} {name}: the generator refuses it: {said[:230]}")
made, player = build(folder, ri2, trial=True)


def faulty(at, x):
    """The domain with a fault in one artifact, in a folder of its own."""
    write({**made, **x.get("with", {})}, at)
    if "in" in x and "once bound" not in x:
        for path in [at / x["in"]] if "/" in x["in"] else list(at.rglob(f"{x['in']}.yaml")):
            change(path, x)
    return at


def notice(n, x):
    """Whether a fault in an artifact is noticed, and what construction or the engine says about it."""
    at = faulty(scratch / f"artifact_{n}", x)
    store = shutil.copytree(base, scratch / f"sealed_{n}/store")
    try:
        snapshot, _, cases = seal(ri2, [at], scratch / f"sealed_{n}", store, (lambda registry: change(next(registry.rglob(f"{x['in']}.yaml")), x)) if "once bound" in x else None)
    except Refused as e:
        if "rule" in x:
            return (True, f"construction refuses it under {x['rule']}") if refused_under(x["rule"], str(e)) else (False, f"construction refuses it, and not under {x['rule']}: {str(e)[:1500]}")
        if "says" in x:
            return x["says"] in str(e), f"its check says: {x['says']}" if x["says"] in str(e) else str(e)[-600:]
        return True, f"construction refuses it: {next((l.strip() for l in str(e).splitlines() if 'refuse' in l), str(e))[:200]}"
    if {"rule", "says"} & x.keys():
        return False, f"construction admits it, and {x.get('rule') or 'the check of the component'} should refuse it"
    failed = [m[1] for l in run(ri2, scratch / f"sealed_{n}", snapshot, cases)[1] if (m := re.match(r"FAIL case (\d+)", l))]
    if failed:
        return True, f"{len(failed)} cases fail, the first is {failed[0]}"
    _, wrong = leaves(ri2, scratch / f"sealed_{n}", snapshot, cases)
    return bool(wrong), f"{len(wrong)} stores differ. The first: {wrong[0]}" if wrong else "nobody noticed"


def owed(n, x):
    """What the domain owes after a story in which one workflow fails."""
    at, writer, domain = scratch / f"duty_{n}", player.x, player.d.name
    snapshot, _, _ = seal(ri2, [faulty(at / "built", x)], at / "sealed", shutil.copytree(base, at / "store"))
    if bad := tell(ri2, snapshot, at / "data", domain, x["says"], player.story(player.played(x["after"]), STAKEHOLDER)):
        return False, bad[0]
    found, first = duties.of(writer, at / "data" / domain), datetime.fromisoformat(stores.trail(at / "data" / domain)[0]["at"])
    return duties.total(found) == x["says"] and all(p.since == first for p in found), duties.total(found)


artifacts, stories = planted.get("artifacts", {}), planted.get("duties", {})
base = genesis(ri2, scratch / "genesis") if artifacts or stories else None
with ThreadPoolExecutor(8) as pool:
    for what, look in ((artifacts, notice), (stories, owed)):
        for name, (ok, said) in zip(what, pool.map(look, range(len(what)), what.values())):
            missed += [] if ok else [name]
            print(f"{'ok  ' if ok else 'MISS'} {name}: {said}")
count = len(planted.get("rules", {})) + len(artifacts) + len(stories)
print(f"{count - len(missed)} of {count} planted mistakes are noticed")
sys.exit(bool(missed))

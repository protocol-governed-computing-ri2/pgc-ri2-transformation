"""Say which duties a running domain still owes.

    python3 -I duties.py <folder of the change request> --ri2 <RI-2 workspace> --data <the domain's folder of data>

A duty names the event that starts it, the act that fulfills it, and the values that it is owed for. The rules tie each of these to a
record and its fields, and the activity trail keeps every event. So the store can answer: for each time that the event was announced,
is the record there?

Each part of a duty is met, owed or over. It is over when the record that the event was about has left the stages at which the
workflows still act. Its time counts from the event, so a retry never moves it. The platform cannot say this by itself: there a
workflow that refuses has ended, and nobody hears of it. This tool only reads, and it ends with 1 while something is owed.
"""
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "lib"))
sys.dont_write_bytecode = True
import stores  # noqa: E402
from catalog import Stop, bare, say, seconds, snake  # noqa: E402

MET, OWED, OVER = "met", "owed", "over"


class Part:
    """One part of a duty: what is owed for one event, and for one value where the duty names values."""
    def __init__(self, name, rule, about, record, value, since, how, workflow):
        self.name, self.rule, self.about, self.record, self.value, self.since, self.how, self.workflow = name, rule, about, record, value, since, how, workflow
        self.due = since + timedelta(seconds=seconds(rule["when"]["time"]))

    def line(self, now):
        who = [say(n, r)[0] for n, r in self.workflow.rules.items() if "may" in r]
        late = f"late since {self.due:%Y-%m-%d %H:%M}, and {self.rule['otherwise']} answers for it" if now > self.due else f"due by {self.due:%Y-%m-%d %H:%M}"
        return f"{self.name}{f', {self.value}' if self.value else ''}, for the {self.about} {self.record}: {self.how} since {self.since:%Y-%m-%d %H:%M} UTC, {late}. {' '.join(who)}".rstrip()


def parts(x, store, trail):
    """Each part of each duty of a domain, in the order of its events."""
    d = x.d
    for n, f, rule in d.duties:
        event, done = d.events[f["event"]], d.carriers[n]
        made = next(iter(done.values())).made
        fields, lasts, about = d.records[made][0]["fields"], d.lasts(n, f), event.made
        points, named = snake(d.pointing(made, about)), next((snake(k) for k, y in fields.items() if bare(y["is"]) == f.get("for each")), None)
        at = lambda one: store["envelopes"].get(snake(about), {}).get(one, {}).get("state")
        identity = f"{x.id('DBWF', event.op)}#EV/{snake(f['event'])}"
        for told in (y for entry in trail for y in entry.get("announced", []) if y["event"] == identity):
            one = told["carries"][0]["record"]
            there = [r for r in store["records"].get(snake(made), {}).values() if r.get(points) == one]
            for v, w in done.items():
                how = MET if any(v is None or r[named] == v for r in there) else OVER if lasts is not None and at(one) not in [snake(s) for s in lasts] else OWED
                yield Part(n, rule, about, one, v, datetime.fromisoformat(told["occurred_at"]), how, w)


def of(x, folder):
    """Each part of each duty, by what a domain's folder holds."""
    return list(parts(x, stores.read(folder) or {"records": {}, "envelopes": {}}, stores.trail(folder)))


def total(found):
    return ", ".join(f"{sum(p.how == how for p in found)} {how}" for how in (MET, OWED, OVER))


if __name__ == "__main__":
    from generate import read
    args, options = sys.argv[1:], {}
    while len(args) > 1 and args[-2].startswith("--"):
        options[args[-2]], args = args[-1], args[:-2]
    if len(args) != 1 or options.keys() != {"--ri2", "--data"}:
        sys.exit(__doc__)
    try:
        found = of(read(args[0], options["--ri2"]), Path(options["--data"]))
    except Stop as e:
        sys.exit(f"stopped at {e}")
    for p in found:
        if p.how == OWED:
            print(p.line(datetime.now(timezone.utc)))
    print(total(found))
    sys.exit(any(p.how == OWED for p in found))

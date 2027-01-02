"""Check that every record a domain's store keeps carries its record envelope (`pgc-ri2-execution/ARCHITECTURE.md` §4),
and every event its trails announce carries the envelope the platform declares (`pgc-ri2-execution/ARCHITECTURE.md` §6).

    python3 -I tools/evidence/check_envelopes.py <domain folder> <namespace> <snapshot identity>[,<another>] <evidence store .yaml>

The runtime keeps each record's fields in `records` and its envelope beside them in `envelopes`, by
the same type and identifier. The check holds when:

- every record has an envelope, and every envelope has its record;
- each envelope holds `revision`, a whole number from 1; `state`, a word; `written_by`, with the
  `workflow`, a workflow of the namespace, and the `run`, the run's identity; and `snapshot`;
- each envelope names a snapshot given: the ones that the runs of the store executed under;
- no record holds an envelope field among its own fields;
- each event an entry of a trail announces, the domain's own or a subdomain's, holds exactly the fields the evidence store policy declares in
  `event_envelope`, and its `carries`. Each field fits its definition. The event and its workflow
  belong to the namespace, and it names a snapshot given;
- a command's event names the entry's request as its cause, and its run as its correlation;
- an event whose run an event started names that event, the entry's `event`, as its cause, and keeps
  its initiating actor and its correlation;
- an event whose run another member's request started names that request as its cause and its
  correlation, and the member as its actor. After a reply, it names the reply as its cause, and keeps the
  actor and the correlation of the run that asked;
- an event whose run a deadline started names the time event, the entry's `event`, as its cause and
  its correlation, and `scheduler` as its actor;
- each time event the scheduler raised sits in an entry of its own, with its `at`. Its identity is the
  digest of its record type, of the namespace, its record, state, entry time and seconds;
- no two events share an `event_id`;
- the listener's part (`3g` §7) names only events, requests and replies the log holds and workflows of the
  namespace, each delivery's outcome is one the listener writes, and each cursor stands within a trail.

It prints one line per problem and `<n> records, <e> events, <m> problems` and how many runs another member started, and exits 1 when any problem shows.
Uses only the Python standard library.
"""

from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent.parent / role) for role in ("lanes", "lib")]
import check_lanes  # noqa: E402
import stores  # noqa: E402

DIGEST = re.compile(r"^[0-9a-f]{64}$")
ENVELOPE = {"revision", "state", "written_by", "snapshot"}


def fits(value, d: dict) -> bool:
    """A value fits a field definition of the envelope."""
    holds = d["holds"]
    if holds == "digest":
        return bool(DIGEST.match(str(value)))
    if holds == "identity":
        return isinstance(value, str) and "::" in value
    if holds == "text":
        return isinstance(value, str) and value.strip() != ""
    if holds == "one_of":
        return value in d["values"]
    raise SystemExit(f"refused: the event envelope holds {holds!r}, which this check does not read")


def main(argv: list[str]) -> int:
    if len(argv) != 5:
        print(__doc__)
        return 2
    store = stores.read(Path(argv[1])) or {}
    ns, snapshots = argv[2], argv[3].split(",")
    declared = check_lanes.read_block(check_lanes.blocks_in(Path(argv[4]))[0])["declaration"]["evidence_store"]["event_envelope"]
    records, envelopes = store.get("records", {}), store.get("envelopes", {})
    problems, n = [], 0
    for kind in sorted(set(records) | set(envelopes)):
        for rid in sorted(set(records.get(kind, {})) | set(envelopes.get(kind, {}))):
            name = f"{kind}/{rid}"
            fields, env = records.get(kind, {}).get(rid), envelopes.get(kind, {}).get(rid)
            if fields is None:
                problems.append(f"{name}: an envelope with no record")
                continue
            n += 1
            if env is None:
                problems.append(f"{name}: no envelope")
                continue
            if set(env) != ENVELOPE:
                problems.append(f"{name}: the envelope holds {sorted(env)}, not {sorted(ENVELOPE)}")
                continue
            if not isinstance(env["revision"], int) or env["revision"] < 1:
                problems.append(f"{name}: revision {env['revision']!r} is no whole number from 1")
            if not isinstance(env["state"], str):
                problems.append(f"{name}: state {env['state']!r} is no word")
            by = env["written_by"]
            if not str(by.get("workflow", "")).startswith(f"{ns}::DBWF_"):
                problems.append(f"{name}: written by {by.get('workflow')!r}, no workflow of {ns}")
            if not DIGEST.match(str(by.get("run", ""))):
                problems.append(f"{name}: run {by.get('run')!r} is no run identity")
            if env["snapshot"] not in snapshots:
                problems.append(f"{name}: written under {env['snapshot']}, not {' or '.join(snapshots)}")
            leaked = ENVELOPE & set(fields)
            if leaked:
                problems.append(f"{name}: its fields hold {sorted(leaked)}")
    trails = stores.trails(Path(argv[1]))
    entries = [(place, i, entry) for place, log in trails for i, entry in enumerate(log)]
    by_id = {ev.get("event_id"): ev for _, _, entry in entries for ev in entry.get("announced") or []}
    by_time = {entry["time_event"].get("event_id"): entry["time_event"] for _, _, entry in entries if entry.get("time_event")}
    asked = {entry["relayed_request"]["event_id"]: entry["relayed_request"]["from"] for _, _, entry in entries if entry.get("relayed_request")}
    replied = {entry["relayed_reply"]["event_id"]: entry["relayed_reply"]["reply_to"] for _, _, entry in entries if entry.get("relayed_reply")}
    asking = {r["request_id"]: entry["announced"][0] for _, _, entry in entries for r in entry.get("requested") or []}
    events, crossings, seen = 0, 0, {*asked, *replied}
    for place, i, entry in entries:
        te = entry.get("time_event")
        if te is not None:
            events += 1
            name = f"{place}, log entry {i + 1}, a time event"
            facts = {k: te.get(k) for k in ("after", "entered_at", "record", "record_type", "state")}
            if set(entry) != {"at", "time_event"} or set(te) != set(facts) | {"event_id"}:
                problems.append(f"{name}: the entry holds {sorted(entry)} and the event {sorted(te)}, not a time event alone")
            elif not str(te["record_type"]).startswith(f"{ns}::DPRT_") or not isinstance(te["after"], int) or te["after"] < 1:
                problems.append(f"{name}: names {te['record_type']} and {te['after']!r} seconds, not a record type of {ns} and a time")
            elif te["event_id"] != hashlib.sha256(json.dumps(facts, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()).hexdigest():
                problems.append(f"{name}: event_id {te['event_id']} is not the digest of its facts")
            if te.get("event_id") in seen:
                problems.append(f"{name}: event_id {te.get('event_id')} is not unique")
            seen.add(te.get("event_id"))
        for ev in entry.get("announced") or []:
            events += 1
            name = f"{place}, log entry {i + 1}, {ev.get('event')}"
            if set(ev) != set(declared) | {"carries"}:
                problems.append(f"{name}: holds {sorted(ev)}, not the declared envelope and carries")
                continue
            crossed = ev["trigger"] == "event" and entry.get("event") not in by_id
            crossings += crossed
            for field, d in declared.items():
                if not fits(ev[field], d):
                    problems.append(f"{name}: {field} {ev[field]!r} does not fit {d['holds']}")
            if not str(ev["workflow"]).startswith(f"{ns}::DBWF_") or not str(ev["event"]).startswith(f"{ev['workflow']}#EV/"):
                problems.append(f"{name}: names {ev['event']} and {ev['workflow']}, not a workflow of {ns} and its own event")
            if ev["snapshot"] not in snapshots:
                problems.append(f"{name}: announced under {ev['snapshot']}, not {' or '.join(snapshots)}")
            if ev["trigger"] == "command" and (ev["causation_id"] != entry.get("request") or ev["correlation_id"] != ev["run"]):
                problems.append(f"{name}: a command's event names its request as the cause and its run as the correlation")
            if crossed and ev["causation_id"] != entry.get("event"):
                problems.append(f"{name}: names {ev['causation_id']} as its cause, not the request or reply that started its run")
            if crossed:
                cause = entry.get("event")
                first = asking.get(replied.get(cause), {})
                actor, chain = (first["initiating_actor_id"], first["correlation_id"]) if first else (asked.get(cause, ev["initiating_actor_id"]), cause)
                if (ev["initiating_actor_id"], ev["correlation_id"]) != (actor, chain):
                    problems.append(f"{name}: names {ev['initiating_actor_id']!r} and the correlation {ev['correlation_id']!r}, and {actor!r} began its run under {chain!r}")
            if ev["trigger"] == "event" and not crossed:
                cause = by_id[entry["event"]]
                if ev["causation_id"] != cause["event_id"] or ev["initiating_actor_id"] != cause["initiating_actor_id"] \
                        or ev["correlation_id"] != cause["correlation_id"]:
                    problems.append(f"{name}: an event's event names the event before it as the cause, and keeps its actor and correlation")
            if ev["trigger"] == "deadline":
                cause = by_time.get(entry.get("event"))
                if cause is None or ev["causation_id"] != cause["event_id"] or ev["correlation_id"] != cause["event_id"] \
                        or ev["initiating_actor_id"] != "scheduler":
                    problems.append(f"{name}: a deadline's event names its time event as the cause and the correlation, and the scheduler as its actor")
            if ev["event_id"] in seen:
                problems.append(f"{name}: event_id {ev['event_id']} is not unique")
            seen.add(ev["event_id"])
            if not isinstance(ev["carries"], list):
                problems.append(f"{name}: carries is no list")
    outcomes = {"completed", "not_taken", "stopped", "parked", "released", "repeat_dropped"}
    longest = max(len(log) for _, log in trails)
    for place, part in [("domain", store), *(store.get("subdomains") or {}).items()]:
        listener = part.get("listener") or {}
        for d in listener.get("deliveries") or []:
            if d.get("event_id") not in seen or not str(d.get("workflow", "")).startswith(f"{ns}::DBWF_") or d.get("outcome") not in outcomes:
                problems.append(f"{place}: delivery {d}: names an event the log lacks, a workflow of no {ns}, or an outcome the listener never writes")
        for p_ in listener.get("parked") or []:
            if p_.get("event_id") not in seen or any(h not in seen for h in p_.get("holds") or []):
                problems.append(f"{place}: parked {p_.get('event_id')}: names an event the log lacks")
        for k, c in (listener.get("cursors") or {}).items():
            if not isinstance(c, int) or not 0 <= c <= longest:
                problems.append(f"{place}: cursor {k}: {c!r} stands outside the log")
    for p in problems:
        print(p)
    print(f"{n} records, {events} events, {len(problems)} problems. Another member's request or reply started {crossings} of the runs")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

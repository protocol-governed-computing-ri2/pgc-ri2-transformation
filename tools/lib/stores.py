"""Read a domain's store from its SQLite databases, as the runtime writes them.

A domain's folder holds `domain.db` and one `<subdomain>.db` for each subdomain its `places` part
names. Each subdomain's database holds what its runs write: the records, envelopes and counters of
its record types, and its own trail, sequence, request bindings, listener part and `owed`.
`domain.db` holds the readiness types, the release marker, the role holdings and the domain's own
trail, where the platform writes time events and relayed entries.

`read(<domain folder>)` gives the whole store in the shape the runtime reads it back in:
`{"envelopes": ..., "log": [...], "next": ..., "records": {"<type>": {"<id>": {...}}},
"subdomains": {"<subdomain>": {"log": [...], ...}}, ...}`, or `None` for a folder that holds no
store. It opens each database read-only and changes nothing. Uses only the Python standard library.
"""

from __future__ import annotations

import json
import sqlite3
from pathlib import Path

LAYOUT = 5
BY_TYPE = ("envelopes", "records")
JOINED = ("envelopes", "next", "records")
TRAIL = "log"


def _open(db: Path) -> sqlite3.Connection:
    conn = sqlite3.connect(f"file:{db}?mode=ro", uri=True, timeout=10)
    layout = conn.execute("PRAGMA user_version").fetchone()[0]
    if layout != LAYOUT:
        conn.close()
        raise ValueError(f"{db} holds a store of layout {layout}, and this reader reads layout {LAYOUT}")
    return conn


def _load(db: Path) -> dict:
    """The part of the store one database holds."""
    conn = _open(db)
    try:
        part: dict = {}
        for key, value in conn.execute("SELECT key, value FROM parts ORDER BY key").fetchall():
            if value is not None:
                part[key] = json.loads(value)
            elif key == TRAIL:
                part[key] = [json.loads(e) for (e,) in conn.execute("SELECT entry FROM trail ORDER BY position")]
            else:
                by_type: dict = {}
                for (kind,) in conn.execute("SELECT type FROM object_types WHERE part = ? ORDER BY type", (key,)).fetchall():
                    rows = conn.execute("SELECT id, value FROM objects WHERE part = ? AND type = ?", (key, kind))
                    by_type[kind] = {i: json.loads(v) for i, v in rows}
                part[key] = by_type
        return part
    finally:
        conn.close()


def read(folder: Path) -> dict | None:
    """The whole store a domain's folder holds, or None when it holds none."""
    folder = Path(folder)
    db = folder / "domain.db"
    if not db.is_file():
        return None
    domain = _load(db)
    places = domain.pop("places", [])
    store = {k: v for k, v in domain.items() if k not in JOINED}
    joined = {k: dict(domain.get(k, {})) for k in JOINED}
    subdomains: dict = {}
    for word in places:
        sub = folder / f"{word}.db"
        if not sub.is_file():
            continue
        part = _load(sub)
        for k in JOINED:
            joined[k].update(part.pop(k, {}))
        if part:
            subdomains[word] = part
    for k in JOINED:
        store[k] = dict(sorted(joined[k].items()))
    if subdomains:
        store["subdomains"] = subdomains
    return dict(sorted(store.items()))


def records(folder: Path) -> dict:
    """Every record a domain's folder holds, by type and identifier: empty for no store."""
    return (read(folder) or {}).get("records", {})


def trails(folder: Path) -> list[tuple[str, list]]:
    """Each trail of the domain, by place: the domain's own, then each subdomain's, oldest first."""
    store = read(folder) or {}
    return [("domain", store.get(TRAIL, []))] + [(w, s.get(TRAIL, [])) for w, s in store.get("subdomains", {}).items()]


def trail(folder: Path) -> list:
    """The domain's request log as people read it: every trail's entries, by the time each entry
    stamps, and within one time in trail order, as the runtime's `request_log` gives it."""
    entries = [e for _, log in trails(folder) for e in log]
    return sorted(entries, key=lambda e: e.get("at", "") if isinstance(e, dict) else "")


def text(folder: Path) -> str:
    """The whole store as one JSON text, for a check that searches it."""
    return json.dumps(read(folder) or {}, sort_keys=True, ensure_ascii=False)

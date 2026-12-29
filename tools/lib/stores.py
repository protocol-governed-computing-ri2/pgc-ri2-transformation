"""Read a domain's store, in the format its platform keeps it (C3-4).

A domain's folder holds one file for each place of its store: the domain's own, `domain`, and each
subdomain the domain's `places` part names. The format gives the file its name:

- `json`: `<place>.store.json`, which holds the place's part of the store under `holds`;
- `sqlite`: `<place>.db`, which holds it in tables.

Each subdomain's file holds what its runs write: the records, envelopes and counters of its record
types, and its own trail, sequence, request bindings, listener part and `owed`. The domain's file
holds the readiness types, the release marker, the role holdings and the domain's own trail, where
the platform writes time events and relayed entries.

`read(<domain folder>)` gives the whole store in the shape the runtime reads it back in:
`{"envelopes": ..., "log": [...], "next": ..., "records": {"<type>": {"<id>": {...}}},
"subdomains": {"<subdomain>": {"log": [...], ...}}, ...}`, or `None` for a folder that holds no
store. It opens each file read-only and changes nothing. Uses only the Python standard library.
"""

from __future__ import annotations

import json
import sqlite3
from pathlib import Path

JSON_LAYOUT = 1
SQLITE_LAYOUT = 5
JOINED = ("envelopes", "next", "records")
TRAIL = "log"


def _open(db: Path) -> sqlite3.Connection:
    conn = sqlite3.connect(f"file:{db}?mode=ro", uri=True, timeout=10)
    layout = conn.execute("PRAGMA user_version").fetchone()[0]
    if layout != SQLITE_LAYOUT:
        conn.close()
        raise ValueError(f"{db} holds a store of layout {layout}, and this reader reads layout {SQLITE_LAYOUT}")
    return conn


def files(folder: Path) -> list[Path]:
    """Each file that holds a place of the store, in either format: none for a folder with no store."""
    return sorted(f for f in Path(folder).glob("*") if f.name.endswith((".store.json", ".db")))


def _place(folder: Path, place: str) -> dict | None:
    """The part of the store one place holds, or None when it has no file."""
    file, db = folder / f"{place}.store.json", folder / f"{place}.db"
    if file.is_file():
        held = json.loads(file.read_text(encoding="utf-8"))
        if held.get("layout") != JSON_LAYOUT:
            raise ValueError(f"{file} holds a store of layout {held.get('layout')}, and this reader reads layout {JSON_LAYOUT}")
        return held["holds"]
    return _database(db) if db.is_file() else None


def _database(db: Path) -> dict:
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
    """The whole store a domain's folder holds, or None when it holds none. An error when the file of a
    subdomain it lists is gone."""
    folder = Path(folder)
    domain = _place(folder, "domain")
    if domain is None:
        return None
    places = domain.pop("places", [])
    store = {k: v for k, v in domain.items() if k not in JOINED}
    joined = {k: dict(domain.get(k, {})) for k in JOINED}
    subdomains: dict = {}
    for word in places:
        part = _place(folder, word)
        if part is None:
            raise ValueError(f"{folder} lists the subdomain {word} and holds no file of it, so something outside the runtime removed it")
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

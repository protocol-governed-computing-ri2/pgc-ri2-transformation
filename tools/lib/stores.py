"""Read a domain's store from its SQLite databases, as the runtime writes them.

A domain's folder holds `domain.db`, with the trail, the commits and every part of the store but its
records, and one `<subdomain>.db` per subdomain, with the records and envelopes of its record types.
`read(<domain folder>)` gives the whole store in the shape the runtime reads it back in:
`{"envelopes": ..., "log": [...], "next": ..., "records": {"<type>": {"<id>": {...}}}, ...}`, or
`None` for a folder that holds no store. It opens each database read-only and changes nothing. Uses
only the Python standard library.
"""

from __future__ import annotations

import json
import sqlite3
from pathlib import Path

LAYOUT = 4
BY_TYPE = ("envelopes", "records")
TRAIL = "log"


def _open(db: Path) -> sqlite3.Connection:
    conn = sqlite3.connect(f"file:{db}?mode=ro", uri=True, timeout=10)
    layout = conn.execute("PRAGMA user_version").fetchone()[0]
    if layout != LAYOUT:
        conn.close()
        raise ValueError(f"{db} holds a store of layout {layout}, and this reader reads layout {LAYOUT}")
    return conn


def read(folder: Path) -> dict | None:
    """The whole store a domain's folder holds, or None when it holds none."""
    folder = Path(folder)
    db = folder / "domain.db"
    if not db.is_file():
        return None
    domain = _open(db)
    conns = [domain]
    try:
        parts = domain.execute("SELECT key, value FROM parts ORDER BY key").fetchall()
        types = next((json.loads(v) for k, v in parts if k == "types" and v is not None), {})
        for word in sorted({t["subdomain"] for t in types.values() if isinstance(t, dict) and "subdomain" in t}):
            sub = folder / f"{word}.db"
            if sub.is_file():
                conns.append(_open(sub))
        store: dict = {}
        for key, value in parts:
            if value is not None:
                store[key] = json.loads(value)
            elif key == TRAIL:
                store[key] = [json.loads(e) for (e,) in domain.execute("SELECT entry FROM trail ORDER BY position")]
            else:
                by_type: dict = {}
                for conn in conns:
                    for (kind,) in conn.execute("SELECT type FROM object_types WHERE part = ?", (key,)):
                        rows = conn.execute("SELECT id, value FROM objects WHERE part = ? AND type = ?", (key, kind))
                        by_type[kind] = {i: json.loads(v) for i, v in rows}
                store[key] = dict(sorted(by_type.items()))
        return store
    finally:
        for conn in conns:
            conn.close()


def records(folder: Path) -> dict:
    """Every record a domain's folder holds, by type and identifier: empty for no store."""
    return (read(folder) or {}).get("records", {})


def trail(folder: Path) -> list:
    """The domain's trail, its request log, oldest first: empty for no store."""
    return (read(folder) or {}).get(TRAIL, [])


def text(folder: Path) -> str:
    """The whole store as one JSON text, for a check that searches it."""
    return json.dumps(read(folder) or {}, sort_keys=True, ensure_ascii=False)

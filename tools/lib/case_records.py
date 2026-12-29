"""The records that run cases leave, worked out from the ledger before anything runs.

A run case starts from the requests of earlier cases. Three tools ask what those requests leave: the
projection, which restates each case (`package_to_ledger.py`), the check of a change request
(`check_cr.py`) and the case generator (`ledger_to_run_cases.py`). They all ask it here, so they agree.

`Records` takes the earlier requests in order, and follows O-1 and C-1:
- a create adds each record its `affects` makes, with the inputs that are its fields, the fields it
  `copies` and the values it `sets`;
- a change finds the record its request names, by the request that made it or by the field the input
  gives in `by`. It writes the inputs that are fields and the fields it `copies`, and empties the
  fields it `erases`;
- a change that says `deleted`, and moves the record to a final state, takes the record away.

A field the platform normalizes holds that form, and a field nobody filled holds an empty text. The
model follows only the requests it is given, so a record that only an event's own run changes stays as
it was. Uses only the Python standard library.
"""
from __future__ import annotations

import re


def word(s) -> str:
    """A name as the runtime reads it: `email fingerprint` is `email_fingerprint`."""
    return re.sub(r"[^a-z0-9]+", "_", re.sub(r"^the ", "", str(s).lower())).strip("_")


def left_out(value) -> bool:
    """Whether an entry counts as left out: nobody gave it, or it holds only white space (K4)."""
    return value is None or isinstance(value, str) and not value.strip()


class Records:
    def __init__(self, answers: dict):
        self.states = {st["state"]: st for st in answers.get("C-1") or [] if isinstance(st, dict) and st.get("state")}
        self.ops = {o["operation"]: o for o in answers.get("O-1") or [] if isinstance(o, dict)}
        # each record by the name of the request that made it: its state, and its fields
        self.held: dict[str, tuple[str, dict]] = {}
        self.made: dict[str, str] = {}

    def fields(self, state: str) -> dict:
        return {word(f): d if isinstance(d, dict) else {} for f, d in (self.states[state].get("fields") or {}).items()}

    def prepared(self, state: str, field: str, value):
        """A value in the form the platform stores and compares."""
        d = self.fields(state).get(field) or {}
        return value.strip().lower() if isinstance(value, str) and d.get("normalize") else value

    def entries(self, operation: str, request: dict) -> dict:
        """Each input of the operation with the value a run reads: one left out takes its `when_empty`, or stays empty."""
        given = {word(k): v for k, v in (request or {}).items()}
        out = {}
        for k, d in ((self.ops.get(operation) or {}).get("inputs") or {}).items():
            v, empty = given.get(word(k)), d.get("when_empty") if isinstance(d, dict) else None
            out[word(k)] = v if not left_out(v) else "" if empty is None else empty
        return out

    def named(self, operation: str, request: dict) -> dict[str, str | None]:
        """Each C-1 state an input names, with the record the request finds, or None when no such record
        exists. An input whose record this model cannot tell, such as one named by its own identity, is
        left out."""
        entries, out = self.entries(operation, request), {}
        for k, d in ((self.ops.get(operation) or {}).get("inputs") or {}).items():
            x = entries.get(word(k))
            if k not in self.states:
                continue
            if isinstance(x, str) and x.startswith("@"):
                if self.made.get(x[1:]) == k:
                    out[k] = x[1:] if x[1:] in self.held else None
            elif isinstance(d, dict) and d.get("by"):
                field = word(d["by"])
                want = self.prepared(k, field, x)
                out[k] = next((n for n, (st, rec) in reversed(list(self.held.items())) if want and st == k and rec.get(field) == want), None)
        return out

    def lost(self, operation: str, found: dict[str, str | None]) -> str | None:
        """The outcome `finds` gives a request that names a record nobody made (I2), or None when each exists."""
        finds = (self.ops.get(operation) or {}).get("finds") or {}
        ends = [e for e in ((finds.get(k) or {}).get("missing") for k, at in found.items() if at is None) if e]
        return "refused" if "refused" in ends else next(iter(ends), None)

    def record(self, name: str | None) -> dict:
        return self.held[name][1] if name in self.held else {}

    def take(self, name: str, operation: str, request: dict) -> None:
        """What a request leaves when it ends in its operation's success outcome. `name` names it, and
        the record of the operation's own `thing` that it makes."""
        op = self.ops.get(operation) or {}
        entries, found = self.entries(operation, request), self.named(operation, request)
        for state, a in (op.get("affects") or {}).items():
            if state not in self.states or not isinstance(a, dict) or a.get("to") is None or a.get("every") is not None:
                continue
            fields, life = self.fields(state), self.states[state].get("lifecycle") or {}
            if a.get("from") is None:
                at = name if state == op.get("thing") else f"{name}, {state}"
                self.made[at] = state
                old = {f: "" for f in fields}
            else:
                at = found.get(state)
                if at is None:
                    continue
                if a.get("change") == "deleted" and a["to"] in (life.get("final") or []):
                    del self.held[at]
                    continue
                old = self.held[at][1]
            new = dict(old)
            new |= {k: self.prepared(state, k, v) for k, v in entries.items() if k in fields and k != word(state)}
            for into, source in (a.get("copies") or {}).items():
                value = entries[word(source)] if word(source) in entries else old.get(word(source), "")
                new[word(into)] = self.prepared(state, word(into), value)
            new |= {word(k): v for k, v in (a.get("sets") or {}).items()}
            new |= {word(k): "" for k in a.get("erases") or []}
            new |= {k: word(a["to"]) for k, d in fields.items() if d.get("role") == "lifecycle"}
            self.held.pop(at, None)
            self.held[at] = (state, new)

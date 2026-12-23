"""Admission by role, as the runtime admits a caller (doc/PRINCIPALS_AND_ROLES.md §8).

A command grant whose actors declare a kind (B-4) admits by role first. The caller acts in one of
the grant's actors: the role they chose, or, with none chosen, the member whose name they bear or
the person kind. A `role` needs a holding. A grant whose actors declare no kind admits as before,
by its condition alone. Uses only the Python standard library.
"""

from __future__ import annotations


def admit(typed: list[tuple[str, str]], declared: set[str], name: str, chosen: str | None,
          held: set[str], refuses_with: str) -> tuple[str | None, dict]:
    """What the runtime says when it refuses `name` acting as `chosen`, or None when it admits them,
    and the actor the grant's condition reads. A caller who fits none of the grant's actors meets
    the grant's own refusal, `refuses_with`.
    `typed` holds each kind the grant's actors declare, with the name a caller declares for it;
    `declared` holds every name the domain's actors declare; `held` holds the roles `name` holds."""
    if not typed:
        return None, {"name": name}
    if chosen is not None:
        acting = next(((k, d) for k, d in typed if d == chosen), None)
    else:
        acting = next(((k, d) for k, d in typed
                       if (k == "member" and d == name) or (k == "person" and name and name not in declared)), None)
    if acting is None:
        return refuses_with, {}
    if acting[0] == "role" and acting[1] not in held:
        return f"You do not hold the role {acting[1]}.", {}
    return None, {"name": name, "role": acting[1]}

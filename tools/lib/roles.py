"""Admission by role, as the runtime admits a caller's command (design 2c §9.3).

A command grant names the people and roles it admits. The caller acts in one of them: the role they
chose, or, with none chosen, the person kind. A role needs a holding. Another member never calls by
command, so its name gives nothing here. A workflow with no command grant admits no caller. Uses only
the Python standard library.
"""

from __future__ import annotations


def admit(typed: list[tuple[str, str]], declared: set[str], name: str, chosen: str | None,
          held: set[str], refuses_with: str) -> tuple[str | None, dict]:
    """What the runtime says when it refuses `name` acting as `chosen`, or None when it admits them,
    and the actor a guard reads. A caller who fits none of the grant's actors meets the grant set's own
    refusal, `refuses_with`.
    `typed` holds the kind and the declared name of each person and role the command grant admits;
    `declared` holds every name the domain's actors declare; `held` holds the roles `name` holds."""
    if chosen is not None:
        acting = next(((k, d) for k, d in typed if k == "role" and d == chosen), None)
    else:
        acting = next(((k, d) for k, d in typed if k == "person" and name and name not in declared), None)
    if acting is None:
        return refuses_with, {}
    if acting[0] == "role" and acting[1] not in held:
        return f"You do not hold the role {acting[1]}.", {}
    return None, {"name": name, "role": acting[1]}

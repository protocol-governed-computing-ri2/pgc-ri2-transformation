"""Read who proposes and who accepts from the artifacts that say so, so no tool holds a role's name.

A platform profile names the roles that may propose, for the platform, a domain and a federation
(`proposers`). An authority names the role that accepts for it (`accepts_by`). A tool that writes an
artifact or a proposal reads both here. Construction then judges what the tool wrote on its own.
It uses only the Python standard library.
"""
from __future__ import annotations

import re
from pathlib import Path

import ledger


def declaration(path: Path) -> dict:
    """The declaration of one artifact's file: an authored page with one machine block, or a generated file."""
    text = Path(path).read_text()
    found = re.findall(r"^```yaml\n(.*?)^```", text, re.S | re.M) if Path(path).suffix == ".md" else [text.split("\n", 1)[1]]
    if len(found) != 1:
        raise SystemExit(f"refused: {path} holds {len(found)} machine blocks, and an artifact holds one")
    return ledger.read_yaml(found[0])["declaration"]


def proposer(registry: Path, side: str) -> str:
    """The role that proposes a change of `side` (platform, domain or federation), from the profile in a platform's registry."""
    profiles = sorted((Path(registry) / "platform-policy/PLATFORM_PROFILE").glob("PPNP_*.yaml"))
    if len(profiles) != 1:
        raise SystemExit(f"refused: {registry} holds {len(profiles)} platform profiles, and a platform has one")
    return declaration(profiles[0])["proposers"][side][0]


def acceptor(registry: Path, authority: str) -> str:
    """The role that accepts for a platform authority, from the platform registry that holds it."""
    return declaration(Path(registry) / "platform-policy/PLATFORM_AUTHORITY" / f"{authority.split('::')[1]}.md")["accepts_by"]

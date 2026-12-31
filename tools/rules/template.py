"""Hold what stands above the line of a change request to its template.

The templates in `catalogs/` say which questions a parent and a child ask, in which words and in which order. This check reads them, and
never a word of an answer. It also ties each answer and each clarification to its question.
"""
import re
from functools import cache
from pathlib import Path

from catalog import Stop

CATALOGS = Path(__file__).resolve().parents[2] / "catalogs"
QUESTION, ANSWER = re.compile(r"### (Q\d+ · .+)"), re.compile(r"`Q(\d+)\.\d+`")
CLARIFIED = re.compile(r"\| C(\d+)\.\d+ \| .+ \| ([^|]+) \|")


@cache
def asked(kind):
    """The questions that a template asks, in order."""
    return re.findall(r"^> ### (Q\d+ · .+)$", (CATALOGS / f"CR_{kind.upper()}_TEMPLATE.md").read_text(), re.M)


def fits(name, kind, title, above, first):
    """Stop unless what stands above the line fits the template. A child answers every question of its template. A parent answers those
    that no child asks, and any other that several workflows share. A later change never asks for the domain's name again. It gives each
    clarification with the answers that it names."""
    lines = above.split("\n## Non-authoritative\n")
    if len(lines) != 2 or [l for l in lines[1].split("\n") if l and not l.startswith(">")]:
        raise Stop(f"{name}: above its rules, everything stands under ## Non-authoritative, quoted with >")
    lines = [l[1:].strip() for l in lines[1].split("\n") if l]
    if [l.replace("`", "") for l in lines if l.startswith("## ")] != [f"## Problem statement · {title}"]:
        raise Stop(f"{name}: it must hold one heading ## Problem statement · {title}")
    template, there = asked(kind), [m[1] for l in lines if (m := QUESTION.fullmatch(l))]
    must = template if kind == "child" else [q for q in template if q not in asked("child") and (first or not q.startswith("Q1 "))]
    if odd := [l for l in lines if l.startswith("### ") and l[4:] not in template]:
        raise Stop(f"{name}: its template asks no question in these words: {odd[0][4:]}")
    if gone := [q for q in must if q not in there]:
        raise Stop(f"{name}: its template also asks {gone[0]}")
    if there != [q for q in template if q in there]:
        raise Stop(f"{name}: its template asks each question once, in another order")
    now, answered, clarified = None, set(), []
    for l in lines:
        if m := QUESTION.fullmatch(l):
            now = m[1].split(" ")[0][1:]
        elif m := CLARIFIED.fullmatch(l):
            clarified.append((l.split(" ")[1], m[2].strip()))
            if m[1] != now:
                raise Stop(f"{name}: {clarified[-1][0]} stands under Q{now}")
        elif not l.startswith("| C"):
            if odd := [q for q in re.findall(r"^(?:\d+\. |- |\| )?" + ANSWER.pattern, l) if q != now]:
                raise Stop(f"{name}: an answer to Q{odd[0]} stands under Q{now}")
            answered |= {now} if l and not l.startswith("| Clarify") else set()  # it may say that the workflow has none of its own
    if silent := [q for q in there if q.split(" ")[0][1:] not in answered]:
        raise Stop(f"{name}: nothing answers {silent[0]}")
    return clarified


def meant(text):
    """Each answer that a clarification names, such as Q4.1 to Q4.3, Q4.6. A range names its two ends, because a number between them may
    belong to an answer that is gone."""
    out = []
    for part in re.split(r", | and ", text):
        m = re.fullmatch(r"(Q\d+)\.(\d+)(?: to \1\.(\d+))?", part.strip("` "))
        if not m:
            return None
        out += [f"{m[1]}.{n}" for n in m.groups()[1:] if n]
    return out

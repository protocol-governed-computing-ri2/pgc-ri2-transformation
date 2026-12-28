"""Write one generated artifact from its values and its kind definition (D68).

A generator hands the writer an artifact's envelope and declaration as plain values: mappings,
lists, text, whole numbers, yes or no, and nothing. The writer lays them out as YAML that
`lib/ledger.py`'s reader, construction's reader and the Python checker all read. A generator holds
no layout of its own.

**Order.** At each mapping level, the writer writes the fields in the order of their definitions'
`position` (law O1). A level whose fields declare no position keeps the order the generator gave,
when the caller asks for that (`keep_order`), and is written alphabetically otherwise. A sealed kind
definition sorts its keys, so a position is the only order that survives sealing.

**Fit.** Given a definition, the writer refuses a field the definition does not declare, when the
definition is closed, and a required field that is missing. Construction judges everything else.

**Layout.** One rule for every artifact:
- a mapping of plain values, below the top two levels, sits on one line: `{a: 1, b: x}`;
- a list of plain values sits on one line: `[a, b]`;
- a list item whose values are plain, or mappings of plain values, sits on one `- {...}` line;
- a one-line mapping or item that would pass 120 characters is written as a block instead;
- anything deeper is written as blocks, a list item's first field on its dash line;
- text takes double quotes only where the reader would read it otherwise;
- an empty value is a bare `key:`. Every reader reads it as it reads the generator's own empty
  value, so a mapping that holds one is written as a block. A list never holds one.

Uses only the Python standard library.
"""
from __future__ import annotations

import re
from pathlib import Path

import definitions
import ledger

VOCABULARY = "platform::PPKV"
MACHINE_BLOCK = "platform::PPCN_MACHINE_BLOCK"

PLAIN = re.compile(r"[A-Za-z0-9_./<>@-][A-Za-z0-9_./:<>@ ()-]*")
RESERVED = {"true", "false", "null", "~"}
WIDTH = 120  # the widest line a one-line mapping may make


class Refused(Exception):
    pass


def plain(v) -> bool:
    """A value that fits on one line: a scalar, or a list of scalars."""
    if isinstance(v, list):
        return all(scalar_value(x) for x in v)
    return scalar_value(v)


def plain_item(v) -> bool:
    """A list item's value that fits on one line: a plain value, or a mapping of plain values."""
    if isinstance(v, dict):
        return all(plain(x) for x in v.values())
    return plain(v)


def scalar_value(v) -> bool:
    return isinstance(v, (bool, int, str))


def scalar(v) -> str:
    """The text of one scalar, as the reader gives it back unchanged."""
    if v is None:
        raise Refused("an empty value has no one-line form that every reader reads alike")
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, int):
        return str(v)
    if not isinstance(v, str):
        raise Refused(f"{v!r} is no scalar")
    if "\n" in v:
        raise Refused(f"{v[:40]!r} holds a new line")
    if PLAIN.fullmatch(v) and v not in RESERVED and not v.endswith((" ", ":")) and ": " not in v \
            and " #" not in v and not re.fullmatch(r"-?\d+", v):
        return v
    return '"' + v.replace("\\", "\\\\").replace('"', '\\"') + '"'


def flow(v, d: dict | None = None, keep_order: bool = False, where: str = "") -> str:
    if isinstance(v, list):
        return "[" + ", ".join(scalar(x) for x in v) + "]"
    if isinstance(v, dict):
        return one_line(v, d, keep_order, where)
    return scalar(v)


def keys_of(m: dict, d: dict | None, keep_order: bool, where: str) -> list[str]:
    """The keys of mapping `m` in writing order, after checking them against definition `d`."""
    fields = (d or {}).get("fields")
    if isinstance(fields, dict) and d.get("holds", "mapping") != "field_definitions":
        if d.get("closed", True):
            extra = [k for k in m if k not in fields]
            if extra:
                raise Refused(f"{where} holds {', '.join(extra)}, which its kind definition does not declare")
        missing = [k for k, f in fields.items() if isinstance(f, dict) and f.get("required") and k not in m]
        if missing:
            raise Refused(f"{where} lacks {', '.join(missing)}, which its kind definition requires")
    if isinstance(fields, dict) and fields and all(isinstance(f, dict) and "position" in f for f in fields.values()):
        return sorted((k for k in m if k in fields), key=lambda k: fields[k]["position"]) + \
            sorted(k for k in m if k not in fields)
    return list(m) if keep_order else sorted(m)


def child(d: dict | None, key: str) -> dict | None:
    """The definition of field `key` inside definition `d`."""
    if not d:
        return None
    if d.get("holds") == "field_definitions":
        return None
    f = (d.get("fields") or {}).get(key)
    return f if isinstance(f, dict) else None


def item_of(d: dict | None) -> dict | None:
    """The definition of one item of the list definition `d`."""
    if not d or d.get("holds") != "list":
        return None
    item = {k: v for k, v in d.items() if k not in ("holds", "of", "min_items", "required", "unique")}
    item["holds"] = d.get("of")
    return item


def one_line(m: dict, d: dict | None, keep_order: bool, where: str) -> str:
    return "{" + ", ".join(f"{k}: {flow(m[k], child(d, k), keep_order, f'{where}.{k}')}"
                           for k in keys_of(m, d, keep_order, where)) + "}"


def mapping(m: dict, d: dict | None, pad: str, keep_order: bool, where: str) -> list[str]:
    lines = []
    for k in keys_of(m, d, keep_order, where):
        lines += entry(k, m[k], child(d, k), pad, keep_order, f"{where}.{k}")
    return lines


def entry(key: str, v, d: dict | None, pad: str, keep_order: bool, where: str) -> list[str]:
    if v is None:
        return [f"{pad}{key}:"]
    if isinstance(v, dict):
        if not v:
            return [f"{pad}{key}: {{}}"]
        if len(pad) >= 4 and all(plain(x) for x in v.values()):
            line = f"{pad}{key}: {one_line(v, d, keep_order, where)}"
            if len(line) <= WIDTH:
                return [line]
        return [f"{pad}{key}:"] + mapping(v, d, pad + "  ", keep_order, where)
    if isinstance(v, list):
        if all(scalar_value(x) for x in v):
            return [f"{pad}{key}: {flow(v)}"]
        return [f"{pad}{key}:"] + items(v, item_of(d), pad + "  ", keep_order, where)
    return [f"{pad}{key}: {scalar(v)}"]


def items(v: list, d: dict | None, pad: str, keep_order: bool, where: str) -> list[str]:
    lines = []
    for n, x in enumerate(v):
        at = f"{where}[{n}]"
        line = f"{pad}- {one_line(x, d, keep_order, at)}" if isinstance(x, dict) and x and \
            all(plain_item(y) for y in x.values()) else None
        if line is not None and len(line) <= WIDTH:
            lines.append(line)
        elif isinstance(x, dict) and x:
            body = mapping(x, d, pad + "  ", keep_order, at)
            lines += [f"{pad}- {body[0].lstrip()}"] + body[1:]
        elif isinstance(x, dict):
            lines.append(f"{pad}- {{}}")
        elif isinstance(x, list):
            raise Refused(f"{at} is a list inside a list, which the reader does not read")
        else:
            lines.append(f"{pad}- {scalar(x)}")
    return lines


def render(header: str, envelope: dict, declaration: dict, envelope_def: dict | None = None,
           kind_def: dict | None = None, keep_order: bool = False) -> str:
    """The whole artifact file: the header line, the envelope and the declaration.

    `kind_def` is the kind definition's definition of the declaration: its `fields`, `closed` and
    `order`. `envelope_def` is the machine block's definition of the envelope."""
    if "\n" in header or not header.startswith("# "):
        raise Refused("a header is one line that starts with '# '")
    ident = envelope.get("identity", "an artifact")
    lines = [header, "envelope:"] + mapping(envelope, envelope_def, "  ", keep_order, f"{ident} envelope")
    lines += ["declaration:"] + mapping(declaration, kind_def, "  ", keep_order, f"{ident} declaration")
    return "\n".join(lines) + "\n"


class Kinds:
    """Where the writer finds each kind's definition, and the envelope's.

    The kind vocabulary `platform::PPKV` names each kind's definition by identity, and the machine
    block constitution `platform::PPCN_MACHINE_BLOCK` defines the envelope. `read` gives the
    declaration of one identity. A definition may serve one concept on several roads, so `of` gives
    the fields the kind holds on its own road."""

    def __init__(self, read):
        self.read, self.cache = read, {}
        vocabulary = read(VOCABULARY)
        self.roads = {e["kind"]: e["road"] for e in vocabulary["vocabulary"]}
        self.definitions = {e["kind"]: e["definition"] for e in vocabulary["registry"]}
        self.trust = definitions.language_of(vocabulary, read).get("trust_decision") or {}
        self.envelope = read(MACHINE_BLOCK)["defines"]["machine_block"]["fields"]["envelope"]

    def of(self, kind: str) -> dict:
        if kind not in self.definitions:
            raise Refused(f"the kind vocabulary names no definition for {kind}")
        if kind not in self.cache:
            d = self.read(self.definitions[kind])
            self.cache[kind] = {**d, "fields": definitions.shaped(d["fields"], self.roads[kind], self.trust)}
        return self.cache[kind]

    @classmethod
    def from_baseline(cls, baseline) -> "Kinds":
        """A domain's generators read the platform only from its sealed genesis (`lib/baseline.py`)."""
        return cls(baseline.declaration)

    @classmethod
    def from_registry(cls, registry: Path) -> "Kinds":
        """The platform's own generator runs before its genesis exists, so it reads the authored
        platform registry. Each file sits in its kind's folder, named by its identity."""
        codes = {}

        def block(path: Path) -> dict:
            found = re.findall(r"^```yaml\n(.*?)^```", path.read_text(), re.S | re.M)
            if len(found) != 1:
                raise Refused(f"{path} holds {len(found)} machine blocks, and an authored artifact holds one")
            return ledger.read_yaml(found[0])["declaration"]

        def read(identity: str) -> dict:
            name = identity.split("::")[1]
            kind = "kind_vocabulary" if identity == VOCABULARY else codes[name[:4]]
            return block(registry / "platform-policy" / kind.upper() / f"{name}.md")

        codes.update({e["code"]: e["kind"] for e in read(VOCABULARY)["vocabulary"] if "code" in e})
        return cls(read)


def rewrite(text: str, kinds: Kinds) -> str:
    """A generated artifact's text, laid out again by the writer and fitted to its kind definition."""
    lines = text.splitlines()
    body = ledger.read_yaml("\n".join(lines[1:]))
    if sorted(body) != ["declaration", "envelope"]:
        raise Refused(f"{lines[0]} holds {sorted(body)}, not an envelope and a declaration")
    kind = body["envelope"]["kind"]
    return render(lines[0], body["envelope"], body["declaration"], kinds.envelope, kinds.of(kind))


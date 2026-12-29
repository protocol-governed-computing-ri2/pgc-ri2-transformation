"""Print a domain's whole store, in whichever format its platform keeps it.

    python3 -I tools/evidence/show_store.py <domain folder>...

Each folder is a domain's folder in a data folder, such as `data/federations/web/web_wallet`. The
tool prints each store as one JSON text, keys sorted, one line per folder, so people and checks can
read or search it. It opens each file read-only and changes nothing. A folder with no store prints
`{}`. Uses only the Python standard library.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent.parent / "lib")]
import stores  # noqa: E402


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print(__doc__)
        return 2
    for folder in argv[1:]:
        print(stores.text(Path(folder)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

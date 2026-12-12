"""One line: a pack of instant noodles reviews its 2 a.m. owner."""

import os
from pathlib import Path

ENTRY = (
    "Two stars: he boiled me at 2 a.m. for the third night running, "
    "ate me over the sink, and still told his mum he's 'cooking more'."
)
LIMIT = 199


def run() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    run()

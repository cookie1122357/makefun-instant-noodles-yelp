"""One line: a pack of instant noodles reviews its 2 a.m. owner."""

import os
from pathlib import Path

ENTRY = (
    "1 star: third packet this week, boiled at 2 a.m., eaten over the "
    "sink in the dark - he calls this 'meal prep' and wonders why the "
    "assignment due at nine is still unwritten."
)
LIMIT = 199


def run() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    run()

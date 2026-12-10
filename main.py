#!/usr/bin/env python3
"""Build the entry text for the Printer Excuse Open bounty.

The entry is assembled from named parts so each piece of the excuse
can be tuned independently.
"""

import os
from pathlib import Path

# --- Named parts of the entry -------------------------------------------
device = "printer"
verb_phrase = "skipped"
subject = "my report"
mishap = "printed my search history instead"
dash = " \u2014 "
detail_pages = "all 40 pages"
finish_collated = "collated"
finish_delivery = "stapled for the meeting"
detail_finish = f"{finish_collated}, {finish_delivery}"

# --- Assemble ------------------------------------------------------------
entry = (
    f"The {device} {verb_phrase} {subject} "
    f"and {mishap}{dash}{detail_pages}, {detail_finish}."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(entry, encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()

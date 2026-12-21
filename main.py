#!/usr/bin/env python3
"""Santa's late delivery excuse: one line, written to entry.txt."""

import os

LINE = (
    "Sorry I'm late. I ate the cookies at No. 42, then read the note: "
    "'for the reindeer.' I've spent twenty minutes apologising to Prancer."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"gate: 1-140 chars, got {len(LINE)}"
    assert LINE.strip(), "gate: not only white space"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""The Printer Apology — one-line apology from an office printer.

Writes a single original apology line to /output/entry.txt.
Stdlib only. No paths are resolved from the working directory.
"""

from pathlib import Path

APOLOGY = (
    "Sorry I jammed on page 47, ate your boarding pass, "
    "and printed your resignation in Comic Sans \u2014 in colour."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(APOLOGY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

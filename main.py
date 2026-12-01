#!/usr/bin/env python3
"""Copy the standup-alibi entry line to the output directory.

Reads entry.txt beside this script, validates it against the gate
(UTF-8 text, 1-180 characters, not only whitespace), and writes it
plus a trailing newline to /output/entry.txt, or to
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set.
"""

import os
import sys
from pathlib import Path


def main() -> int:
    source = Path(__file__).parent / "entry.txt"
    if not source.is_file():
        print(f"error: entry source not found: {source}", file=sys.stderr)
        return 1

    raw = source.read_text(encoding="utf-8")
    lines = [line.strip() for line in raw.splitlines() if line.strip()]
    if len(lines) != 1:
        print(
            f"error: entry must be exactly one non-blank line, "
            f"found {len(lines)} in {source}",
            file=sys.stderr,
        )
        return 1
    text = lines[0]
    if not 1 <= len(text) <= 180:
        print(
            f"error: entry must be 1-180 characters for the gate, "
            f"got {len(text)}: {text!r}",
            file=sys.stderr,
        )
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

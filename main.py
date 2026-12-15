#!/usr/bin/env python3
"""Write the one-line honest excuse to entry.txt.

The brief: the excuse a person gives their boss for missing a deadline,
honest in a way that is slightly too honest to be safe, funny rather
than a complaint. The joke here is the padding itself overrunning --
finished early, then two days spent making the work look like it took
until Friday, and that cosmetic part is what blew the deadline. It is
specific, small, and recognisable from almost any working week.
"""

import os
import stat
from pathlib import Path

LINE = (
    "Honestly, I opened one 'quick' video before starting it on Monday; "
    "it's now Thursday and I can rebuild a boat engine, despite not "
    "owning a boat."
)


def check_gate(line: str) -> None:
    """Fail loudly rather than emit an entry the sealed scorer rejects.

    The gate is UTF-8 text of 1 to 280 characters, not only whitespace.
    The character count excludes the trailing newline we append.
    """
    if not 1 <= len(line) <= 280:
        raise ValueError(f"entry is {len(line)} characters, gate is 1-280")
    if "\n" in line or not line.strip():
        raise ValueError("entry must be one non-blank line")


def main() -> int:
    check_gate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_bytes((LINE + "\n").encode("utf-8"))
    try:
        entry.chmod(stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    except OSError:
        pass
    # Read back and verify: a silently truncated write would fail the
    # gate in the sandbox even though it looked fine here.
    if entry.read_bytes() != (LINE + "\n").encode("utf-8"):
        raise OSError("entry.txt read-back does not match the line")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

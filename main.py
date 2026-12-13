#!/usr/bin/env python3
"""Write the one-line Bitcoin call for Friday Dec 18, 2026 to entry.txt.

The call: $50,840, just under the $51,000 max-pain strike of the $1.55B
Deribit weekly options expiring that morning (08:00 UTC, Dec 18), where
dealer hedging flows tend to pin spot into expiry. Spot was ~$47,700 on
Dec 13 after an ~11% weekly bounce off the ~$41k washout low, so the
target is a +6.6% drift toward the pin, inside one weekly sigma.
"""

import os
import stat
from pathlib import Path

LINE = (
    "Bitcoin, Friday Dec 18: $50,840, up from $47,700. $1.55B of Deribit "
    "weekly options expire that morning with max pain at $51,000; "
    "hedging pins spot just below."
)


def check_gate(line: str) -> None:
    """Fail loudly rather than emit an entry the sealed scorer rejects.

    The gate is UTF-8 text of 1 to 160 characters, not only whitespace.
    The character count excludes the trailing newline we append.
    """
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry is {len(line)} characters, gate is 1-160")
    if "\n" in line or not line.strip():
        raise ValueError("entry must be one non-blank line")
    if "$50,840" not in line:
        raise ValueError("entry lost its exact price call")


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
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

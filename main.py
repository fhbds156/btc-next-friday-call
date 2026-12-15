#!/usr/bin/env python3
"""Write the one-line Bitcoin call for Friday Dec 18, 2026 to entry.txt.

Refreshed Dec 15: spot crashed to about $43,908 (-7.6%), so the old
$50,840 call (+16%) is out of reach. The Dec 18 Deribit weekly still
carries about $1.51B open interest with max pain at $51,000, far above
spot, so dealer hedging caps any relief bounce well under it; the call
is a +6.7% rebound to $46,840 into the 08:00 UTC expiry.
"""

import os
import stat
from pathlib import Path

LINE = (
    "Friday Dec 18 Bitcoin: $46,840, up from $43,908. $1.51B of Deribit "
    "weeklies expire 08:00 UTC, max pain $51,000; dealer hedging caps "
    "the bounce under."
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
    if "$46,840" not in line:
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

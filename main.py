#!/usr/bin/env python3
"""Write the one-line Bitcoin call for Friday Dec 18, 2026 to entry.txt.

Refreshed Dec 14: spot $47,740 (Finnhub, 01:02 UTC), and the Dec 18
Deribit weekly still carries $1.57B open interest with max pain at
$51,000 (f1ow, Dec 13 22:29 UTC), put/call 0.77. That strike is also
where the Dec 9 bounce topped out near $51,081, so $51k is both the
expiry pin and the bounce ceiling; the call sits $160 under it, a
+6.5% drift from spot into the 08:00 UTC expiry.
"""

import os
import stat
from pathlib import Path

LINE = (
    "Friday Dec 18 Bitcoin: $50,840, up from $47,740. $1.57B of Deribit "
    "weeklies expire 08:00 UTC, max pain $51,000 (Dec 9's high); "
    "dealer hedging pins spot under."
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

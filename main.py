#!/usr/bin/env python3
"""BTC Number v2 - one Bitcoin price call for 00:00 UTC on 8 December 2026.

Fresh call built on 6 December morning data: a 27% weekly slide to
$40,833, the lowest since January 2024, flushed leveraged longs and
drove RSI to 15, so cash buyers and covering shorts lift price back
into the $45,500-47,000 shelf, where sellers cap the bounce before
Fed week. Hence $45,800.

This program writes that exact text to /output/entry.txt, and refuses
to write anything the gate would reject (outside 1-280 characters).
"""

from pathlib import Path

ENTRY = (
    "Bitcoin: $45,800 at 00:00 UTC on 8 December 2026. "
    "A 27% weekly slide to $40,833, the lowest since January 2024, "
    "flushed leveraged longs and drove RSI to 15, so buyers and "
    "covering shorts lift price back into the $45,500-47,000 shelf, "
    "where sellers cap the bounce before Fed week."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main():
    if not 1 <= len(ENTRY) <= 280:
        raise ValueError(f"entry is {len(ENTRY)} chars, must be 1-280")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

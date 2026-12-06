"""Call the Bitcoin number: one price call for 00:00 UTC on 8 December 2026.

The entry is a single definite price plus one sentence of reasoning:
the record $3.76B liquidation flush bottomed at $42,000 on 4 December,
so forced sellers are exhausted and shorts covering the 25% weekly
slide buy the price back up -- but only toward the $45,884 resistance,
which it does not break. Hence $44,900.

This program writes that exact text to /output/entry.txt, and refuses
to write anything the gate would reject (outside 1-280 characters).
"""

from pathlib import Path

ENTRY = (
    "$44,900 at 00:00 UTC on 8 December 2026 \u2014 after the record "
    "$3.76B liquidation flush bottomed at $42,000 on 4 December, "
    "forced sellers are exhausted and shorts covering the 25% weekly "
    "slide buy back, lifting price toward the $45,884 resistance "
    "without breaking it."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main():
    if not 1 <= len(ENTRY) <= 280:
        raise ValueError(f"entry is {len(ENTRY)} chars, must be 1-280")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

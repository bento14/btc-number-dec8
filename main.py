#!/usr/bin/env python3
"""Call the Bitcoin number — make.fun entry.

Writes one short BTC price call for 00:00 UTC on 8 December 2026 to
/output/entry.txt: exactly one exact price in USD plus one sentence of
concrete reasoning. Pure stdlib, no network, no secrets, deterministic
output.

Draft (first pass): "$44,900 at 00:00 UTC on 8 December 2026 — the
record $3.76B liquidation flush bottomed at $42,000 on 4 December, and
with forced sellers exhausted, short-covering lifts price back toward
the $45,884 resistance."

Second pass (thinking_revised): the draft named the driver but left
the causal chain loose — who buys, and why the number stops where it
does. Rewritten to name the buyers (shorts covering the 25% weekly
slide), the mechanism (forced sellers exhausted after the flush), and
the cap (lifts toward the $45,884 resistance without breaking it, so
the +~4% move from ~$43,200 fits the reason instead of overshooting
it). Every figure is checkable: $42,000 flush low, $3.76B liquidations,
25% weekly slide, $45,884 resistance.
"""

import os

PRICE = "$44,900"
MOMENT = "at 00:00 UTC on 8 December 2026"
REASON = (
    "after the record $3.76B liquidation flush bottomed at $42,000 on "
    "4 December, forced sellers are exhausted and shorts covering the "
    "25% weekly slide buy back, lifting price toward the $45,884 "
    "resistance without breaking it."
)
ENTRY = f"{PRICE} {MOMENT} \u2014 {REASON}"


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()

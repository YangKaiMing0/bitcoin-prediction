#!/usr/bin/env python3
"""Bitcoin Prediction Price Tomorrow — make.fun entry.

Writes one short Bitcoin price forecast for the close of December 6,
2026 (the day after entries close) to /output/entry.txt.

The forecast is a fixed text: the reasoning is grounded in the market
as of December 4, 2026 — Bitcoin crashed to $50,730 on December 3 on
panic over the NSA post-quantum cryptography warning, then bounced
back above the $52,884 realized price, with spot ETF flows turning
positive again on December 2. The call is a partial retracement of
that panic drop toward the $55,500 reclaim level, and it names the
level that would falsify it: a break back below the $50,730 low.
"""

import os

ENTRY = (
    "Bitcoin closes December 6 at $56,000. "
    "The December 3 crash to $50,730 was panic over the NSA quantum "
    "warning, and buyers stepped in: the bounce reclaimed the $52,884 "
    "realized price. "
    "With ETF flows positive again, the rebound runs past $55,500. "
    "Wrong if $50,730 breaks."
)


def main():
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()

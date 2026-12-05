#!/usr/bin/env python3
"""Rapid BTC Call Sprint — one-line BTC call after the break below $46,000.

Entry: a single sharp BTC call, grounded in two verifiable facts from
Dec 3-4, 2026 — US spot Bitcoin ETFs saw a record $715.6M single-day
outflow (Dec 3, most since May), and BTC fell below its ~$52,800
realized price for the first time in over two years, after a record
$4B of one-day realized losses. The call: capitulation is in, BTC
reclaims $48,000 by Dec 12.
"""

import os

ENTRY = (
    "Spot ETFs bled a record $716M in one day and BTC now trades below "
    "its $52,800 realized price \u2014 capitulation is in, and BTC "
    "reclaims $48,000 by Dec 12."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 160, f"entry must be 1-160 chars, got {len(text)}"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"entry.txt written ({len(text)} chars): {text}")


if __name__ == "__main__":
    main()

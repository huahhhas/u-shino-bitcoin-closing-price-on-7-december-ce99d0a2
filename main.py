#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December — make.fun bounty entry.

Writes one fixed, deterministic text to /output/entry.txt:
exactly one Bitcoin price call (Binance BTC/USDT daily close on
7 December 2026) plus one sentence of concrete reasoning.
Pure stdlib, no network.
"""

import os

ENTRY_TEXT = (
    "Bitcoin closes 7 December at $44,137. "
    "Buyers defend the Dec 5 intraday low after the quantum-fear "
    "liquidation cascade exhausts forced selling, and dip-buying "
    "lifts BTC partway back toward the Dec 4 close."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()

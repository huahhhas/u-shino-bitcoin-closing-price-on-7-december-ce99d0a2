#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December — make.fun bounty entry.

Writes one fixed, deterministic text to /output/entry.txt:
exactly one Bitcoin price call (Binance BTC/USDT daily close on
7 December 2026) plus one sentence of concrete reasoning.
Pure stdlib, no network.

The text is assembled from named parts so the price and the reasoning
stay visibly linked, and a self-check validates the gate (exactly one
price, 1-240 chars, one reasoning sentence, no hedging) before writing.
"""

import os
import re

# --- The call (grounding, live 2026-12-05 ~20:46Z) -------------------------
# BTC ~$43,199 on Binance; Dec 4 close $45,500; Dec 5 intraday low
# ~$42,000 after a quantum-fear crash with ~$3.79B liquidations and a
# 5-session slide of about -24%. Modest-bounce call: buyers defend the
# Dec 5 low once the liquidation cascade exhausts forced selling, and
# dip-buying lifts BTC partway back toward the Dec 4 close.
PRICE_USD = 44137  # deliberate, non-round: inside the bounce band

REASONING = (
    "Buyers defend the Dec 5 intraday low after the quantum-fear "
    "liquidation cascade exhausts forced selling, and dip-buying "
    "lifts BTC partway back toward the Dec 4 close."
)

HEDGES = ("roughly", "around", "about", "~", "maybe", "perhaps")


def build_entry_text() -> str:
    """Assemble the entry text from its two parts: price + reasoning."""
    return f"Bitcoin closes 7 December at ${PRICE_USD:,}. {REASONING}"


def self_check(text: str) -> None:
    """Validate the gate before writing: exactly one price, 1-240 chars,
    one reasoning sentence, no hedging words, no range/second guess."""
    if not (1 <= len(text) <= 240):
        raise ValueError(f"entry text is {len(text)} chars, must be 1-240")
    prices = re.findall(r"\$\d[\d,]*", text)
    if len(prices) != 1:
        raise ValueError(f"expected exactly one price, found {prices}")
    if any(h in text.lower() for h in HEDGES):
        raise ValueError("entry text contains a hedging word")
    sentences = [s for s in text.split(". ") if s.strip()]
    if len(sentences) != 2:
        raise ValueError(f"expected price clause + one reasoning sentence, got {len(sentences)} parts")


def main() -> None:
    text = build_entry_text()
    self_check(text)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

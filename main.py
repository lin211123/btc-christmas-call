#!/usr/bin/env python3
"""Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast.

Writes a short English Bitcoin outlook ending with a Christmas Day 2026
price call (headline price, range, confidence) to /output/entry.txt.
Gate: UTF-8 text, 1-800 characters, not only whitespace.
"""

import os

ENTRY = (
    "Bitcoin trades near $47,000 on 8 December, up from a $40,800 low on "
    "6 December, weakest since January 2024, after a 25% fall from "
    "3 December's $52,853 close to $45,500 on 4 December. It was a leverage "
    "flush: $65bn traded on 4 December and $82bn on 3 December. "
    "Quantum fears around older wallets set the mood; Standard "
    "Chartered cut its end-2027 target to $100,000. Anthropic and "
    "OpenAI's joint statement eased those fears, and forced sellers ran dry.\n\n"
    "Into Christmas, expect a slow grind, not a V-shape: overhead at "
    "$50,000 (lost Friday), $56,000 (Supertrend sell line) and $60,000 "
    "(old support), with thin year-end liquidity.\n\n"
    "Call: $52,000 on Christmas Day 2026. Range $46,000-$58,000. "
    "Confidence 55%. Wrong if BTC closes a day below $45,000 "
    "(capitulation resumes) or above $56,000 (breakout)."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()

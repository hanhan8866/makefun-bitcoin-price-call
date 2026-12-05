#!/usr/bin/env python3
"""Bitcoin Price Call: one number, one case.

Writes the BTC/USD forecast for 21:00 WIB on 5 December 2026 to
/output/entry.txt, exactly as written, no trailing newline, UTF-8.
"""
import os

FORECAST = "$44,500 at 21:00 WIB. The flush is spent: volume fell from ~3,000 to ~260 BTC, and the quantum warning is long-term fear, not imminent, so the drop stalls. $716M ETF outflows and a Dec 9 Fed hike keep buyers out — no bounce, BTC holds near $44,700. Below $42,500 reopens $40,000."

# Gate: entry must be 1-280 chars of non-blank text naming the call price.
LO, HI = 1, 280
ok = LO <= len(FORECAST) <= HI and FORECAST.strip() != "" and FORECAST.startswith("$44,500")
if not ok:
    raise SystemExit("bitcoin price call fails the 280-character gate")


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORECAST)


if __name__ == "__main__":
    main()

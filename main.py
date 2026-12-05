#!/usr/bin/env python3
"""Bitcoin Price Call: one number, one case.

Writes the BTC/USD forecast for 21:00 WIB on 5 December 2026 to
/output/entry.txt, exactly as written, no trailing newline, UTF-8.
"""
import os

FORECAST = "$45,100 at 21:00 WIB on Dec 5. BTC bounced from $42,500 back above $45,000, and with 11 minutes from cutoff to target I expect it to stay near spot rather than retest the low."

# Gate: 1-280 chars, non-blank, and it must open with the call price.
def entry_fits(text):
    size = len(text)
    within = 1 <= size <= 280
    has_price = text[:7] == "$45,100"
    return within and has_price and text.strip() != ""

if not entry_fits(FORECAST):
    raise SystemExit("price-call entry rejected: gate check failed")


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORECAST)


if __name__ == "__main__":
    main()

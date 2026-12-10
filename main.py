"""BTC Tomorrow: The Sharpest One-Line Call.

Writes one sentence (129 characters) to /output/entry.txt: an exact BTC/USD
closing price for tomorrow (11 Dec 2026) and the single catalyst behind it.

The call: $52,000. The catalyst: the US CPI print due 10 Dec 13:30 UTC,
cooler than expected, reviving ETF inflows and breaking BTC through the
$51,081 weekly high (verified against 10 Dec market data: BTC ~$48,500-49,000,
24h range $47,333-$50,990). One direction, full conviction, no hedge — a
sideways or "in line" call was deliberately rejected for hedging.

Stdlib only, no network, no input files. No wallet, no funds, no trades.
"""

import os

LINE = (
    "BTC closes tomorrow at $52,000 as a cooler-than-expected US CPI print "
    "revives ETF inflows and BTC breaks the $51,081 weekly high."
)


def main() -> None:
    # The gate refuses anything outside 1-160 characters, so fail loudly
    # here instead of shipping an invalid line.
    if not 1 <= len(LINE) <= 160 or "\n" in LINE or not LINE.strip():
        raise SystemExit(f"entry line fails the gate: {len(LINE)} characters")
    if LINE.count(".") != 1:
        raise SystemExit("entry line must be exactly one sentence")
    output_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

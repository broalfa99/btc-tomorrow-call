#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins — make.fun entry.

Writes tomorrow's (9 Dec 2026) BTC call to /output/entry.txt.
The call: direction, single key catalyst, exact invalidation level.
Prediction text only — no wallet, no funds, no trades.
"""

import os

CALL = (
    "Tomorrow BTC breaks $50,000 as the Fed's rate cut unleashes "
    "risk-on buying after the $40,864 washout, with the rally running "
    "straight into the round-number magnet. "
    "The call is dead if BTC closes the day below $45,800."
)


def main() -> None:
    text = CALL.strip()
    assert 1 <= len(text) <= 400, f"call must be 1-400 chars, got {len(text)}"
    sentences = [s for s in text.split(". ") if s.strip()]
    assert 1 <= len(sentences) <= 2, f"call must be 1-2 sentences, got {len(sentences)}"
    assert "\n" not in text, "call must be a single block of text"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == text, "round-trip mismatch: file content differs from call"
    print(f"Wrote {len(text)} chars to /output/entry.txt")
    print(text)


if __name__ == "__main__":
    main()

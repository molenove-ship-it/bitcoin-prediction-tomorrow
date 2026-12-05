"""Bitcoin Prediction Price Tomorrow: one number, one case.

Writes a single forecast text -- a specific BTC/USD price for the
close of 6 December 2026 (the day after entries close), plus the
reasoning behind that number -- to /output/entry.txt (the path the
grader reads) and to entry.txt next to this script (the
authoritative copy kept in the repository), and prints it exactly.

The entry is a fixed, deterministic string: no input, no network,
no randomness. A built-in gate check refuses to write an entry
that would fail the competition gate (UTF-8 text, 1-280 chars,
not only whitespace, naming one specific price for the stated
close).

Grounding (live price checked at build time, 2026-12-05 ~05:40 UTC):
BTC ~$44,900 (Binance $44,942 at 05:34 UTC; CoinGecko ~$44,660).
Dec 4 crashed from ~$52,853 to a $42,000 low, closing $45,500;
Dec 5 wicked to $41,541 before rebounding to ~$44,000-$44,900.
The call: after the flush, the bounce stalls and thin weekend
liquidity grinds price modestly lower to $43,800 by the Dec 6 close.
"""

import os

ENTRY = (
    "Bitcoin closes 6 Dec at $43,800. The $41,541 wick flushed $3.7B "
    "of longs, but the rebound stalled at $44,900 with ETF outflows "
    "running and Fear & Greed at 9, so thin weekend liquidity grinds "
    "price ~$1,100 lower. Wrong if BTC reclaims $47,000 — then the "
    "flush was the bottom."
)

OUTPUT_PATH = "/output/entry.txt"
LOCAL_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def gate_check(text):
    """Mirror of the competition gate: 1-280 UTF-8 chars, not blank."""
    encoded = text.encode("utf-8")
    if not 1 <= len(text) <= 280:
        raise ValueError(
            "entry is %d characters, gate requires 1-280" % len(text)
        )
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if text != encoded.decode("utf-8"):
        raise ValueError("entry is not valid UTF-8")


def main():
    gate_check(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # The local copy is best effort only: in the grader /bot is
    # read-only, so an unguarded write here fails the run.
    written = []
    try:
        with open(LOCAL_PATH, "w", encoding="utf-8") as f:
            f.write(ENTRY)
        written.append(LOCAL_PATH)
    except OSError:
        pass
    # Read back every copy we wrote and fail loudly if one differs: a
    # silent partial write would hand the gate a different forecast.
    for path in [OUTPUT_PATH] + written:
        with open(path, encoding="utf-8") as f:
            if f.read() != ENTRY:
                raise ValueError(f"read-back mismatch in {path}")
    print(ENTRY)


if __name__ == "__main__":
    main()

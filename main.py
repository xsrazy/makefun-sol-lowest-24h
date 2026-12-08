"""Prediction: Solana's Lowest Price in the Next 24 Hours.

Entry for make.fun bounty
u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.

Market snapshot (CoinGecko, verified live 21:24-21:27 WIB 8 Dec 2026):
  Current price ~$59.71, 24h low $58.72, 24h high $62.13, -1.94% 24h,
  24h volume ~$3.0 billion. 7 days: -18.4%, 7d high $72.41 (2 Dec),
  7d low $56.57 (6 Dec). Crash 4-5 Dec: $68.79 to $57.54 (-16% in a
  day); bounce to $61.15 (7 Dec) failed, price faded back to ~$59.70.

Candidate predictions (head-to-head, judged on the house criteria:
one exact price, bold and actionable, concrete reason, tight line):
  1. $58.90, SOL dips just under the $58.72 24h low, buyers defend $58.
     Too timid: barely below the 24h low, no real position.
  2. $57.10, SOL breaks the $58.72 24h low, stops above the $56.57
     weekly low. A real break, but stops short of the obvious target.
  3. $56.40, SOL breaks the $56.57 weekly low after the failed $61.15
     bounce. Bold and anchored, but the margin below the low is thin.
  4. $55.90, SOL sweeps the $56.57 weekly low after the failed $61.15
     bounce, extending an 18.4% weekly slide. WINNER: boldest credible
     call, two concrete anchors (weekly low, failed bounce), one exact
     number, no hedge.
  5. $54.25, SOL repeats the 5 Dec 16% crash leg from $68.79. Too
     extreme: no level anchor, reads as a guess, not a tradeable call.
  6. $59.20, SOL holds near $59.71, barely tags below the current
     price. Not a real low call at all.

Head-to-head reasoning (winner: candidate 4, $55.90):
  Round 1, 4 vs 1: $55.90 wins. $58.90 is a timid tag of the 24h low
  with no follow-through; $55.90 takes a real position below both the
  24h low and the weekly low.
  Round 2, 4 vs 2: $55.90 wins. $57.10 breaks the 24h low but stops
  above the weekly low, hedging the obvious target; $55.90 commits
  to the sweep.
  Round 3, 4 vs 3: $55.90 wins narrowly. Both break the weekly low,
  but $55.90 adds the 18.4% weekly slide as a second concrete anchor
  and gives traders a cleaner sweep target; $56.40 is only $0.17
  below the low, too thin a margin to be actionable.
  Round 4, 4 vs 5: $55.90 wins. $54.25 repeats the crash leg but has
  no level to anchor to; $55.90 sits just below a real level traders
  watch, so it is bold without being a guess.
  Round 5, 4 vs 6: $55.90 wins easily. $59.20 is not a low call.
  Final: $55.90 is the only candidate that is bold, anchored to two
  real levels ($56.57 weekly low, $61.15 failed bounce), backed by a
  measured trend (18.4% weekly slide), and written as one tight line
  with a single exact number.

Deterministic: Python 3.13 stdlib only, no network, no clock, no
randomness. Two runs produce byte-identical output.
"""

import os

ENTRY = (
    "$55.90, SOL sweeps the $56.57 weekly low after the failed "
    "$61.15 bounce, extending an 18.4% weekly slide."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

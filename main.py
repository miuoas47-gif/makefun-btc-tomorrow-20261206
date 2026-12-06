#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason.

Entry for make.fun bounty
u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f.

The program writes one short text to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to ./output for local runs): a single exact Bitcoin price
in USD for the Binance BTC/USDT daily close at 00:00 UTC on 7 Dec 2026,
plus one sentence of reasoning. The call is fixed and deterministic:
the same bytes are written on every run, with no network access.

The call, grounded in the market as of 6 Dec 2026:
- BTC traded near $43,600 on Binance after the 4 Dec flash crash to a
  $42,000 low (from ~$60,000 on 2 Dec) and a 5 Dec close of $45,028.
- The daily RSI printed 15.8, the most oversold in years, which
  historically draws dip buyers off a capitulation low.
- US spot Bitcoin ETFs lost a record $715.6M on Thursday 4 Dec, so the
  rebound is capped below the $45,000 level the market just lost.
"""

import os
import sys

ENTRY_TEXT = (
    "$44,150. Bitcoin bounces off the $42,000 flash-crash low as the "
    "daily RSI of 15.8 \u2014 the most oversold in years \u2014 draws dip "
    "buyers, while Thursday\u2019s record $715.6M ETF outflow caps the "
    "rebound below $45,000."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY_TEXT.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())

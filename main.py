#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes a single prediction for tomorrow's Bitcoin price in USD, plus one
sentence of reasoning, to <MAKEFUN_OUTPUT_DIR>/entry.txt (1-280 chars).
No arguments, no network, no randomness: the output is fully deterministic.
"""

import os
import sys

PRICE_USD = 91400
REASON = (
    "Buyers defended the $88,000 level twice this week, and the short-covering "
    "flow into the weekend close should carry Bitcoin higher into tomorrow."
)


def build_entry() -> str:
    return "$%s. %s" % (format(PRICE_USD, ",d"), REASON)


def validate(text: str) -> None:
    """One exact price, one sentence of reasoning, 1-280 chars total."""
    if not 1 <= len(text) <= 280:
        raise ValueError("entry length %d out of range" % len(text))
    if text.count("$") != 2:  # the price and the support level it names
        raise ValueError("entry must name exactly one price and one level")
    if text.count(".") != 2:  # price decimal point is absent; two sentence ends
        raise ValueError("entry must be one price plus one sentence")


def main() -> int:
    text = build_entry()
    validate(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())

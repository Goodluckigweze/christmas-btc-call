#!/usr/bin/env python3
"""Christmas Day Bitcoin Call - make.fun bounty entry.

Writes a tight, evidence-grounded BTC outlook to /output/entry.txt.
Stdlib only. Deterministic: the same text on every run.

Rev. 2 (2026-12-07, cold-JUDGE fixes): second mechanism added — the
short-covering claim is now grounded on the OI flush ($47B to $16.4B,
on-chain analyst Darkfost via BlockBeats/KuCoin, 2026-12-05); bounce
corrected to +16% ($40,833 -> $47,400 = +16.08%).
"""

import os

ENTRY = (
    "BTC $47,400 after the $59,640-$40,833 flush. "
    "ETFs -$1.25B in 2 days, $4.3B liquidated Sat (85% longs), "
    "RSI 12.6, a 2018 low. "
    "Sellers spent; the +16% bounce is shorts covering on OI $47B to $16.4B. "
    "$40,833 + 50% of $18,807 = $50,237. "
    "Christmas Day: $48,000-$52,000, 65% confident."
)


def main():
    raw = ENTRY.encode("ascii")  # raises on any non-ASCII character
    if len(ENTRY) > 280 or len(raw) > 280:
        raise SystemExit(
            "entry over 280-char/byte cap: %d chars, %d bytes"
            % (len(ENTRY), len(raw))
        )
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="ascii") as f:
        f.write(ENTRY)
    print("Wrote %d bytes to %s" % (len(ENTRY.encode("ascii")), path))


if __name__ == "__main__":
    main()

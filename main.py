"""Christmas Day Bitcoin Call: replacement entry.

Writes the forecast text to /output/entry.txt. Standard library only.
"""

import os

ENTRY = (
    "BTC $47,700 Dec 7, up 17% from the Dec 5 low of $40,833, lowest since "
    "Jan 2024. Spot ETFs lost $1.81B in the week to Dec 4, a fourth straight "
    "weekly outflow. Dec 5 liquidations: $4.34B, 85% longs. Sellers are "
    "spent: the flush was leverage, not spot, $349M spot selling vs $8.3B "
    "futures, and the trigger is dead: OpenAI and Anthropic said the quantum "
    "flaws always existed and threaten nobody today. Range $52,000-$58,000, "
    "70% confident. Wrong if spot ETFs lose another $1B in a week or BTC "
    "closes under $40,833. Christmas Day close: $55,000, from $40,833 + 75% "
    "of the $18,807 flush = $54,938."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print("Wrote /output/entry.txt (%d chars)" % len(ENTRY))


if __name__ == "__main__":
    main()

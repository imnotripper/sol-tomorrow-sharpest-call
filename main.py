#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call.

One sentence, one exact SOL/USD call for tomorrow, one catalyst.

Market read (9 Dec 2026, from live quotes at build time):
- SOL ~$62.20, +4% on the day, day range $58.58 - $63.27, prev close $59.70.
- The bounce reclaimed $60 after twice defending the $58.58 low.
- Today's high, $63.27, is the nearest pool of resting stops: shorts
  who sold the breakdown below $59 are trapped under it.

The call: a break of $63.27 forces those shorts to cover, their buy
orders cascade into stops, and momentum chases the breakout toward
$64.50. One level, one day, one mechanism — no hedge, no second catalyst.
"""

import os

# --- market facts observed at build time (9 Dec 2026, ~15:00 UTC) ---
TODAY_HIGH = 63.27      # USD, resting-stop pool above the trapped shorts
TODAY_LOW = 58.58       # USD, defended twice this week
LAST_PRICE = 62.20      # USD, ~+4% on the day
TARGET = 64.50          # USD, tomorrow's call level

CALL = (
    f"SOL hits ${TARGET:.2f} tomorrow as shorts covering above "
    f"today's ${TODAY_HIGH:.2f} high cascade into stops and chase the breakout."
)


def main() -> None:
    assert "\n" not in CALL, "entry must be exactly one line"
    assert 1 <= len(CALL) <= 160, f"entry must be 1-160 chars, got {len(CALL)}"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(CALL)
    print(CALL)


if __name__ == "__main__":
    main()

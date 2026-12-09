#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call.

Writes the entry sentence to /output/entry.txt.

Market read (9 Dec 2026, ~15:00 UTC):
- SOL ~$62.20, +4% on the day; day range $58.58-$63.27; prev close $59.70.
- The bounce reclaimed $60 after twice defending the $58.58 low.
- Shorts who sold the breakdown below $59 are trapped under today's
  $63.27 high, the nearest pool of resting stops.

The call: a break of $63.27 forces those shorts to cover, their buy
orders cascade into stops, and momentum chases the breakout toward
$64.50. One exact level, one day, one catalyst, one direction.
"""

import os
import re

ENTRY = (
    "SOL hits $64.50 tomorrow as shorts covering above today's "
    "$63.27 high cascade into stops and chase the breakout."
)

MIN_CHARS = 1
MAX_CHARS = 160
PRICE_RE = re.compile(r"\$\d+\.\d{2}")


def validate(text: str) -> None:
    """Enforce the competition gate: UTF-8, one line, 1-160 chars."""
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    text.encode("utf-8")  # raises UnicodeEncodeError if not encodable
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(text)}"
        )
    # Judge criterion 1: a complete call needs an exact price, the day,
    # and exactly one sentence carrying a single catalyst.
    if not PRICE_RE.search(text):
        raise ValueError("entry must name an exact $ price target")
    if "tomorrow" not in text.lower():
        raise ValueError("entry must name the day (tomorrow)")
    if text.count(". ") != 0 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> int:
    validate(ENTRY)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {out_path}")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

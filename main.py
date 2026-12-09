#!/usr/bin/env python3
"""eth-tomorrow-dovish-rip: one-line ETH price call for Dec 10.

The entry line is a sharp contrarian long, built to the judge's brief
(direction first, one specific checkable catalyst, one exact invalidation
price, no range, no hedge):

- Direction: long — ETH rips to $1,520 on Dec 10.
- Catalyst: the 4.25% FOMC hike is fully priced in and the dot plot turns
  dovish, snapping oversold RSI 29 higher. The hike lands Dec 9 at 19:00
  UTC; US CPI follows on Dec 10, so the relief move has a full session to
  run. ETH sits near $1,430 after a 12% five-day slide, so the snap-back
  has room to the $1,504 resistance area and the $1,520 call sits just
  above it.
- Invalidation: one exact price — wrong if ETH closes below $1,400.
  That level is consistent with the long: holding above it keeps the
  rebound thesis alive, losing it proves the call wrong.

The program validates the line against the competition's gates (one or
two sentences, at most 240 chars, with a direction, a catalyst and one
exact invalidation price) and writes it to entry.txt.
"""

import os
import re
import sys

ENTRY = (
    "ETH rips to $1,520 on Dec 10: the 4.25% FOMC hike is fully priced in "
    "and the dot plot turns dovish, snapping oversold RSI 29 higher. "
    "Wrong if ETH closes below $1,400."
)


def validate(line: str) -> None:
    """Check the entry line against the competition's gates."""
    if not line.strip():
        raise ValueError("entry line must not be empty")
    if len(line) > 240:
        raise ValueError(f"entry line is {len(line)} chars, over the 240 limit")
    sentences = [s for s in re.split(r"[.!?]\s+(?=[A-Z])", line.strip()) if s]
    # strip any trailing sentence punctuation before counting
    sentences = [re.sub(r"[.!?]+$", "", s) for s in sentences]
    if not 1 <= len(sentences) <= 2:
        raise ValueError(f"entry line must be one or two sentences, got {len(sentences)}")
    lowered = line.lower()
    if not any(word in lowered for word in ("rips", "rises", "falls", "drops", "breaks")):
        raise ValueError("entry line must state a direction")
    if "fomc" not in lowered and "cpi" not in lowered:
        raise ValueError("entry line must name a catalyst")
    if not re.search(r"\$\d[\d,]*", line):
        raise ValueError("entry line must state an exact invalidation price")
    if "wrong if" not in lowered:
        raise ValueError("entry line must state its invalidation condition")


def main() -> int:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"Wrote entry.txt ({len(ENTRY)} chars): {ENTRY}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

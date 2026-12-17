#!/usr/bin/env python3
"""Grandma's funniest one-liner, delivered as one text message."""

from pathlib import Path

# One line, grandma voice: loving, nosy, and absolutely certain soup fixes it.
LINE = (
    "Sweetie, I joined your dating app just to tell everyone "
    "you don't eat enough. Soup Sunday. No swiping. Love, Grandma"
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert "\n" not in LINE
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Write one funny line about deploying code on a Friday.

The joke is a literal trade: a hotfix that only corrects the spelling
of the word "maintenance" buys the whole team an actual weekend of
maintenance. The smallest possible Friday change carries the largest
possible weekend cost, and the payoff word was sitting in the setup
from the first beat.
"""

import os
from pathlib import Path

LINE = (
    "Shipped a Friday hotfix for a typo in 'maintenance' "
    "and bought the whole team a weekend of it."
)


def validate(line: str) -> None:
    """Check the line against the brief before anything is written."""
    assert "\n" not in line, "the entry must be a single line"
    assert 1 <= len(line) <= 140, "the gate allows 1 to 140 characters"
    assert line.strip() == line and line, "no padding, no empty entry"
    # One sentence: a single closing period carries both beats.
    assert line.count(".") == 1 and line.endswith("."), "one sentence"
    # Beat one is the tiny Friday change: a typo fix, nothing more.
    assert line.startswith("Shipped a Friday hotfix for a typo"), "setup"
    # The setup names the word the payoff will cash in.
    assert "in 'maintenance'" in line, "the planted word"
    # Beat two widens the blast radius from the shipper to the team.
    assert "bought the whole team" in line, "blast radius"
    # The payoff lands last and reuses the planted word by reference.
    assert line.endswith("a weekend of it."), "payoff last"
    assert len(line) == 94, "the tightened final length, no drift"
    assert 15 <= len(line.split()) <= 22, "one breath, spoken aloud"


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()

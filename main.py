#!/usr/bin/env python3
"""Write one funny line about deploying code on a Friday.

The pain is personal this time: a one-line receipt fix refunds
every order since 2019, twice, and the person who shipped it
spends his own wedding debugging it on mute. The last two words
are the whole weekend, ruined quietly.
"""

import os
from pathlib import Path

LINE = (
    "Friday's one-line receipt fix refunded every order "
    "since 2019 twice; I debugged it from my own wedding, on mute."
)


def validate(line: str) -> None:
    """Check the line against the brief before anything is written."""
    assert "\n" not in line, "the entry must be a single line"
    assert 1 <= len(line) <= 140, "the gate allows 1 to 140 characters"
    assert line.strip() == line and line, "no padding, no empty entry"
    assert line.count(".") == 1 and line.endswith("."), "one sentence"
    # Beat one is the tiny Friday change: one line, receipts only.
    assert line.startswith("Friday's one-line receipt fix"), "setup"
    # Beat two is the blast radius: years of orders, refunded twice.
    assert "refunded every order since 2019 twice" in line, "blast radius"
    # Beat three is the human cost: his own wedding, and it lands last.
    assert line.endswith("from my own wedding, on mute."), "payoff last"
    assert len(line) == 112, "the tightened final length, no drift"
    assert 16 <= len(line.split()) <= 22, "one breath, spoken aloud"
    # The word wedding appears once: one scene, no second setup.
    assert line.count("wedding") == 1, "one planted wedding"


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()

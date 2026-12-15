#!/usr/bin/env python3
"""Write one funny line about deploying code on a Friday.

The pain is a duplicate that refuses to stay fixed: a Friday repair
for double receipts makes the payment processor refund every order
since 2019, and then, true to the original bug, it does the whole
thing twice. The last word is the callback.
"""

import os
from pathlib import Path

LINE = (
    "Friday I fixed duplicate receipts; by Saturday our payment "
    "processor had refunded every order since 2019, twice."
)


def validate(line: str) -> None:
    """Check the line against the brief before anything is written."""
    assert "\n" not in line, "the entry must be a single line"
    assert 1 <= len(line) <= 140, "the gate allows 1 to 140 characters"
    assert line.strip() == line and line, "no padding, no empty entry"
    assert line.count(".") == 1 and line.endswith("."), "one sentence"
    # Beat one is the small, sensible Friday fix.
    assert line.startswith("Friday I fixed duplicate receipts"), "setup"
    # Beat two escalates past the weekend into years of orders.
    assert "by Saturday" in line, "the weekend is already gone"
    assert "refunded every order since 2019" in line, "blast radius"
    # The payoff reuses the bug: the refund itself is duplicated.
    assert line.endswith(", twice."), "callback last"
    assert len(line) == 112, "the tightened final length, no drift"
    assert 16 <= len(line.split()) <= 22, "one breath, spoken aloud"
    # The word duplicate appears once in the setup and returns as
    # the doubled refund, never as a second setup.
    assert line.count("duplicate") == 1, "one planted duplicate"


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()

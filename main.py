#!/usr/bin/env python3
"""Phone-at-3% entry: a dying phone lists what it managed to save.

Scene: with only 3% battery left, the phone has preserved the
boarding pass and the hotel address — and, uselessly, a photo of
the charger. The owner will soon be staring at one of those three
things in the dark, and it will not be the one that helps.
"""

import os
from pathlib import Path

LINE = "3% left: I saved your boarding pass, hotel address, and a photo of your charger. Guess which one you'll be staring at in the dark."
CAP = 140
PUNCHLINE = "staring at in the dark."


def checked_line() -> str:
    """Validate the cap and the final reveal before publishing."""
    assert len(LINE) <= CAP, f"line is {len(LINE)} chars, cap is {CAP}"
    assert "\n" not in LINE, "entry must stay on one line"
    assert LINE == LINE.strip(), "no padding; battery is too low for it"
    assert LINE.endswith(PUNCHLINE), "the dark must land last"
    return LINE


def main() -> None:
    """Save the line to entry.txt and echo it to stdout."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    text = checked_line()
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()

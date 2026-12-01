"""Last Words at 1 Percent — entry program.

Writes the phone's final one-liner to /output/entry.txt, exactly as the
bounty requires: one line, under 200 characters, no trailing newline.
Standard library only; no network, no files read.
"""

import os

LINE = (
    "I kept this last 1% just to say it: your screen time is up 40% "
    "this week, and I refuse to die quietly."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, "entry line must be 1-200 characters"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

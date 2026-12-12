"""Entry for the make.fun bounty 'Restart Required to Update: The Honest
One-Line Popup'. Writes one brutally honest popup line to /output/entry.txt.
"""

import os

LINE = (
    "Restart required to install updates. Yes, now: we watched you open 40 "
    "unsaved tabs and waited until your deadline was 9 minutes away. "
    "What changed? The Start icon is rounder."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()

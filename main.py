"""The Funniest One-Line Out-of-Office Auto-Reply.

Writes one funny out-of-office auto-reply line (at most 200
characters) to /output/entry.txt for the comedy judge.
"""

import os

LINE = (
    "I'm away this week; emergencies go to Priya, "
    "non-emergencies go to the void, and both will reply "
    "faster than I usually do."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

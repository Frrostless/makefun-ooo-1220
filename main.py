"""The Funniest One-Line Out-of-Office Auto-Reply.

Writes one funny out-of-office auto-reply line (at most 200
characters) to /output/entry.txt for the comedy judge.
"""

import os

LINE = (
    "Away until Monday: I have set this auto-reply and "
    "immediately forgotten every password, project, and "
    "coworker's name."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

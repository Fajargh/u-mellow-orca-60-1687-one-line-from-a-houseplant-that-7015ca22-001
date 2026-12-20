#!/usr/bin/env python3
"""One Line From a Houseplant That Has Given Up — make.fun entry."""

import os

LINE = (
    "I've stopped reaching for the light since the new fern got my "
    "windowsill — water the stick when guests notice."
)


def main() -> None:
    # The gate wants UTF-8 text of 1-160 characters on a single line.
    assert 1 <= len(LINE) <= 160 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()

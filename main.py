"""Writes one funny line about a phone dying at 1% battery to /output/entry.txt."""

import os
import sys

LINE = "At 1% I started my goodbye text and it died after one letter, so Mom got just \"p\" and has now phoned every hospital in town."


def main() -> None:
    path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()

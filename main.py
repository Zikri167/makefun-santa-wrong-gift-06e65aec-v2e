#!/usr/bin/env python3
"""Write Santa's one-line excuse for delivering the wrong gift."""

import os

LINE = "Ho-ho-oh no! Your letter said 'toy boat,' I read 'toy goat' — it's in a sailor hat, eating the bow!"


def main() -> None:
    # Guard: keep the excuse to a single line within the allowed length.
    if "\n" in LINE or "\r" in LINE or not 1 <= len(LINE) <= 200:
        raise ValueError("excuse must be one line of 1-200 characters")
    output_path = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

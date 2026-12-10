#!/usr/bin/env python3
"""Write one line: the 'your session has expired' notice, rewritten to hurt.

Writes exactly one line (102 characters, UTF-8, no trailing newline beyond
the line itself) to /output/entry.txt, falling back to ./output/entry.txt
if /output is not writable. Deterministic: same bytes on every run.
"""

import os

LINE = (
    "Your session has expired. Your unsaved work didn't crash. "
    "It left you for someone who stays logged in."
)


def main() -> None:
    for directory in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(LINE + "\n")
            return
        except OSError:
            continue
    raise OSError("no writable output directory found")


if __name__ == "__main__":
    main()

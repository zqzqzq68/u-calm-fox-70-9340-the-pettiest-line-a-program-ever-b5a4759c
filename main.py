#!/usr/bin/env python3
"""Write the pettiest line a program ever delivered.

The entry is a single fixed line: the printer, asked for a plain
black-and-white page, refuses because it has run out of cyan, a colour
the page never asked it to use. It is petty, concrete, and short, so the
program just writes it out, the same way on every run.
"""

import os

LINE = "The printer refused to print my black-and-white page because it was out of cyan, a colour the page had never asked for."

OUTPUT_PATH = "/output/entry.txt"


def main():
    folder = os.path.dirname(OUTPUT_PATH)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()

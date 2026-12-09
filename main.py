"""Describe Your Cat in One Line -- entry program.

Writes exactly one line (1-140 characters) to /output/entry.txt.
Standard library only; no external dependencies.
"""

import os

LINE = (
    "My orange tabby wakes me at 4 a.m. by sitting on my chest, "
    "then steals my warm chair the moment I get up to feed him."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    line = LINE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 140, "entry must be 1-140 characters"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()

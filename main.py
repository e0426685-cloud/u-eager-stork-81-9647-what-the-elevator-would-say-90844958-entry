"""What the Elevator Would Say - make.fun entry.

Prints a single original one-line joke, spoken in the elevator's own
voice, to stdout and writes the same line to /output/entry.txt.
Python standard library only.
"""

import os
import stat

# The joke is built from two spoken beats, joined into one line.
PARTS = [
    "I carry strangers up and down all day with zero thanks,",
    "and the one time I'm late, I'm suddenly 'out of order'.",
]

LINE = " ".join(PARTS)

# Output location: overridable for local testing, defaults to the
# grader-visible path. The write itself stays deterministic.
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def emit(line: str) -> None:
    """Print the entry and write it to the grader-visible file."""
    print(line)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


def main() -> None:
    assert 1 <= len(LINE) <= 120, f"line is {len(LINE)} chars, must be 1-120"
    assert LINE.strip() == LINE and "\n" not in LINE, "entry must be one line"
    emit(LINE)


if __name__ == "__main__":
    main()

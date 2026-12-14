"""The Honest Excuse — make.fun entry.

One line: the excuse a person gives their boss for missing a deadline,
honest in a way slightly too honest to be safe. Three-beat scene:
Tuesday beautifying, Wednesday admiring, Thursday discovering the
numbers were from March.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

ENTRY = (
    "I missed the deadline because I spent Tuesday making the spreadsheet "
    "beautiful, Wednesday admiring it, and Thursday learning its numbers "
    "were from March."
)


def main():
    # Gate discipline: one line, comfortably inside the presumed limit,
    # never sitting exactly at it.
    assert "\n" not in ENTRY
    assert 140 <= len(ENTRY) <= 157, len(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    # Read back what the grader will read.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        assert f.read().strip() == ENTRY


if __name__ == "__main__":
    main()

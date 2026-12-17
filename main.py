"""Your Pillow Texts You at Midnight — one funny line, written to /output/entry.txt.

The entry is the midnight text a pillow sends the person sleeping on it:
a single line of at most 140 characters, ending with a period.
"""

import os

ENTRY = "You rehearsed quitting your job into me all night, got to 'per my last email,' and fell asleep mid-threat."


def main() -> None:
    assert 1 <= len(ENTRY) <= 140 and ENTRY.endswith(".")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

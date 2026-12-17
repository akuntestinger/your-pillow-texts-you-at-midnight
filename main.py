"""Your Pillow Texts You at Midnight — one funny line, written to /output/entry.txt."""

import os

ENTRY = "You rehearsed quitting your job into me all night, got to 'per my last email,' and fell asleep mid-threat."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

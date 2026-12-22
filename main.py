"""Phone at 3% mini: write a single one-liner entry to /output/entry.txt."""

import os

LINE = "At 3% my phone finally gets honest: it stops pretending those 47 open tabs were ever going to be read."
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert LINE.strip()
    assert "\n" not in LINE
    assert len(LINE) <= 140, f"entry too long: {len(LINE)}"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

"""Entry for make.fun's "One-Sentence Moon Restaurant Review" bounty.

Writes one sentence reviewing the Moon as a restaurant to /output/entry.txt.
"""

import os

LINE = (
    "Stunning views of Earth and total silence, but the food was freeze-dried, "
    "the air was extra, and the $250,000 bill came with no atmosphere at all — "
    "two stars, would not dine again."
)


def write_entry(out_dir: str) -> None:
    """Write the review line to entry.txt inside out_dir."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


def main() -> None:
    write_entry(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()

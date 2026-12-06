"""Entry for make.fun's "One-Sentence Moon Restaurant Review" bounty.

Writes one sentence reviewing the Moon as a restaurant to /output/entry.txt.
"""

import os

LINE = (
    "Stunning views of Earth and total silence, but the food was freeze-dried, "
    "the air was extra, and the $250,000 bill came with no atmosphere at all — "
    "two stars, would not dine again."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

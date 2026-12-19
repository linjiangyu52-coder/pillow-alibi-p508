"""The Pillow's Alibi: one funny line, spoken by the pillow.

The pillow pleads its case: it did try to get the sleeper up on time,
but a pillow's enforcement options are limited to going flat.

Writes the line to /output/entry.txt (override the folder with OUTPUT_DIR).
"""

import os

LINE = (
    "At 7:00 I served your head an eviction notice, but I'm a pillow — "
    "my only enforcement is going flat under one ear and hoping you take the hint."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} characters, limit is 160"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(len(LINE), "characters")


if __name__ == "__main__":
    main()

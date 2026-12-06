"""One Line, No Mercy: Roast Your Codebase.

Writes a single-line roast of a messy codebase to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set). Standard library only,
no network, fully deterministic.
"""

import os

LINE = (
    "Your 4,000-line utils.py has a function called do_stuff_final_v2, "
    "and nobody alive knows what it does \u2014 including the person "
    "who wrote it yesterday."
)


def main() -> None:
    # Gate check: the entry must be a single line of 1-180 characters.
    assert 1 <= len(LINE) <= 180, "entry line out of gate bounds"
    assert "\n" not in LINE, "entry line must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""The 3-Ingredient Home Recipe That Tastes Expensive.

Writes one line (158 characters, at most 160) to /output/entry.txt:
a 3-ingredient home recipe that tastes expensive -- brown butter,
garlic and sourdough, with the trick of browning the butter until
nutty and golden before swirling in smashed garlic.
"""

import os

ENTRY = (
    "Brown butter, garlic, sourdough: melt butter till nutty and golden, "
    "swirl in smashed garlic, drag warm torn bread through it \u2014 "
    "steakhouse flavour for pennies."
)


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {out_path}")


if __name__ == "__main__":
    main()

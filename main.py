#!/usr/bin/env python3
"""One-line Yelp review, spoken by a pack of instant noodles."""

import os

LINE = (
    "★☆☆☆☆ 2:07 a.m.: boiled alive while he told the kettle "
    "'just tonight, then bed' — third night running. "
    "I was meant to be three minutes; he made me a lifestyle."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()

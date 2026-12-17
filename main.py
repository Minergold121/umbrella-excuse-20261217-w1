"""A tiny Python program that writes one funny line in an umbrella's own voice, its excuse for vanishing in the rain, to /output/entry.txt.

The competition gate reads /output/entry.txt and requires UTF-8 text of
1 to 280 characters. This program writes exactly that text there,
creating the output directory first when it does not exist yet.
"""

import os

TEXT = "I didn't vanish, I moved into a taxi: the driver never opens me indoors for luck, stabs me at clouds, or leaves me dripping in a bucket."


def main() -> None:
    assert TEXT == TEXT.strip()
    assert 1 <= len(TEXT) <= 280, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()

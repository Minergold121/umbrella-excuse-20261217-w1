"""An umbrella explains itself, at last.

Umbrellas never get a hearing. They are opened indoors for luck,
pointed at clouds like duelling pistols, then abandoned dripping
in a bucket by the door. No wonder they emigrate to taxis. This
program writes the umbrella's own excuse to /output/entry.txt,
one line, well inside the 280-character gate.
"""

import os

EXCUSE = (
    "I didn't vanish, I moved into a taxi: the driver never opens me "
    "indoors for luck, stabs me at clouds, or leaves me dripping in a bucket."
)


def check_the_grievances() -> None:
    # Three specific mistreatments, one emigration: that is the joke.
    for grievance in ("indoors for luck", "stabs me at clouds", "bucket"):
        assert grievance in EXCUSE
    assert EXCUSE.startswith("I didn't vanish")


def hear_the_umbrella_out() -> None:
    check_the_grievances()
    assert EXCUSE == EXCUSE.strip()
    assert "\n" not in EXCUSE
    assert 1 <= len(EXCUSE) <= 280, len(EXCUSE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as stand:
        stand.write(EXCUSE)


if __name__ == "__main__":
    hear_the_umbrella_out()

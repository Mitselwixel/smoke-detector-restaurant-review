"""Smoke Detector Restaurant Review entry.

Writes one line: a scathing restaurant review of a burnt dinner, told by
the kitchen smoke detector that watched it happen and screamed through it.
"""

import os

REVIEW = (
    "One star: the chicken cremated itself, I screamed for six minutes, "
    "and the cook waved a tea towel at ME like I was the fire."
)


def main() -> None:
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(REVIEW + "\n")


if __name__ == "__main__":
    main()

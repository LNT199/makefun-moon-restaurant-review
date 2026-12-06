"""Moon restaurant review entry for make.fun.

Writes the one-sentence review to /output/entry.txt and prints it.
"""

import os

# The review is assembled from its two halves so the setup and the
# punchline stay easy to adjust independently.
SETUP = (
    "Earthrise was worth four stars, and I would have stayed for a second course "
    "\u2014 until the bill charged my table for the micrometeorite pit in the glass, "
)
PUNCHLINE = (
    "then the ma\u00eetre d' sold me a ticket, one breath of oxygen, "
    "to look through the hole."
)

ENTRY = SETUP + PUNCHLINE


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

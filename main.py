"""One-sentence review of a restaurant on the Moon, for make.fun.

Writes the review to entry.txt in the output directory and prints it.
"""

import os


def load_review():
    return (
        "Earthrise through the crater window was worth four stars, and I would "
        "have stayed for a second course \u2014 until the bill charged my table "
        "for the micrometeorite pit in the glass, then charged me admission to "
        "look through the repair."
    )


def main():
    review = load_review()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(review)
    print(review)


if __name__ == "__main__":
    main()

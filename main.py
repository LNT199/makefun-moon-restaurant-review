"""One-sentence Moon restaurant review for make.fun.

Prints the review and writes it to entry.txt in the output directory.
"""

import os

def build_review():
    """Assemble the one-sentence review from its two halves."""
    praise = (
        "Earthrise through the crater window was worth four stars, and I "
        "would have stayed for a second course"
    )
    complaint = (
        "until the bill charged my table for the micrometeorite pit in the "
        "glass, then the maître d’ sold me a ticket to look "
        "through the hole."
    )
    return praise + " — " + complaint


REVIEW = build_review()


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(REVIEW)
    print(REVIEW)


if __name__ == "__main__":
    main()

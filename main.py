"""Wallet Yelp entry writer.

Strategy: the wallet reviews its owner like a disappointed Yelp customer.
Concrete burdens it carried (rent, ring, an old bus pass, counted ramen
receipts) collide with one extravagant purchase, and the closing line
turns the object itself into the punchline: leather, not a lifestyle.
The star rating, exact numbers, and first-person grievance make the
single line feel lived-in rather than generic.
"""

import os
import sys
from pathlib import Path


ENTRY = (
    "★★☆☆☆ I carried his rent, his ring, a 2019 bus pass and 14 receipts "
    "for 'emergency' ramen; he bought a $189 sword for a game he quit in "
    "March. I am leather, not a lifestyle."
)

MAX_CHARACTERS = 199


def character_count(entry):
    """Count Unicode code points, matching the one-line character limit."""
    return sum(1 for _character in entry)


def validate_star_rating(entry):
    """Require an opening five-glyph Yelp rating made of filled/empty stars."""
    rating = entry[:5]
    if len(rating) != 5 or any(glyph not in "★☆" for glyph in rating):
        raise ValueError("entry must open with a five-star Yelp rating")
    if "★" not in rating or "☆" not in rating:
        raise ValueError("star rating must mix filled and empty stars")
    if len(entry) <= 5 or entry[5] != " ":
        raise ValueError("star rating must be followed by a space")
    return rating


def validate(entry):
    """Return the entry unchanged if it obeys every one-line rule."""
    if not isinstance(entry, str) or not entry.strip():
        raise ValueError("entry must be a non-empty string")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    count = character_count(entry)
    if not 1 <= count <= MAX_CHARACTERS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARACTERS} characters, got {count}"
        )
    for character in entry:
        if ord(character) < 32 or ord(character) == 127:
            raise ValueError("entry must not contain control characters")
    validate_star_rating(entry)
    return entry


def output_path():
    """Resolve entry.txt inside MAKEFUN_OUTPUT_DIR, defaulting to /output."""
    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    directory.mkdir(parents=True, exist_ok=True)
    return directory / "entry.txt"


def main():
    """Validate the entry and write it as UTF-8 with no trailing newline."""
    try:
        entry = validate(ENTRY)
        path = output_path()
        path.write_text(entry, encoding="utf-8")
    except (OSError, ValueError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    print(entry)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

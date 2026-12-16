#!/usr/bin/env python3
"""Write the 2 AM three-ingredient snack recipe to /output/entry.txt.

Gate: UTF-8 text, 1-600 characters, not only white space.
The recipe uses exactly three ingredients, listed once and plainly.
"""

import os
from pathlib import Path

INGREDIENTS = (
    "1 large flour tortilla",
    "1/2 cup shredded mozzarella or cheddar",
    "2 teaspoons chili crisp",
)

ENTRY = """Lace-Edge Chili Cheese Tortilla

Exactly three ingredients:
1. 1 large flour tortilla
2. 1/2 cup shredded mozzarella or cheddar
3. 2 teaspoons chili crisp

Heat a dry nonstick pan over medium heat. Lay in the tortilla, scatter most of the cheese over one half, dot it with the chili crisp, and fold. Sprinkle the rest of the cheese in the pan and set the folded tortilla on it for 45 seconds, until it forms a crisp, lacy cheese shell. Flip for 20 seconds. Eat at once, by hand: shattering salty cheese outside, molten cheese and gentle chili heat inside. One pan, four minutes, no plate needed.
"""


def validate(entry: str) -> None:
    """Check the gate and the exactly-three-ingredients promise."""
    if len(INGREDIENTS) != 3:
        raise ValueError("recipe must use exactly three ingredients")
    if not 1 <= len(entry) <= 600:
        raise ValueError(f"entry is {len(entry)} characters; gate allows 1-600")
    if not entry.strip():
        raise ValueError("entry must not be only white space")
    entry.encode("utf-8")  # raises if the text is not encodable as UTF-8
    for ingredient in INGREDIENTS:
        if ingredient not in entry:
            raise ValueError(f"ingredient missing from entry: {ingredient}")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

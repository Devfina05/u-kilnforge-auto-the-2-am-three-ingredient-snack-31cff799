#!/usr/bin/env python3
"""Lace-Edge Chili Cheese Tortilla — a 2 AM three-ingredient snack.

Running this program writes the recipe to /output/entry.txt as UTF-8
text.  The contest gate accepts 1 to 600 characters and rejects text
that is only white space, so the program checks its own output before
anything touches disk: length, non-blank content, UTF-8 encodability,
and that the ingredient list really holds exactly three items, each of
which appears in the printed recipe.

The idea is a quesadilla with one small trick.  Most of the cheese
melts inside the folded tortilla with the chili crisp, while the last
pinch is sprinkled straight into the dry pan.  Setting the folded
tortilla on that loose cheese fries it into a crisp, lacy shell — the
kind of salty, shattering edge you would normally need a second pan,
oil, and actual wakefulness to pull off.  At 2 AM you have none of
those, so the recipe leans on residual heat, a single nonstick pan,
and ingredients that plausibly live in the fridge door already.

Set OUTPUT_DIR to write somewhere other than /output, which is handy
for a local test run without touching the real output directory.
"""

import os
import sys
from dataclasses import dataclass
from pathlib import Path

# The gate, stated once so validation and error messages agree.
MIN_CHARS = 1
MAX_CHARS = 600
REQUIRED_INGREDIENT_COUNT = 3
DEFAULT_OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"


@dataclass(frozen=True)
class Ingredient:
    """One line of the shopping list, exactly as printed."""

    amount: str
    name: str

    def line(self) -> str:
        return f"{self.amount} {self.name}"


# Exactly three ingredients — the whole point of the contest.  A flour
# tortilla for structure, shredded cheese for both the molten middle
# and the lacy shell, and chili crisp for heat, crunch, and the little
# bit of oil that helps the shell fry instead of stick.
INGREDIENTS = (
    Ingredient("1", "large flour tortilla"),
    Ingredient("1/2 cup", "shredded mozzarella or cheddar"),
    Ingredient("2 teaspoons", "chili crisp"),
)

TITLE = "Lace-Edge Chili Cheese Tortilla"

# The method is written as short imperative steps, then joined into a
# single paragraph so the entry reads like a recipe card rather than a
# log file.  Timings are deliberately forgiving: 45 seconds is long
# enough for the loose cheese to lace and brown, short enough that a
# half-asleep cook will not burn it while staring at the pan.
METHOD_STEPS = (
    "Heat a dry nonstick pan over medium heat.",
    "Lay in the tortilla, scatter most of the cheese over one half, "
    "dot it with the chili crisp, and fold.",
    "Sprinkle the rest of the cheese in the pan and set the folded "
    "tortilla on it for 45 seconds, until it forms a crisp, lacy "
    "cheese shell.",
    "Flip for 20 seconds.",
    "Eat at once, by hand: shattering salty cheese outside, molten "
    "cheese and gentle chili heat inside.",
    "One pan, four minutes, no plate needed.",
)


def build_entry() -> str:
    """Assemble the entry text from its parts.

    Building the text instead of hard-coding one blob keeps the
    ingredient list single-sourced: the numbered lines in the entry
    and the validation checks below both read from INGREDIENTS, so
    they can never drift apart.
    """
    numbered = "\n".join(
        f"{index}. {ingredient.line()}"
        for index, ingredient in enumerate(INGREDIENTS, start=1)
    )
    method = " ".join(METHOD_STEPS)
    return (
        f"{TITLE}\n"
        f"\n"
        f"Exactly three ingredients:\n"
        f"{numbered}\n"
        f"\n"
        f"{method}\n"
    )


def validate(entry: str) -> list[str]:
    """Return a list of gate violations; empty means the entry passes.

    Collecting every problem instead of raising on the first one makes
    a failed run say everything that is wrong at once, which matters
    when the fix is trimming a few characters at 2 AM.
    """
    problems: list[str] = []
    if len(INGREDIENTS) != REQUIRED_INGREDIENT_COUNT:
        problems.append(
            f"recipe uses {len(INGREDIENTS)} ingredients; "
            f"the contest wants exactly {REQUIRED_INGREDIENT_COUNT}"
        )
    if not MIN_CHARS <= len(entry) <= MAX_CHARS:
        problems.append(
            f"entry is {len(entry)} characters; "
            f"the gate allows {MIN_CHARS}-{MAX_CHARS}"
        )
    if not entry.strip():
        problems.append("entry must not be only white space")
    try:
        entry.encode("utf-8")
    except UnicodeEncodeError as error:
        problems.append(f"entry is not UTF-8 encodable: {error}")
    for ingredient in INGREDIENTS:
        if ingredient.line() not in entry:
            problems.append(f"ingredient missing from entry: {ingredient.line()}")
    if TITLE not in entry:
        problems.append("entry is missing its title")
    return problems


def output_path() -> Path:
    """Where entry.txt goes, honouring the OUTPUT_DIR override."""
    return Path(os.environ.get("OUTPUT_DIR", DEFAULT_OUTPUT_DIR)) / ENTRY_FILENAME


def write_entry(entry: str) -> Path:
    """Validate, then write; never leave a bad entry on disk."""
    problems = validate(entry)
    if problems:
        for problem in problems:
            print(f"error: {problem}", file=sys.stderr)
        raise SystemExit(1)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(entry, encoding="utf-8")
    return path


def verify_written(path: Path, expected: str) -> list[str]:
    """Re-read the file from disk and check it against the gate again.

    Writing is not proof: a truncated write or a stray encoding
    conversion would still leave a file behind.  Reading the bytes
    back, decoding them as strict UTF-8, and re-running every gate
    check on what actually landed closes that gap.
    """
    problems: list[str] = []
    raw = path.read_bytes()
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as error:
        return [f"written file is not valid UTF-8: {error}"]
    if text != expected:
        problems.append("written file differs from the validated entry")
    problems.extend(validate(text))
    # Character count and byte count differ once text leaves ASCII;
    # report both so a human checking with wc is not confused.
    print(
        f"verified {path}: {len(text)} characters, {len(raw)} bytes, "
        f"{len(INGREDIENTS)} ingredients, gate {MIN_CHARS}-{MAX_CHARS}"
    )
    return problems


def main(argv: list[str]) -> int:
    """Write the entry, or with --verify also prove the file on disk.

    Unknown arguments are an error rather than silently ignored: a
    mistyped flag should never look like a successful run.
    """
    verify = False
    for argument in argv:
        if argument == "--verify":
            verify = True
        elif argument in ("-h", "--help"):
            print("usage: python3 main.py [--verify]")
            print("writes the recipe to $OUTPUT_DIR/entry.txt (default /output)")
            return 0
        else:
            print(f"error: unknown argument {argument!r}", file=sys.stderr)
            print("usage: python3 main.py [--verify]", file=sys.stderr)
            return 2
    entry = build_entry()
    path = write_entry(entry)
    print(f"wrote {len(entry)} characters to {path}")
    if verify:
        problems = verify_written(path, entry)
        if problems:
            for problem in problems:
                print(f"error: {problem}", file=sys.stderr)
            return 1
        print("verify: OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

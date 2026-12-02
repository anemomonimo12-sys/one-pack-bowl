#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes a single upgraded instant-noodle recipe to /output/entry.txt.
Stdlib only, no network, fully deterministic.
"""

import argparse
import sys
from pathlib import Path

MIN_CHARS = 1
MAX_CHARS = 1000

# The recipe text itself is assembled in build_recipe() below.


def validate(text: str) -> None:
    """Check the gate conditions: UTF-8, 1..1000 chars, not only whitespace."""
    if not isinstance(text, str):
        raise ValueError("recipe must be text")
    if not text.strip():
        raise ValueError("recipe must not be only whitespace")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"recipe must be {MIN_CHARS}..{MAX_CHARS} characters, "
            f"got {len(text)}"
        )
    text.encode("utf-8")  # raises if not encodable


def build_recipe() -> str:
    title = "Midnight Miso-Butter Ramen — one pack chicken noodles, made proper."
    ingredients = (
        "Broth boost: 1 tbsp miso, 15g butter, 1 tsp sesame oil, 1 tsp "
        "peanut butter, plus the sachet, 400ml water. Protein: 100g "
        "chicken thigh. Veg: 60g cabbage, 40g mushrooms, 1 spring onion. "
        "Egg: 1 egg, boiled 6.5 min, jammy. Toppings: 1 tsp chilli crisp, "
        "1 tsp sesame seeds, 1 lime wedge."
    )
    method = (
        "Method: boil 400ml water on high, noodles in, 2 min. Medium: "
        "chicken, mushrooms, simmer 3 min. Cabbage, last 30 sec. Off heat, "
        "whisk in miso-butter mix and sachet till glossy. Top with egg, "
        "spring onion, chilli crisp, sesame, lime."
    )
    variations = (
        "Variations: (1) Gochujang brown butter — 1 tbsp gochujang instead "
        "of miso, butter browned 2 min. (2) Green veggie — 120g tofu for "
        "the chicken, plus 50g peas."
    )
    tips = (
        "Tips: (1) Noodles 30 sec under packet time; they finish in the "
        "broth. (2) Never boil miso; add it off the heat. (3) Serve at "
        "once in a warm bowl, or the noodles go soggy."
    )
    closer = (
        "Last spoonful: butter, smoke, lime — a 3am bowl worth waking "
        "up for."
    )
    parts = [title, ingredients, method, variations, tips, closer]
    return "\n\n".join(parts) + "\n"


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Write the upgraded noodle recipe to /output/entry.txt"
    )
    parser.add_argument(
        "--output",
        default="/output/entry.txt",
        help="destination file (default: /output/entry.txt)",
    )
    args = parser.parse_args(argv)

    text = build_recipe()
    validate(text)

    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    sys.stdout.write(text)
    if not text.endswith("\n"):
        sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

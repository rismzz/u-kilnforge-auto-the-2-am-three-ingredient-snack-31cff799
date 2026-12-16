#!/usr/bin/env python3
"""The 2 AM Three-Ingredient Snack: writes one recipe to entry.txt.

program/v1 gate: UTF-8 text of 1 to 600 characters.
Deterministic, stdlib only, no network, no randomness.
"""

import os

TITLE = "2 AM RAMEN CARBONARA - 3 ingredients, 5 minutes, one pot."
NEED = (
    "You need: 1 pack instant ramen (85 g; seasoning packet saved for "
    "another crime), 1 egg, 40 g grated Parmesan or sharp cheddar."
)
STEP1 = "1. Boil noodles 2 minutes. Save 60 mL hot noodle water, drain."
STEP2 = "2. Off the heat, whisk egg and cheese in the warm pot to a paste."
STEP3 = (
    "3. Add noodles and saved water; toss on lowest heat 30-45 seconds "
    "until glossy and just set. Eat from the pot."
)
WHY = (
    "Salty, silky and cheesy, sauce clinging to springy noodles: "
    "carbonara energy, dorm-room effort, one pot to rinse, back to bed."
)

RECIPE = "\n".join([TITLE, NEED, STEP1, STEP2, STEP3, WHY])

assert 1 <= len(RECIPE) <= 600, f"recipe is {len(RECIPE)} chars"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()

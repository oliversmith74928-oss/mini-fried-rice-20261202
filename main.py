"""Gochujang-Butter Kimchi Fried Rice — entry program.

Writes one complete fried rice recipe (978 characters) to
``<MAKEFUN_OUTPUT_DIR>/entry.txt``. Deterministic: the same text is
written on every run. Only the Python standard library is used, and
the program writes only into the output directory given by the
MAKEFUN_OUTPUT_DIR environment variable (falling back to /output).

The recipe upgrades plain day-old rice with gochujang butter, kimchi,
crispy garlic chips and soft egg ribbons, with exact amounts for the
sauce, protein, vegetables, egg and aromatics, step-by-step cooking
with times and heat levels, two variation ideas, and three tips for
grains that stay separate, smoky and never soggy.
"""

import os

RECIPE = (
    "Gochujang-Butter Kimchi Fried Rice\n"
    "\n"
    "3 cups cold day-old rice. Sauce: 1 tbsp gochujang, 1 tbsp soy sauce, "
    "1 tsp sesame oil, 1 tsp sugar. Protein: 2 eggs, beaten; 1/2 cup diced "
    "spam. Veg: 1/2 cup chopped kimchi, squeezed; 1/3 cup peas; 2 spring "
    "onions. Aromatics: 3 garlic cloves, sliced; 1 tsp grated ginger.\n"
    "\n"
    "Heat wok on max till smoking, 2 min. Add 1 tbsp oil; fry garlic 20 sec "
    "till golden, lift out. Fry spam 2 min till crisp. Push aside; scramble "
    "egg 30 sec to ribbons, remove. Melt 1 tbsp butter; fry kimchi, ginger "
    "1 min. Spread rice in one layer, press, leave 90 sec to char. Drizzle "
    "sauce round the edges, toss 2 min. Fold in egg, peas, onion, garlic "
    "chips; rest 1 min.\n"
    "\n"
    "Variations: mustard greens + lap cheong for kimchi + spam; or fried "
    "egg and chilli crisp on top.\n"
    "\n"
    "Tips: (1) Day-old rice only — fresh rice steams, clumps. (2) Don't "
    "crowd the wok; small batches fry, big ones steam. (3) Sauce round the "
    "edges, never on rice — it caramelises on metal, not in the rice."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()

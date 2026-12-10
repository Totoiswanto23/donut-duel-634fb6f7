"""Donut Duel entry: writes one classic glazed yeast donut recipe to /output/entry.txt."""

import os

RECIPE = """Cinnamon-Sugar Yeast Donuts
Dough: 500g bread flour, 60g sugar, 7g instant yeast, 10g salt, 250ml warm milk (40C), 2 eggs, 60g soft butter. Topping: 100g caster sugar + 2 tsp cinnamon; glaze: 150g icing sugar, 3 tbsp milk, 1 tsp vanilla.
1. Mix flour, sugar, yeast, salt; add milk and eggs, knead 8 min until smooth. 2. Knead in butter 3 min; rest 10 min. 3. Roll 1.5cm thick, cut 8cm rings, rest 45 min until doubled. 4. Fry in 175C oil 60-90 sec per side until golden; drain 1 min. 5. Toss warm donuts in cinnamon sugar, or dip in glaze; serve warm."""

# The sealed scorer gates the entry at 1-1000 characters: fail loudly
# here rather than submitting an over-long recipe.
assert 1 <= len(RECIPE) <= 1000, f"recipe is {len(RECIPE)} chars, gate is 1-1000"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()

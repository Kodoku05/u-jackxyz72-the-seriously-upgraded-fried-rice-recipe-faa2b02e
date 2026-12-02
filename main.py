"""Write the competition's single recipe using only the standard library."""

import os
from pathlib import Path


RECIPE = """Golden-shard miso fried rice (2)
300g plain chilled day-old rice. Mix 2 tsp white miso, 1 tsp soy, 2 tsp mirin; reserve 1 tsp black vinegar. Dice 100g boneless chicken thigh 1cm; beat 1 egg. Chop 1 shallot, 1 garlic clove, 1 tsp ginger, 2 scallions. 30g each thawed peas and sweetcorn, 1 tsp mild chilli crisp, 1 tbsp neutral oil.
1. Heat wok medium-high; add 1 tsp oil, egg. Swirl 30s; remove, slice into ribbons.
2. High heat: add 1 tsp oil, press 100g rice flat. Leave 3 min until crisp-gold; remove in shards.
3. Add last 1 tsp oil, chicken; fry 5 min to 74C inside. Medium heat: add shallot, garlic, ginger, scallion whites; stir 1 min.
4. High heat: add veg, fry 1 min; add remaining rice, toss 2 min. Add sauce, toss 30s to glaze. Off heat add vinegar, egg, chilli crisp, greens; fold shards into tender rice.
Variations: swap chicken for 100g firm tofu; swap peas for 30g diced pepper.
Tips: crumble cold rice first; pat veg dry; fry uncovered in a wide, hot wok for smoky grains.
"""


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()

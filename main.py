"""One Pack, One Seriously Upgraded Bowl — entry writer (v1).

Writes the upgraded instant-noodle recipe to /output/entry.txt.
Stdlib only. Deterministic.
"""

import os

ENTRY = """ONE-PACK MISO-PEANUT RAMEN
Broth boost: 1 tsp white miso, 1 tbsp smooth peanut butter, 1 tsp soy sauce, 1 tsp rice vinegar, 1 tsp chilli crisp, 1/2 tsp sesame oil.
Protein: 60g sliced chicken breast (or firm tofu). Veg: 40g shredded carrot, 30g sliced spring onion, 30g spinach. Egg: 1 large, soft-boiled 6.5 min. Toppings: 1 tsp toasted sesame seeds, lime wedge.
Cook: boil 500ml water, medium-high. Whisk in seasoning sachet + miso + peanut butter, 30 sec. Add chicken, simmer 2 min. Add noodles, cook 2 min, stirring. Add carrot + spinach, 30 sec. Off heat, rest 1 min. Bowl it, halve egg on top, scatter spring onion + sesame, squeeze lime.
Variations: (1) Tom yum: swap miso for 1 tbsp tom yum paste + extra lime. (2) Veggie: swap chicken for 80g mushrooms + 1 tsp smoked paprika.
Tips: (1) Cook noodles in the boosted broth, not plain water. (2) Stop at 2 min - noodles finish in the hot bowl, never soggy. (3) Lime last, off heat: acid stays bright, not flat.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()

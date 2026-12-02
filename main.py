#!/usr/bin/env python3
"""Gochujang Carbonara Ramen: one pack of instant noodles, upgraded.

Writes the complete recipe to /output/entry.txt. Deterministic:
no randomness, no time, no network, no file reads.
"""

import os

ENTRY = """Gochujang Carbonara Ramen

Boil 1 pack chicken ramen in 500 ml water for 3 minutes with half the seasoning sachet; save 60 ml of the cooking water. Fry 2 rashers streaky bacon, chopped, in a dry pan over medium heat for 4 minutes until crisp; set aside. Boil 1 egg for 6.5 minutes, peel and halve. Off the heat, whisk 1 tbsp gochujang, 1 tsp soy sauce, 1 tsp rice vinegar, 1 minced garlic clove, 25 g parmesan, 1 egg yolk and the hot cooking water into a glossy sauce, then toss in the drained noodles, bacon, 2 tbsp spring onions and 40 g frozen peas. Serve at once, topped with the halved egg, 1 tsp chilli crisp and 1 tsp toasted sesame seeds.

Variations: vegetarian, swap bacon for 60 g pan-fried mushrooms plus 1 tsp white miso; extra hot, whisk 1 tsp chilli crisp into the sauce with a pinch of flakes.

Tips: never cook the sauce on the heat or the yolk scrambles; save the starchy water, it makes the sauce cling; eat within 2 minutes, before the sauce thickens and the noodles go soggy."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()

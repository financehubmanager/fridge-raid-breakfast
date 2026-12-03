"""Fridge Raid Breakfast entry program.

Writes one recipe text to /output/entry.txt.
Deterministic, stdlib only, no network / clock / random / env.
"""
import os

ENTRY = """CRACKLING OAT-EGG CAKE - oats pressed in a smoking pan till they crackle, eggs poured over the top.
OATS: 40g rolled oats. EGGS: 2 large. VEG: 80g frozen spinach. YOGURT: 100g Greek yogurt, cold from the fridge. PANTRY: 15ml oil, 1/2 tsp smoked paprika, 1/2 tsp garlic powder, salt, a pinch of chilli flakes, lemon wedge if you have one.
1. Heat oil in one pan on high till it shimmers, 1 min. Scatter oats flat, press down with a spatula, leave 2 min untouched till the edges crackle and brown.
2. Beat eggs with paprika, garlic powder and a pinch of salt; pour over the oats. Drop spinach on top, lid on, 2 min on medium till the eggs set and the spinach wilts.
3. Slide onto a plate and rest 30 sec so the oat base sets. Dollop cold, salty-tangy yogurt over the cracks, scatter chilli flakes, squeeze lemon over if you have it. Eat it hot, fork optional.
Protein: ~28g per serving. One pan, 8 minutes, no washing-up queue."""


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

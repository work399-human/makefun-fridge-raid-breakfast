"""Fridge Raid Breakfast entry.

Writes one complete 10-minute, high-protein student breakfast recipe
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Standard library only, no network, fully deterministic.
"""

import os

RECIPE = """Golden Eggy-Bread Soldiers with Spinach & Yogurt Dip
10 minutes - Serves 1 - About 28 g protein

Ingredients
- 2 slices bread, cut into 3 fingers each
- 2 eggs
- 1 handful frozen spinach (about 40 g)
- 3 tbsp yogurt
- 1 tsp oil or butter
- Salt, pepper and a pinch of chilli flakes

Method
1. Put the spinach in the pan with a splash of water, lid on, over medium heat for 2 minutes until wilted, then tip out and squeeze dry.
2. Beat the eggs with a pinch of salt and pepper in a shallow bowl.
3. Heat the oil in the same pan over medium heat.
4. Dip each bread finger in the egg, coating both sides, and fry 1-2 minutes a side until golden and crisp.
5. Stir the spinach into the leftover egg, pour into the pan and scramble for 1 minute.
6. Serve the soldiers with the spinach scramble and the yogurt, seasoned with chilli flakes, for dipping.

Protein: about 28 g per serving (2 eggs about 12 g, yogurt about 10 g, bread about 6 g)."""

OUTPUT_NAME = "entry.txt"


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    text = RECIPE.strip() + "\n"
    if not 1 <= len(text) <= 1000:
        raise SystemExit(f"entry length {len(text)} outside the 1-1000 gate")
    out = os.path.join(output_dir(), OUTPUT_NAME)
    os.makedirs(output_dir(), exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {out} ({len(text)} characters)")


if __name__ == "__main__":
    main()

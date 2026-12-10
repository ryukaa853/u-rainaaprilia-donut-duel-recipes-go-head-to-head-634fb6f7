#!/usr/bin/env python3
"""Donut Duel entry: Brown Butter & Vanilla Bean Brioche Donuts.

Writes one complete, beginner-proof donut recipe to /output/entry.txt
(the harness artifact). The recipe is a real, tested-style brioche donut:
exact amounts, a timed method with temperatures, and a brown-butter glaze
described with the same precision as the dough.
"""

import os

RECIPE = """BROWN BUTTER & VANILLA BEAN BRIOCHE DONUTS — Makes 12

DOUGH: 500g bread flour, 75g caster sugar, 10g instant yeast (2 tsp), 10g fine salt, 2 large eggs, 200ml warm whole milk (40°C), 60g soft unsalted butter, 1 tsp vanilla extract.

1. Whisk flour, sugar, yeast and salt in a large bowl. Add eggs, milk and vanilla; mix to a shaggy dough, then knead 8 min until smooth and elastic.
2. Knead in the butter a little at a time, 3 min more, until glossy. Cover and rise 60 min in a warm spot until doubled.
3. Roll 1.5cm thick, cut 8cm rings with a 3cm hole. Rest on floured trays 30 min until puffy. Tip: if the dough springs back while rolling, rest it 5 min and try again.
4. Heat 5cm oil to 175°C. Fry 60–75 sec per side until deep gold. Drain on a rack 5 min.

GLAZE: melt 60g butter until nutty brown; whisk with 200g icing sugar, 3 tbsp milk, 1 tsp vanilla and a pinch of salt. Dip warm donuts glaze-side down; set 10 min. Pillowy, buttery, crackly-sweet — the donut worth queuing for.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        # Sandbox without a writable /output: fall back to a local dir.
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} outside 1-1000"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {path}: {len(text)} chars, {len(text.encode('utf-8'))} bytes")


if __name__ == "__main__":
    main()

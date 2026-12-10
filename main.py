import os

RECIPE = """Classic Glazed Yeast Donuts (makes 12)

Dough: 500g bread flour, 10g instant yeast, 60g sugar, 8g salt, 2 eggs (100g), 240ml whole milk, lukewarm (40C), 60g unsalted butter, softened, 1 tsp vanilla extract.
Glaze: 200g icing sugar, 3 tbsp milk, 1 tsp vanilla extract, pinch of salt.

1. Whisk flour, yeast, sugar and salt. Add eggs, milk and vanilla; knead 8 min until smooth. Knead in butter 5 min until elastic and it passes the windowpane test.
2. Cover and rise 60-90 min in a warm place until doubled.
3. Roll to 1.5cm thick on a floured surface. Cut 12 rings with an 8cm cutter and a 2.5cm hole. Rest 30-40 min until puffy.
4. Heat oil to 175-180C. Fry in batches of 3-4 so the oil stays hot, 60-75 sec per side until golden. Drain on a rack 2 min.
5. Whisk the glaze until smooth; if it thickens, stir in 1 tsp milk at a time. Dip warm donuts twice for a thicker coat, let set 10 min.
6. Eat the same day. Store leftovers in an airtight tin up to 1 day; reheat 10 sec in the microwave."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)

if __name__ == "__main__":
    main()

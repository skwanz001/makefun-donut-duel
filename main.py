"""Donut Duel entry: writes one complete donut recipe to /output/entry.txt.

Stdlib only (os, pathlib) -- the grading sandbox installs nothing.
The recipe is a single fixed text: the gate requires UTF-8 text of
1 to 1000 characters, so the program validates the length before writing.
"""

from pathlib import Path

RECIPE = """Cloud-Crisp Donuts \u2014 1 kg high-protein flour, 28 donuts

Mix 1000 g high-protein flour, 11 g instant yeast, 120 g sugar and 12 g salt. Add 2 eggs and 400 ml warm milk (35\u00b0C); knead 10\u201312 min until smooth. Beat in 80 g soft butter; knead 3 min more. Rest 15 min so strong gluten relaxes.

Cover and proof 60\u201375 min until doubled. Roll 1.5 cm thick, cut 8 cm rings, proof 30\u201340 min until puffy \u2014 a poked dent should spring back slowly.

Fry at 175\u00b0C, 60\u201390 seconds a side, until deep gold. Drain on a rack, never paper.

Glaze 1 \u2014 Vanilla bean: 200 g icing sugar, 3 tbsp milk, vanilla; dip warm; sets glossy. Glaze 2 \u2014 Cinnamon sugar: toss hot donuts in 100 g sugar, 2 tsp cinnamon, a pinch of salt.

Tips: 1) Hold oil at 175\u00b0C with a thermometer \u2014 cool oil soaks in greasy, hot oil burns outside, raw inside. 2) Fry 3\u20134 at a time; crowding drops the temperature and kills the rise. 3) Pull out deep gold, never dark \u2014 over-frying dries high-protein crumb fast; eat the same day."""

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 1000

# Baking math the recipe is built on, checked at runtime so a typo in
# the amounts fails loudly instead of shipping a wrong recipe:
#   flour 1000 g, yeast 11 g (1.1%), sugar 120 g (12%), salt 12 g (1.2%),
#   eggs ~100 g, milk 400 ml, butter 80 g (8%) -> dough ~1723 g.
#   At 60 g a ring that is ~28 donuts, matching the recipe's title.
INGREDIENTS_G = {
    "flour": 1000, "yeast": 11, "sugar": 120, "salt": 12,
    "eggs": 100, "milk": 400, "butter": 80,
}


def check_amounts() -> None:
    """Fail if the recipe's proportions leave the workable range."""
    flour = INGREDIENTS_G["flour"]
    yeast_pct = INGREDIENTS_G["yeast"] / flour
    salt_pct = INGREDIENTS_G["salt"] / flour
    if not 0.005 <= yeast_pct <= 0.02:
        raise SystemExit(f"yeast {yeast_pct:.1%} outside 0.5-2% of flour")
    if not 0.01 <= salt_pct <= 0.02:
        raise SystemExit(f"salt {salt_pct:.1%} outside 1-2% of flour")
    dough = sum(INGREDIENTS_G.values())
    donuts = dough // 60
    if donuts < 25 or donuts > 32:
        raise SystemExit(f"dough {dough} g yields {donuts} donuts, expected ~28")
    for token in ("1000 g", "11 g", "120 g", "12 g", "400 ml", "80 g",
                  "175\u00b0C", "60\u201375 min", "30\u201340 min"):
        if token not in RECIPE:
            raise SystemExit(f"recipe text lost required amount: {token!r}")


def main() -> None:
    check_amounts()
    text = RECIPE.strip() + "\n"
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} chars, gate needs 1-{MAX_CHARS}")
    if not text.strip():
        raise SystemExit("entry is only whitespace")
    text.encode("utf-8")  # raises if not valid UTF-8 text
    out = Path(OUTPUT_PATH)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"wrote {out}: {len(text)} chars, {len(text.encode('utf-8'))} bytes")


if __name__ == "__main__":
    main()

"""Write a luxury vanilla-coffee room scent recipe to the entry output.

The recipe is a toasted whole-bean simmer pot built on an 18-15-5 ratio
(coffee beans, dark brown sugar, cocoa, all in grams). Cracked whole beans
release their aroma slowly, where ground coffee would turn bitter and
dominate; a split vanilla pod leads, and exact small amounts of orange
peel and cardamom lift and warm the blend without overwhelming either
star note. Vanilla extract, if used instead of a pod, goes in off the
heat so its aroma survives.
"""

import os
from pathlib import Path

RECIPE = """Toasted Vanilla Espresso Simmer (18-15-5 ratio)
Need: 750ml water; 18g whole coffee beans, cracked; 1 vanilla pod, split (or 2 tsp extract); 15g dark brown sugar; 5g cocoa powder; 3 orange-peel strips (5cm, no pith); 2 cracked cardamom pods; 1g salt.
1. Toast beans in a dry pan 60 seconds, fragrant, not smoking.
2. Add all but extract to a small pot; bare-simmer (tiny bubbles, never boil).
3. Simmer uncovered 25 minutes; top up 100ml water if below halfway.
4. Stir in extract off heat if using; rest 10 minutes.
Scent: vanilla cream first, then toasted espresso and cocoa, lifted by orange, cardamom a warm whisper; whole beans keep it smooth, never bitter. Room only, never on skin. Refrigerate; re-simmer once within 48 hours, then discard.
"""


def main() -> None:
    """Write the recipe to ENTRY_OUTPUT, or /output/entry.txt by default."""
    output_path = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()

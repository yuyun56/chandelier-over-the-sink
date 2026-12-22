"""Write one short DIY perfume recipe to entry.txt.

An original inspired-by blend built from J'adore's public notes,
sized for a single 10 ml spray bottle a beginner can mix at home.
"""

import os
from pathlib import Path

RECIPE = """Chandelier Over the Sink — original inspired-by J'adore blend (not its formula), one 10 ml spray bottle.
Skin-safe fragrance oils, in drops; use a clean pipette per oil. Top: pear 4, melon 2, magnolia 2, peach 2, mandarin 2, FCF bergamot 2. Heart: jasmine 4, lily-of-the-valley 3, tuberose 2, freesia 2, rose 2, orchid 1, plum 1, violet 1. Base: musk 3, vanilla 2, cedar 2, blackberry 1. Perfumer's alcohol: about 162 drops to fill (200 drops total, ~19% scent).
Mix base first in the bottle and swirl, then heart, then top last so the fruit stays bright. Top up with the alcohol, cap, and shake gently for 30 seconds.
Macerate 14 days in a dark cupboard, shaking daily; sniff on paper at day 7 and wear from day 14. Safety: patch-test one spray inside your elbow and wait 24 hours; skip it if skin reddens or itches. Label it with the date — a pear-jasmine glow over a soft vanilla-musk drydown.
"""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Kitchen Perfumery: Inspired-by Bleu de Chanel — make.fun entry.

Writes one short DIY perfume recipe (1-800 characters, the gate) to
/output/entry.txt. MAKEFUN_OUTPUT_DIR overrides the directory for
local testing; the grader's /output is the default.

The formula is an original inspired-by blend, not the proprietary
one: a 30.0 g batch at 18% strength. Oils total 5.4 g — lemon/mint
top (1.8 g), grapefruit/ginger heart (1.6 g), cedarwood/sandalwood/
incense base (2.0 g) — plus 24.6 g perfumer's alcohol. Every weight
is a multiple of 0.1 g, so a kitchen scale can measure it, and the
base outweighs the top so the woody dry-down anchors the citrus.
"""

import os

# (note, grams) in mixing order: base, heart, then volatile top.
OILS = [
    ("cedarwood", 0.9),
    ("sandalwood", 0.7),
    ("incense", 0.4),
    ("grapefruit", 1.0),
    ("ginger", 0.6),
    ("lemon", 1.2),
    ("mint", 0.6),
]
ALCOHOL_G = 24.6

RECIPE = """Kitchen Bleu, Weighed in Grams (30 g; original, inspired by Bleu de Chanel)
Weigh on a 0.1 g scale into a clean glass bottle:
Top: lemon oil 1.2 g, mint oil 0.6 g.
Heart: grapefruit oil 1.0 g, ginger oil 0.6 g.
Base: cedarwood oil 0.9 g, sandalwood oil 0.7 g, incense oil 0.4 g.
Oils total 5.4 g; add perfumer's alcohol 24.6 g = 30.0 g at 18% strength.
Mixing: add base first, then heart, then top, swirling after each; pour in alcohol last, cap, shake 30 seconds.
Maceration: rest dark and cool 14 days, shaking daily the first week, then leave 2 days undisturbed; decant through a coffee filter into a spray bottle.
Safety: patch-test one drop on your inner elbow and wait 24 hours; skip it if redness or itching appears, and keep it off broken skin and out of direct sun on sprayed skin."""


def main() -> None:
    # Gate and formula checks, mirrored locally so a bad edit fails
    # before submit instead of in the grader.
    assert 1 <= len(RECIPE) + 1 <= 800, "entry outside 1-800 characters"
    oils_g = round(sum(g for _, g in OILS), 1)
    assert oils_g == 5.4, oils_g
    # Pyramid subtotals: the base must outweigh the top so the woody
    # dry-down anchors the citrus, and the heart bridges the two.
    grams = dict(OILS)
    top_g = round(grams["lemon"] + grams["mint"], 1)
    heart_g = round(grams["grapefruit"] + grams["ginger"], 1)
    base_g = round(grams["cedarwood"] + grams["sandalwood"] + grams["incense"], 1)
    assert (top_g, heart_g, base_g) == (1.8, 1.6, 2.0), (top_g, heart_g, base_g)
    assert base_g > top_g > heart_g
    assert round(oils_g + ALCOHOL_G, 1) == 30.0
    assert round(oils_g / 30.0, 2) == 0.18, "18% strength"
    for note, grams in OILS:
        assert f"{note} oil {grams:.1f} g" in RECIPE, note
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()

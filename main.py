#!/usr/bin/env python3
"""Write one DIY Baccarat Rouge 540-inspired recipe to /output/entry.txt.

Original inspired-by blend built only from the public note pyramid
(saffron + jasmine top; amberwood + ambergris heart; fir balsam, cedar,
sugar cane, ambroxan, oakmoss base) — not the commercial formula.
A 10 ml batch at 20% load: 2.00 ml of concentrate (mostly ready-made
10% dilutions, so every amount is a measurable volume at home, plus
neat cedarwood oil) topped with 8.00 ml perfumer's alcohol.
"""

import os

RECIPE = """BR540-inspired DIY (original, not the commercial formula) - 10ml EDP
Buy 10% dilutions + oils from perfumery suppliers (Perfumer's Apprentice, Pell Wall). 1 drop ~0.05ml.
Top: safraleine (saffron) 10% 0.20ml/4dr; jasmine absolute 10% 0.20/4
Heart: amberwood 10% 0.40/8; ambergris accord 10% 0.20/4
Base: ambroxan 10% 0.50/10; ethyl maltol (sugar-cane sweetness) 10% 0.20/4; cedarwood oil 0.15/3; fir balsam 10% 0.10/2; low-atranol oakmoss 10% 0.05/1
Method: clean glass vial, add base, then heart, then top; swirl 1min. Add 8.0ml perfumer's alcohol (96% ethanol) = 20% wearable EDP; cap, shake 30s. Macerate 21 days cool/dark, shake daily week 1, rest 48h, filter if cloudy, decant to sprayer. Saffron-jasmine sparkle over warm amber, drying sweet-woody (fir, cedar, oakmoss).
Wear/store: 1-2 sprays on pulse points, don't rub. Patch-test inner elbow 24h; skip irritated/broken skin, avoid eyes; flammable, ventilate. Store labelled upright, cool/dark; use in 12 months."""

REQUIRED = [
    "saffron",
    "jasmine",
    "amberwood",
    "ambergris",
    "fir balsam",
    "cedarwood",
    "sugar-cane",
    "ambroxan",
    "oakmoss",
    "Macerate",
    "Patch-test",
]

# Concentrate volumes (ml) exactly as stated in the recipe text; the
# alcohol brings the batch to 10 ml, so 2.00 / 10.00 = 20% EDP load.
CONCENTRATE_ML = {
    "safraleine 10%": 0.20,
    "jasmine absolute 10%": 0.20,
    "amberwood 10%": 0.40,
    "ambergris accord 10%": 0.20,
    "ambroxan 10%": 0.50,
    "ethyl maltol 10%": 0.20,
    "cedarwood oil": 0.15,
    "fir balsam 10%": 0.10,
    "oakmoss 10%": 0.05,
}
ALCOHOL_ML = 8.00


def main() -> None:
    concentrate = round(sum(CONCENTRATE_ML.values()), 2)
    assert concentrate == 2.00, f"concentrate should be 2.00ml, got {concentrate}"
    assert concentrate + ALCOHOL_ML == 10.00, "batch should total 10ml"
    assert concentrate / 10.00 == 0.20, "fragrance load should be 20%"
    text = RECIPE.strip()
    assert 1 <= len(text) <= 1000, f"entry must be 1-1000 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    for term in REQUIRED:
        assert term in text, f"missing required element: {term}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(text)
    print(f"\n[{len(text)} characters]")


if __name__ == "__main__":
    main()

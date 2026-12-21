"""Write a Good Girl inspired-by kitchen perfumery recipe (<=1000 chars).

Stdlib only. The harness reads /output/entry.txt; locally we fall back to
./output/entry.txt when /output is not writable.
"""
import os

RECIPE = """Good Girl-inspired EDP spray (not the original): 30 ml, 24.00 g, 20% fragrance - freeze-thaw chill clarification.
Weigh (0.01 g scale, cosmetic-grade oils): perfumer's alcohol 19.20 g; tuberose 0.96 g; jasmine sambac 0.72 g; almond 0.72 g; coffee 0.72 g; tonka bean 0.72 g; cacao 0.48 g; vanilla 0.48 g.
Bright floral heart, coffee-cacao middle, sweet almond-tonka-vanilla base.
1) Alcohol in glass bottle (1 cm headspace); stir in tonka/vanilla/cacao, then almond/coffee, florals last. Cap; rest dark 48 h.
2) Freeze-thaw: 3 cycles, 8 h freezer + 16 h dark, room temp. While cold after cycle 3, chill-filter via pre-chilled coffee filter into spray bottle. Rest 48 h (7-day cure).
3) 3-strip test: spray 3 strips; smell 0 min (almond/coffee), 30 min (tuberose/jasmine), 240 min (tonka/cacao/vanilla dry-down).
Safety: obey IFRA/skin limits; no food flavouring/pure bitter-almond oil. Patch-test inner elbow 24 h; stop if itchy/red. Flammable: keep from flame/eyes/broken skin; label date."""


def main() -> None:
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 1000, len(text)
    out = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    print(text, end="")
    print(f"[{len(text)} characters]")


if __name__ == "__main__":
    main()

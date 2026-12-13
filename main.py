import os

ENTRY = """Coco-inspired DIY perfume (10 ml spray, beginner)

You need: a clean 10 ml spray bottle, 8 ml plain vodka or perfumer's alcohol, 1 ml distilled water, and essential oils.
Add to the alcohol: 6 drops sweet orange, 4 drops bergamot (top); 5 drops rose, 4 drops jasmine, 3 drops lychee fragrance oil (heart); 4 drops patchouli, 2 drops vetiver, 3 drops vanilla, 2 drops white musk fragrance oil (base).
Shake gently, top up with the water, then rest it in a dark cupboard 7-14 days, shaking daily. Spray on pulse points; it softens beautifully after week one.
Safety: patch-test on your inner arm first and wait 24 hours; never use on broken or irritated skin, keep away from eyes and flames, and stop if it itches. Inspired-by only, not the original."""

print(ENTRY)
try:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
except OSError:
    pass

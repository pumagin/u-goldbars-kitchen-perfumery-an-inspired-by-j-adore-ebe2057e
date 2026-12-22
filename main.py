import os

ENTRY = """Golden Hour Petals — original inspired-by J'adore blend, 15 ml
Use cosmetic fragrance oils/accords, one clean pipette per note. Base: musk 5 drops, vanilla 3, cedar 2, blackberry 1. Heart: jasmine 6, lily-of-the-valley 5, tuberose 4, freesia 3, rose 3, orchid 2, plum 2, violet 1. Top: pear 4, melon 3, magnolia 3, peach 3, mandarin 3, bergamot 4. Add 12 ml perfumer's alcohol.
Mix: Put base drops in a glass bottle and swirl. Add heart, then top, swirling after each so white florals bloom over warm musk. Pour in alcohol, cap, shake 20 seconds, label with the date.
Macerate 14 days in a dark cupboard, shaking daily for week one: juicy pear, melon and citrus settle into jasmine-tuberose-rose, ending soft vanilla-cedar.
Patch test first: dab inner elbow, wait 24 hours; skip if itching, redness or burning occurs, and keep from eyes, broken skin and flames.
"""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()

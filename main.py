import os

# Libre contingency, colder lavender cluster: more citrus sparkle
# up top, cleaner musk base, same exact 20g oils in 80g alcohol,
# and the longer maceration is where the lavender turns silky.
CARD_LINES = [
    "LIBRE-INSPIRED, 100g bottle (original blend, not the proprietary formula)",
    "Top: lavender oil 4g, bergamot oil 2g, mandarin oil 1g, blackcurrant absolute 1g.",
    "Heart: lavender oil 2g, orange blossom absolute 3g, jasmine absolute 1g.",
    "Base: musk (synthetic) 3g, vanilla absolute 1g, cedarwood oil 1g, ambergris accord 1g.",
    "Carrier: perfumer's alcohol 80g. Total oils 20g = 20% strength.",
    "1. Weigh base, heart, then top into clean glass on a 0.01g scale; add alcohol last.",
    "2. Cap, shake 30 seconds, macerate 21 days dark, shaking every 3 days.",
    "3. Rest 48 hours, filter if hazy, bottle. Safety: patch-test 1 spray, wait 24 hours; stop if it itches.",
]
CARD = "\n".join(CARD_LINES)


def main() -> None:
    if not 1 <= len(CARD) <= 800:
        raise ValueError("card must stay under the 800 cap")
    if "20g" not in CARD or "80g" not in CARD:
        raise ValueError("exact 20/80 ratio is the recipe")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(CARD)


if __name__ == "__main__":
    main()

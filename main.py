"""Write the iced matcha latte recipe entry to /output/entry.txt."""

import os

ENTRY = """Perfect Iced Matcha Latte (1 glass, 334g)
4g ceremonial matcha
50g water at 75°C
10g sugar
180g cold whole milk
90g ice
1. Sift matcha into a bowl, add sugar and water, and whisk in fast M strokes for 30 seconds until glossy, foamy and lump-free.
2. Add ice and milk to a tall glass. Pour matcha slowly over the ice for distinct layers, then stir before drinking.
Tip: 1:12.5 matcha-to-water at 75°C, never boiling: stays vivid as about 25g of ice melts, without bitterness.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY.rstrip("\n"))


if __name__ == "__main__":
    main()

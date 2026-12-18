# SPDX-License-Identifier: 0BSD
"""Write the Black Opium-inspired kitchen perfume recipe to /output/entry.txt.

Intent: coffee and vanilla lead at equal weight, white flowers soften the
heart, pear and pink pepper lift the top; every gram kitchen-weighable.
"""

import os

ENTRY = """Black Opium-inspired beginner blend, original interpretation, not the original formula. Makes 30.0g at 15%: 4.5g oils + 25.5g perfumer's alcohol (95%). Cosmetic-grade materials only, not food, juice or brewed coffee.
TOP: pear accord 0.6g, pink pepper oil 0.2g.
HEART: black coffee CO2 extract 1.0g, jasmine absolute 0.5g, orange blossom absolute 0.4g.
BASE: vanilla absolute 1.0g, patchouli oil 0.4g, cedarwood oil 0.4g.
Check: 0.6+0.2+1.0+0.5+0.4+1.0+0.4+0.4=4.5g; 4.5+25.5=30.0g.
Weigh base, heart, then top into a clean glass vial on a 0.1g kitchen scale. Swirl 1 minute, add alcohol, cap, shake 30 seconds. Macerate dark and cool 14 days, shaking gently daily the first week, then rest 48 hours. If cloudy, filter once through paper. Bottle; label name and date.
Safety: patch-test a drop inside the elbow, wait 24 hours; stop if red or itchy. Keep from flame, ventilate, avoid broken skin/eyes, follow suppliers' IFRA/allergen limits."""


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()

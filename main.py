#!/usr/bin/env python3
"""Kitchen Perfumery Black Opium: pear and pink-pepper opening.

Mechanism: the pink pepper is first stirred into the pear accord
until glossy, so the fruity accord coats the spice before it meets
the heavy coffee-vanilla base. Folded into the chilled blend and
capped at once, the coated top lifts first instead of sinking into
the drydown during maceration.

Writes the entry text deterministically to /output/entry.txt
(or to the path in the OUTPUT environment variable, for local tests).
"""

import os

ENTRY = """Kitchen Black Opium - Pear & Pink Pepper
30.00g bottle, 15% scent: 4.50g oils/accords + 25.50g perfumer's alcohol. Coffee CO2 0.90g, vanilla absolute 0.75g, jasmine absolute 0.60g, pear accord 0.60g, orange blossom absolute 0.45g, patchouli 0.45g, cedarwood 0.45g, pink pepper 0.30g.
1) In a clean glass vial, stir coffee, vanilla, patchouli and cedarwood into 20.00g alcohol; seal, keep dark 7 days, shake daily. 2) Add jasmine and orange blossom with the remaining 5.50g alcohol; rest 3 more days. 3) Stir pink pepper into the pear accord until glossy, then fold it into the chilled blend and cap at once: the pear accord coats the spice, shielding the bright top from the heavy coffee base so it lifts first instead of sinking. Rest sealed 7 more days in the dark, then bottle and label; use within 6 months.
Patch-test one drop inside elbow, wait 24h; stop if it stings or reddens. Flammable: keep away from flame and eyes.
"""


def main() -> None:
    path = os.environ.get("OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()

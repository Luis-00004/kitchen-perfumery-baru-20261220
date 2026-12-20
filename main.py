#!/usr/bin/env python3
"""Kitchen Perfumery Black Opium: pear and pink-pepper opening.

Mechanism: base and heart notes macerate in alcohol for 14 days,
then the bright pear and pink pepper go in last for a final 7 days,
so the fresh opening does not fade during the long rest.

Writes the entry text deterministically to /output/entry.txt
(or to the path in the OUTPUT environment variable, for local tests).
"""

import os

ENTRY = """Kitchen Black Opium - Pear & Pink Pepper
30.00g bottle, 15% scent: 4.50g oils/accords + 25.50g perfumer's alcohol. Coffee CO2 0.90g, vanilla absolute 0.75g, jasmine absolute 0.60g, pear accord 0.60g, orange blossom absolute 0.45g, patchouli 0.45g, cedarwood 0.45g, pink pepper 0.30g.
1) In a clean glass bottle, add coffee, vanilla, jasmine, orange blossom, patchouli and cedarwood to the alcohol. Seal and keep in a dark cupboard for 14 days, shaking gently once a week. 2) Add the pear accord and pink pepper last, seal again and rest 7 more days in the dark (3 weeks total). Bright pear and pink pepper go in last because their fresh opening fades if they sit in the mix from day one. 3) Shake, label with the date, and use within 6 months.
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

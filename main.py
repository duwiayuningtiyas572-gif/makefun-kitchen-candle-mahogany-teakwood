#!/usr/bin/env python3
"""Write the Kitchen Candle entry text to the output directory."""

import os
from pathlib import Path

ENTRY = """Mahogany Teakwood-inspired candle: original blend from public notes (rich mahogany, black teakwood, dark oak, frosted lavender), not proprietary.

One 200g candle, 70mm jar: 184g soy container wax + 16g fragrance = 200g, exact 8% load. Tabbed CD-12 cotton wick, 1.4g.

Blend: mahogany 45% (7.2g), black teakwood 35% (5.6g), dark oak 15% (2.4g), frosted lavender 5% (0.8g) = 100% (16.0g). Mahogany/teakwood signature, oak base, lavender cool top lift.

Centre wick in a pre-warmed jar, clip straight. Melt wax bain-marie to 75°C, cool to 65°C, add fragrance, stir slowly for 2 min, pour at 60°C in one steady stream. Cool undisturbed 24h, lid, cure 10 days.

Test-pour 50g first (46g wax + 4g blend). Lavender biting? Swap 0.4g lavender for 0.4g mahogany; totals exact. Stay under wax maker's max load and each oil's IFRA candle limit; below 8%, cut fragrance, add wax gram-for-gram.

Safety: trim wick to 5mm, burn max 4 hours, never unattended.
"""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

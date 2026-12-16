import os
from pathlib import Path

ENTRY = """Mahogany Teakwood Kitchen Candle (inspired-by, not the brand formula)
One 200g candle, 70mm amber jar: 184g soy container wax + 16g fragrance = 200g, exact 8% load. Wick: CD-12 cotton for 70mm, tabbed, 1.4g.
Blend, candle oils by weight: rich mahogany 45% (7.2g), black teakwood 35% (5.6g), dark oak 15% (2.4g), frosted lavender 5% (0.8g) = 100% (16.0g). Mahogany/teakwood signature, oak-dry base, lavender just a cool top lift.
Method: centre wick in warm jar, clip straight. Melt wax bain-marie to 75°C, off heat cool to 65°C, add fragrance, stir slowly 2 min, pour at 60°C in one stream. Cool undisturbed 24h, lid on, cure 10 days.
Maker notes: test-pour 50g first (46g wax + 4g blend). Lavender biting? Swap 0.4g lavender for 0.4g mahogany; totals stay exact. Stay under wax maker's max load and each oil's supplier IFRA candle limit; below 8%, cut fragrance, add wax gram-for-gram.
Safety: trim wick to 5mm before each burn, max 4 hours, never unattended."""


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

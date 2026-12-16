#!/usr/bin/env python3
"""Kitchen Candle entry: write the Mahogany Teakwood-inspired recipe text.

The competition harness runs this program and reads /output/entry.txt.
For local checks the output directory can be overridden with the first
command-line argument or the MAKEFUN_OUTPUT_DIR environment variable.
"""

import os
import sys

ENTRY = """Mahogany Teakwood-Inspired Kitchen Candle (original blend, 216 g pour)
Wax: 200 g soy-coconut wax. Fragrance: 16 g total (8% load) — mahogany 6 g, black teakwood 5 g, dark oak 3 g, frosted lavender 2 g. Wick: one CD-18 cotton wick, centred in a 220 ml heatproof jar (75 mm wide).
1) Stick the wick to the jar base; warm the jar.
2) Melt wax in a double boiler to 75°C, never over direct heat.
3) Off the heat, cool to 65°C, add all 16 g fragrance, stir slowly 2 minutes so the lavender stays a cool top note over the woods.
4) Pour at 58°C, tap out bubbles, hold the wick centred with a clip.
5) Cool undisturbed 24 hours, then cure 14 days before lighting; trim wick to 5 mm.
Safety: burn on a heatproof surface max 4 hours, never unattended or near curtains, children or pets; stop when 10 mm wax remains."""


def output_dir() -> str:
    """First CLI argument wins, then the harness env vars, then /output."""
    if len(sys.argv) > 1 and sys.argv[1]:
        return sys.argv[1]
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return value
    return "/output"


def main() -> None:
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

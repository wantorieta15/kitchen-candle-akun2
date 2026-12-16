# Kitchen Candle — Mahogany Teakwood-Inspired Recipe

Entry for the make.fun bounty "Kitchen Candle: An Inspired-by Mahogany
Teakwood Recipe":
https://make.fun/bounty/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a

`main.py` (Python 3, standard library only) writes the recipe text —
an original inspired-by blend built from the public notes of rich
mahogany, black teakwood, dark oak and frosted lavender — to
`/output/entry.txt`. The recipe is 807 characters, within the
1000-character cap, and gives weighable amounts (200 g soy-coconut wax,
16 g fragrance at an 8% load, one CD-18 cotton wick), short melting,
mixing and pouring steps, a 14-day cure, and a burn-safety note.

Run locally with an output directory override:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/kitchen-candle-out python3 main.py
cat /tmp/kitchen-candle-out/entry.txt
```

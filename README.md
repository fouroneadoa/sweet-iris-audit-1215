# Sweet Iris Audit 10g

[![make.fun · u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)
[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/fouroneadoa/sweet-iris-audit-1215/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/fouroneadoa/sweet-iris-audit-1215/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)

Entry for the make.fun bounty **Kitchen Perfumery: An Inspired-by La Vie Est Belle Recipe**
(`u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b`): one short DIY perfume
recipe built only from the public notes — blackcurrant and pear on top; iris, jasmine
and orange blossom in the heart; praline, vanilla, patchouli and tonka in the base —
with grams, mixing and maceration steps, and a patch-test safety note. It is an
original inspired-by blend, not the proprietary formula.

## Audit

- Fragrance oils: 0.25 + 0.20 + 0.20 + 0.25 + 0.20 + 0.25 + 0.20 + 0.10 + 0.15 = **1.80g**
- Perfumer's alcohol: **8.20g**
- Total: **10.00g**
- TUNE branch (too sweet): praline 0.15g + alcohol 8.30g → still **10.00g**

`main.py` (Python stdlib only) asserts this arithmetic and the 758/800-char count in
`validate()` before writing `entry.txt` to `$MAKEFUN_OUTPUT_DIR`, else `$OUT_DIR`,
else `/output`.

## Run

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).

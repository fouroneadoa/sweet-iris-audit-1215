#!/usr/bin/env python3
"""Sweet Iris Audit 10g — inspired-by DIY perfume recipe (make.fun entry).

Stdlib only. Writes the exact entry text to entry.txt in the output dir.
Audit (L491): fragrance oils sum to 1.80g; + 8.20g perfumer's alcohol
= 10.00g total. The TUNE branch (praline 0.15g + alcohol 8.30g) keeps
the same 10.00g total. Patch-test safety note included; no medical claims.
"""

ENTRY = (
    "SWEET IRIS, INSPIRED-BY \u2014 audit 10.00g: oils 1.80g + perfumer's alcohol 8.20g.\n"
    "TOP: blackcurrant 0.25g, pear 0.20g. HEART: iris 0.20g, jasmine 0.25g, "
    "orange blossom 0.20g. BASE: praline 0.25g, vanilla 0.20g, patchouli 0.10g, "
    "tonka 0.15g. (Use cosmetic fragrance accords/oils.)\n"
    "MIX: 1) Weigh base, heart, then top into a clean glass vial; swirl 30 sec. "
    "2) Add alcohol in 3 pours, swirling 10 sec each. 3) Cap, label/date, "
    "macerate 14 days dark; shake 5 sec daily. 4) Rest 48h, decant to spray "
    "vial, leave sediment.\n"
    "TUNE: too sweet? Remake praline 0.15g + alcohol 8.30g = still 10.00g. "
    "Wear 1-2 sprays.\n"
    "SAFETY: Patch-test 1 drop inner elbow, wait 24h; stop if irritation. "
    "External only; keep from flame/eyes. Inspired by public notes, not the "
    "original formula."
)

# Grams of each fragrance accord/oil, in the order the entry lists them.
OILS_G = {
    "blackcurrant": 0.25,
    "pear": 0.20,
    "iris": 0.20,
    "jasmine": 0.25,
    "orange blossom": 0.20,
    "praline": 0.25,
    "vanilla": 0.20,
    "patchouli": 0.10,
    "tonka": 0.15,
}
ALCOHOL_G = 8.20
# TUNE branch: less praline, more alcohol, same total.
TUNE_PRALINE_G = 0.15
TUNE_ALCOHOL_G = 8.30


def validate() -> None:
    """Assert the audit arithmetic and the 800-char gate before writing."""
    oils = round(sum(OILS_G.values()), 2)
    assert oils == 1.80, f"oils must sum to 1.80g, got {oils:.2f}g"
    total = round(oils + ALCOHOL_G, 2)
    assert total == 10.00, f"total must be 10.00g, got {total:.2f}g"
    tune_oils = round(oils - OILS_G["praline"] + TUNE_PRALINE_G, 2)
    tune_total = round(tune_oils + TUNE_ALCOHOL_G, 2)
    assert tune_total == 10.00, f"tune total must stay 10.00g, got {tune_total:.2f}g"
    assert 1 <= len(ENTRY) <= 800, f"entry must be 1-800 chars, got {len(ENTRY)}"
    assert len(ENTRY) == 758, f"entry recount must be 758 chars, got {len(ENTRY)}"
    assert ENTRY.strip(), "entry must not be only whitespace"
    for name, grams in OILS_G.items():
        assert f"{name} {grams:.2f}g" in ENTRY, f"{name} {grams:.2f}g missing from entry"
    assert "Patch-test" in ENTRY, "patch-test safety note missing"


def main() -> None:
    import os
    from pathlib import Path

    validate()
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUT_DIR")
        or "/output"
    )
    path = Path(out_dir) / "entry.txt"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()

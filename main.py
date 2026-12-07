"""Ayam Betutu — one perfect Indonesian dish.

Writes the recipe as UTF-8 text to $MAKEFUN_OUTPUT_DIR/entry.txt.
Gate (per the competition rules): 1 to 1000 characters, not only
whitespace, no trailing newline.
"""

import os
import sys

ENTRY = """AYAM BETUTU — Bali's banana-leaf chicken. Serves 4; about 2 hours, mostly hands-off.

Bumbu genep paste: 8 shallots, 5 garlic cloves, 3 cm ginger, 3 cm turmeric, 3 cm galangal, 4 candlenuts, 2 lemongrass stalks (white part only), 5 red chillies, 1 tsp shrimp paste, 1 tsp coriander seeds, 1/2 tsp black peppercorns. Pound or blend with a splash of oil until smooth.

Rub the paste over 1 whole chicken (about 1.4 kg), inside and out, with 1 tsp salt. Tuck 2 bay leaves and the lemongrass tops into the cavity. Wrap tightly in banana leaf, then foil, and tie with string.

Steam over medium heat for 90 minutes, until the meat pulls easily from the bone and the juices run clear. Unwrap and roast at 200 C for 15 minutes, until the skin crisps and the edges char lightly.

Rest 10 minutes. The leaf opens on turmeric, lemongrass and woodsmoke; the meat falls off the bone, rich with spice, the skin crackling. Serve with warm rice, sambal matah and cucumber."""

# Gate: the entry must be 1-1000 characters of UTF-8 text, not blank.
assert 1 <= len(ENTRY) <= 1000, f"entry is {len(ENTRY)} chars, must be 1-1000"
assert ENTRY.strip(), "entry must not be only whitespace"
assert not ENTRY.endswith("\n"), "entry must not end with a newline"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Verify what landed on disk matches the gated text exactly.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt on disk differs from ENTRY"
    print(f"wrote {path} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

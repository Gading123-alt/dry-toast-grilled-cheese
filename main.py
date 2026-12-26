"""One-line grilled cheese recipe entry.

Writes the single-sentence recipe to /output/entry.txt.
The trick: dry-toast the inner faces first so the crumb never
steams soggy from the melting cheese. Sharp cheddar carries the
flavour, mozzarella carries the pull, and a thin mayo coat on the
outside browns more evenly than butter at medium-low heat.
"""

import os

ENTRY = (
    "Shattering crust, long pull: dry-toast inner faces of two 12mm "
    "sourdough slices 30 sec, fill 45g grated sharp cheddar + 30g "
    "mozzarella, mayo 5g per outer face, medium-low 3 min per side, "
    "rest 1 min."
)


def main() -> None:
    # Deterministic: the same 198-character sentence on every run.
    assert 1 <= len(ENTRY) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

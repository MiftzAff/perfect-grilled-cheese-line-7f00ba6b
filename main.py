"""One-Line Recipe for the Perfect Grilled Cheese Sandwich.

Writes one line of at most 200 characters to /output/entry.txt: the bread,
the cheese blend, the fat on the crust, the low-and-slow heat, and the one
memorable trick, cookable exactly as written.
"""

from pathlib import Path

# Revision: cold-pan start for even browning, and the trick made explicit —
# stray grated cheese crisps into a lacy skirt around the sandwich.
LINE = (
    "Mayo-butter both outsides of thick sourdough, pile grated sharp "
    "cheddar+Gruyère 2:1 edge-to-edge, start cold pan, low 4 min/side "
    "lidded, rest 1 min; let stray cheese crisp into a lacy skirt."
)


def main() -> None:
    assert len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

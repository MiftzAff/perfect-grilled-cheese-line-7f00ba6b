"""Grate, Steam, Rest — one-line grilled cheese recipe (make.fun push).

Writes the single ≤200-character recipe line to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (or ``/output/entry.txt``).
"""

import os
from pathlib import Path

LINE = (
    "Half-inch sourdough, 1 tsp mayo/outer side; 60g room-temp grated "
    "aged cheddar+Gruyère edge-to-edge + ½ tsp Dijon; medium-low cast "
    "iron, lid 1 min, 3 min/side, rest 60s, cut diagonal."
)


MAX_CHARS = 200

REQUIRED_BEATS = {
    "bread": ("sourdough",),
    "cheese": ("cheddar", "gruyère"),
    "fat": ("mayo",),
    "heat/timing": ("medium-low", "3 min/side"),
    "trick": ("room-temp grated", "lid 1 min", "rest 60s"),
}


def validated_line() -> str:
    assert LINE.strip(), "line must be non-empty"
    assert "\n" not in LINE and "\r" not in LINE, "line must be one line"
    assert len(LINE) <= MAX_CHARS, f"line too long: {len(LINE)} > {MAX_CHARS}"
    lowered = LINE.lower()
    for beat, needles in REQUIRED_BEATS.items():
        for needle in needles:
            assert needle in lowered, f"missing {beat} beat: {needle!r}"
    return LINE


def main() -> None:
    line = validated_line()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()

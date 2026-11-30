"""Cat Hotel Review: One Line, No Mercy.

Writes the arena champion line to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

The line is a one-line hotel review in a cat's voice: the human is
the hotel's turndown service, the bed is the pillows, and the punch
is the cat sleeping on her face. Fair is fair.
"""

import os

ENTRY = (
    "Two stars. Turndown service fluffed my pillows, "
    "then slept in them. I slept on her face. Fair is fair."
)


def main() -> None:
    # Gate: entry.txt must be UTF-8 text of 1 to 159 characters.
    assert 1 <= len(ENTRY) <= 159, len(ENTRY)
    assert "\n" not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()

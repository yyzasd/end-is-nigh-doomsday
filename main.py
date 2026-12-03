#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction.

Writes a single-line doomsday prediction to $MAKEFUN_OUTPUT_DIR/entry.txt.

The joke: March 14 is Pi Day. The world ends the day pi is finally
calculated to its last digit -- the universe runs out of decimals and
rounds itself off. The date and the reason are one idea: pi, Pi Day,
and a universe that can no longer keep its own number going.
"""

import os
import stat

# The entry is a fixed string: the program is fully deterministic, so
# every run produces byte-identical output.
ENTRY = (
    "March 14, 2031: the world ends when pi is finally calculated to its "
    "last digit, and the universe, out of decimals, rounds itself off."
)


def main() -> None:
    # The gate requires 1-200 characters of UTF-8 text; stay well inside it.
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars"
    assert "\n" not in ENTRY, "entry must be a single line"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

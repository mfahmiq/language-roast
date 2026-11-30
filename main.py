#!/usr/bin/env python3
"""One-Line Language Roast entry.

Writes the roast to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
The roast is embedded verbatim below; no network, no file reads,
no secrets. One line, one sentence, 97 characters, punch in the
last two words ("academic discount").
"""

import os

# The entry: a MATLAB roast. The joke is a real, instantly
# recognisable absurdity MATLAB users live with -- every capability
# is a separately licensed toolbox, while the same functionality
# exists free in Python -- and the punch reframes the bill itself
# as the "discount". Language is named up front, the jab is aimed
# at the language (its pricing model), not at its users.
ENTRY = "MATLAB charges you per toolbox for what Python does for free, then calls it an academic discount."


def main():
    """Write ENTRY to <output dir>/entry.txt, one line, UTF-8."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {path} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()

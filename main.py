#!/usr/bin/env python3
"""One-Line Language Roast entry.

Writes the roast to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
The roast is embedded verbatim below; no network, no file reads,
no secrets. One line, one sentence, 97 characters, punch in the
last two words ("academic discount").
"""

import os
import sys

# The entry: a MATLAB roast. The joke is a real, instantly
# recognisable absurdity MATLAB users live with -- every capability
# is a separately licensed toolbox, while the same functionality
# exists free in Python -- and the punch reframes the bill itself
# as the "discount". Language is named up front, the jab is aimed
# at the language (its pricing model), not at its users.
ENTRY = "MATLAB charges you per toolbox for what Python does for free, then calls it an academic discount."

MAX_ENTRY_LENGTH = 280


class EntryError(ValueError):
    """Raised when the roast fails a structural check."""


def _fail(reason):
    raise EntryError(reason)


def check_entry(text):
    """Check the entry is a single non-empty line before writing.

    A one-line roast must be exactly one line: no embedded newline,
    no trailing whitespace, and short enough to read in one breath.
    Raises EntryError on any violation so a bad entry never reaches
    the output file.
    """
    if not text:
        _fail("entry is empty")
    if "\n" in text or "\r" in text:
        _fail("entry must be a single line")
    if text != text.strip():
        _fail("entry has leading or trailing whitespace")
    if "  " in text:
        _fail("entry contains consecutive spaces")
    if len(text) > MAX_ENTRY_LENGTH:
        _fail(f"entry is {len(text)} characters, over the {MAX_ENTRY_LENGTH} limit")
    if not text.endswith("."):
        _fail("entry must end with a full stop")
    return text


def entry_bytes(text):
    """Encode the validated entry as the exact bytes to write."""
    return text.encode("utf-8")


def write_entry(data, output_dir):
    """Write the entry bytes to <output dir>/entry.txt.

    Returns the path written. Writes the bytes verbatim -- no
    trailing newline is added, so the file is exactly the entry.
    """
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)
    return path


def verify_written(path, expected):
    """Read back the file and confirm it is byte-identical to the entry.

    Returns True on a match; raises SystemExit with a clear message
    on any mismatch so a corrupted write is never reported as success.
    """
    with open(path, "rb") as f:
        written = f.read()
    if written != expected:
        print(
            f"ERROR: {path} does not match the entry "
            f"({len(written)} bytes written, {len(expected)} expected)",
            file=sys.stderr,
        )
        raise SystemExit(1)
    return True


def main():
    """Validate, write, then read back and verify the entry."""
    entry = check_entry(ENTRY)
    data = entry_bytes(entry)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = write_entry(data, output_dir)
    verify_written(path, data)
    print(f"Wrote {path} ({len(entry)} characters), verified byte-identical")


if __name__ == "__main__":
    main()

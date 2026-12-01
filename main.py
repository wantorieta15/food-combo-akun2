#!/usr/bin/env python3
"""One-line defense of a weird food combo, for the Make Fun bounty.

The script checks the frozen entry line and writes it to the file
the grader reads: $MAKEFUN_OUTPUT_DIR/entry.txt, or /output when
that variable is not set. It writes nothing else, anywhere.

The code uses only the Python standard library, so grading needs
no third-party package installed.
"""

import hashlib
import os

ENTRY_TEXT = 'Ketchup on scrambled eggs is a peace treaty — the vinegar wakes the yolk, the tomato sweetens the salt, and breakfast finally stops pretending to be boring.'

EXPECTED_SHA256 = "e8078942598c62dd063ecf108bbbf6682e45bcd1d8bfe4c26e61870f70c73f8c"

CHAR_LIMIT = 200


def guard_entry(text):
    """Make sure the text is exactly the one frozen line."""
    if text.count("\n") or text.count("\r"):
        raise ValueError("entry must be a single line")
    if len(text) > CHAR_LIMIT:
        raise ValueError("entry has %d chars, over the %d limit" % (len(text), CHAR_LIMIT))
    fingerprint = hashlib.sha256(text.encode("utf-8")).hexdigest()
    if fingerprint != EXPECTED_SHA256:
        raise ValueError("entry no longer matches its frozen hash: %s" % fingerprint)


def main():
    guard_entry(ENTRY_TEXT)
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(target_dir, exist_ok=True)
    target_path = os.path.join(target_dir, "entry.txt")
    with open(target_path, "w", encoding="utf-8", newline="") as out:
        out.write(ENTRY_TEXT)
    os.chmod(target_path, 0o644)
    print("wrote %s (%d chars)" % (target_path, len(ENTRY_TEXT)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

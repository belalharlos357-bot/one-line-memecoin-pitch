#!/usr/bin/env python3
"""One-Line Memecoin Pitch entry program.

Writes the final one-line pitch to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, default /output). Standard library only.
Competition: u-ninetynine99-n-one-line-memecoin-pitch-49a12b45
Gate: /output/entry.txt must be UTF-8 text of 1 to 160 characters,
not only white space.
"""

import os
import sys

ENTRY_TEXT = (
    "$CONSOLATION: every red candle mints you a sympathy token, so after "
    "30 straight down days you own more of the coin than the dev who dumped it."
)

MIN_CHARS = 1
MAX_CHARS = 160


def gate_errors(text):
    """Return a list of gate violations for text; empty list means valid."""
    errors = []
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        errors.append("text is not encodable as UTF-8")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        errors.append(
            "character count %d outside %d-%d" % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        errors.append("text is blank or whitespace only")
    if "\n" in text or "\r" in text:
        errors.append("text spans more than one line")
    return errors


def write_entry(target, text):
    """Write text to target as UTF-8 bytes with mode 0644."""
    parent = os.path.dirname(target)
    if parent:
        os.makedirs(parent, exist_ok=True)
    data = text.encode("utf-8")
    with open(target, "wb") as handle:
        handle.write(data)
    os.chmod(target, 0o644)


def output_dir():
    """Resolve the output directory.

    MAKEFUN_OUTPUT_DIR wins when set (the scoring harness points it at
    the writable output mount). Otherwise fall back to /output, the
    path the competition gate reads. The module directory is never
    used for output: the scoring sandbox mounts the program read-only.
    """
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return configured
    return "/output"


def entry_path():
    """Absolute path of the entry file inside the output directory."""
    return os.path.join(output_dir(), "entry.txt")


def main():
    target = entry_path()
    problems = gate_errors(ENTRY_TEXT)
    write_entry(target, ENTRY_TEXT)
    if problems:
        for problem in problems:
            print("gate check failed: " + problem, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""The Headline From Crypto's Last Day — make.fun bounty entry.

Writes one newspaper headline, a single line, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The headline: on crypto's final day, the last transaction ever made
is a man sending himself three cents — and paying $47 in network fees
to do it. The network outlived the money; the fees outlived both.
"""

import os
import sys

HEADLINE = "FINAL CRYPTO TRANSACTION: ONE MAN SENDS HIMSELF $0.03, PAYS $47 IN FEES"

MIN_CHARS = 1
MAX_CHARS = 200


def validate(text: str) -> str:
    """The gate: UTF-8 text of 1 to 200 characters, not only whitespace.

    The file holds the headline plus one trailing newline, so validate
    the exact bytes the file will contain, not just the headline.
    """
    stripped = text.strip()
    if not stripped:
        raise ValueError("headline is empty")
    if text.count("\n") > 0:
        raise ValueError("headline must be a single line")
    file_text = text + "\n"
    if not (MIN_CHARS <= len(file_text) <= MAX_CHARS):
        raise ValueError(
            f"file is {len(file_text)} characters, gate allows {MIN_CHARS}-{MAX_CHARS}"
        )
    file_text.encode("utf-8")  # must be valid UTF-8
    return file_text


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    file_text = validate(HEADLINE)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(file_text)
    # Round-trip check: what landed on disk must be exactly what we validated.
    with open(path, "r", encoding="utf-8") as fh:
        on_disk = fh.read()
    if on_disk != file_text:
        raise RuntimeError("entry.txt on disk does not match validated headline")
    print(f"wrote {len(HEADLINE)}-character headline to {path}")
    print(HEADLINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())

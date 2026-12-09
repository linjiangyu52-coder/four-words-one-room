#!/usr/bin/env python3
"""Entry for make.fun "Four Words, One Room: The Line You Said Out Loud".

Writes one line (at most 140 characters) to /output/entry.txt: at most one
sentence of context, then the sentence actually said out loud in the room,
quoted as speech. Nothing else.

Run: python3 main.py
  (or MAKEFUN_OUTPUT_DIR=out python3 main.py to write elsewhere locally)
"""

import os

# One sentence of context: the moment the line escaped.
CONTEXT = "I heard myself say it before I could stop, and the room went quiet."

# The line itself, quoted as speech, exactly as it was said.
LINE = '"Since you asked \u2014 nobody here actually trusts the roadmap."'

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_NAME = "entry.txt"


def build_entry() -> str:
    """Join context and quoted line into the single entry line."""
    text = f"{CONTEXT} {LINE}"
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not (1 <= len(text) <= 140):
        raise ValueError(f"entry is {len(text)} characters, must be 1-140")
    if text.count('"') != 2:
        raise ValueError("entry must hold exactly one quoted line of speech")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    return text


def main() -> None:
    text = build_entry()
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    with open(path, encoding="utf-8") as f:
        back = f.read()
    if back != text:
        raise ValueError("read-back mismatch")
    print(f"wrote {len(text)} characters to {path}")
    print(f"context: {len(CONTEXT)} chars; line: {len(LINE)} chars")
    print(text)


if __name__ == "__main__":
    main()

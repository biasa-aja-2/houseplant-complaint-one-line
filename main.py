"""The Houseplant's Complaint, One Line.

Writes one text message from a thirsty houseplant to its owner, after a
week without water, to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Pure standard library, fully deterministic: the same line every run.
"""

import os
import sys

ENTRY = "Day seven. I've started drinking my own condensation. This is a cry for help, not a lifestyle choice."

MAX_CHARS = 140
MAX_WORDS = 20


def validate(text):
    """Enforce the bounty gate hard; raise ValueError on any violation."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1-140 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text.split()) > MAX_WORDS:
        raise ValueError("entry must be at most 20 words, got %d" % len(text.split()))
    text.encode("utf-8")  # raises UnicodeEncodeError if not encodable
    return text


def main():
    text = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)
    # Round-trip check: what landed on disk must be exactly the validated text.
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != text:
            raise ValueError("written entry does not match validated text")
    return 0


if __name__ == "__main__":
    sys.exit(main())

"""The Funniest Lazy One-Liner: write one lazy joke to entry.txt.

Stdlib only. Writes to MAKEFUN_OUTPUT_DIR first, OUT_DIR as fallback.
The entry is one line, 139 characters, about being lazy.
"""

import os

ENTRY = "I shook my phone through 47 ad breaks today, so my step counter says I walked 9,412 steps and Dr. Patel has signed me up for the March 10K."


def _output_dir():
    """Resolve the grader output dir: MAKEFUN_OUTPUT_DIR, else OUT_DIR."""
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR")
    if not out:
        raise SystemExit("no output dir: set MAKEFUN_OUTPUT_DIR or OUT_DIR")
    return out


def _validate(text):
    """Mirror the sealed gate: 1-200 chars, one line, not only whitespace."""
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text


def _single_line(text):
    """Return the entry with any trailing newline stripped, exactly one line."""
    return _validate(text).rstrip("\n")


def main():
    path = os.path.join(_output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(_single_line(ENTRY))


if __name__ == "__main__":
    main()

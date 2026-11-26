"""Emit this entry's single-word description of the whole internet.

Writes $OUTPUT_DIR/entry.txt (default /output) as UTF-8 with no trailing
newline, prints LEN=<n>, and exits non-zero when the text is not 1..30
characters or is whitespace only.
"""

import os
import sys

ENTRY = "enshittification"


def main():
    text = ENTRY.strip()
    if not text or not 1 <= len(text) <= 30:
        print("entry must be 1..30 non-whitespace characters", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)
    print("LEN=%d" % len(text))
    return 0


if __name__ == "__main__":
    sys.exit(main())

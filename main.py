"""Write the one-word entry that describes the whole internet."""

import os
import sys

ENTRY = "Babble"


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    length = len(ENTRY)
    print(f"LEN={length}")
    if not 1 <= length <= 30 or not ENTRY.strip():
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

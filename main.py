"""Placard from 3026: a museum wall card for a 2026 household object.

Writes one sentence of deadpan curatorial copy to <output>/entry.txt.
Pure Python standard library only.
"""

import os
import sys

# One sentence, flat official curatorial voice, dry and exact.
ENTRY_TEXT = (
    "Television remote control, 2026: a black plastic slab, its buttons "
    "worn smooth by thumbs, that lived between the sofa cushions and was "
    "blamed daily for the household's failure to find anything worth "
    "watching."
)


def output_dir():
    """Honour the output dir the harness passes, defaulting to /output."""
    if len(sys.argv) > 1 and sys.argv[1]:
        return sys.argv[1]
    return os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    # Gate: 1 to 280 characters, not only whitespace. Fail loudly here
    # rather than shipping a file the sealed scorer would refuse.
    if not 1 <= len(ENTRY_TEXT) <= 280 or not ENTRY_TEXT.strip():
        raise SystemExit("entry text fails the 1-280 character gate")
    if ENTRY_TEXT.count(".") != 1 or not ENTRY_TEXT.endswith("."):
        raise SystemExit("entry text must be exactly one sentence")

    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, path)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Checked 47 Times Before Breakfast.

Entry for "The Funniest Thing Your Phone Would Say": one line, in the
phone's own voice, written to entry.txt in the output directory.
"""
import os
from pathlib import Path

# The joke in one line: the phone has counted everything. 47 checks before
# breakfast and 3 ignored calls from mother set up the turn — the battery
# is not the only one feeling drained, and the phone says so itself.
ENTRY = (
    "You checked me 47 times before breakfast, ignored 3 calls from your "
    "mother, and still ask why your battery—and I—feel drained."
)


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

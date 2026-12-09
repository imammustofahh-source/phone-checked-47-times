"""Checked 47 Times Before Breakfast: write the entry line to entry.txt."""
import os
from pathlib import Path

ENTRY = "You checked me 47 times before breakfast, ignored 3 calls from your mother, and still ask why your battery—and I—feel drained."

# The phone speaks in first person: two specific counts (47 checks, 3 ignored
# calls), then the drained twist lands on both battery and phone at the end.
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY, encoding="utf-8")

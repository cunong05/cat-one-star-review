"""One-Star Review, Written by the Cat — entry for make.fun bounty
u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91.

A program (Python 3.13, standard library only) that writes one short
one-star review, in the voice of a house cat, of its owner's
work-from-home setup, to /output/entry.txt.

The review is fixed text: deterministic by construction, so two runs
write the same bytes. Gate: 1 to 130 characters, not only whitespace.

Local run:
  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

REVIEW = (
    "One star. He works from home yet ignores me: "
    "my keyboard naps are meetings, my chair is his. "
    "The dog gets five stars."
)

# The gate counts Unicode code points: 1 to 130, at least one not white.
assert 1 <= len(REVIEW) <= 130, f"review is {len(REVIEW)} characters"
assert REVIEW.strip(), "review must not be only white space"

out_dir = Path(OUTPUT_DIR)
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(REVIEW, encoding="utf-8")
print(f"cat review: {len(REVIEW)} characters, {len(REVIEW.split())} words, "
      f"written to {out_dir / 'entry.txt'}")

"""One-Sentence Moon Restaurant Review.

Entry for make.fun competition
u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba (program/v1).

The program writes exactly one sentence -- a restaurant review of the Moon,
as if just eaten there -- to /output/entry.txt. The sentence carries a
verdict, a complaint, a recommendation, the atmosphere and the bill, in a
single breath of at most 240 characters.
"""

import os
from pathlib import Path

REVIEW = (
    "Four stars: the crater-edge table's Earthrise view justifies the "
    "384,400 km trip, the menu is six courses of dust in fading greys, "
    "and the bill, $12,000 plus a $400 oxygen surcharge, is the heaviest "
    "thing you'll lift all night."
)

MAX_CHARS = 240


def main() -> None:
    text = REVIEW.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"review is {len(text)} chars"
    assert text.count(".") == 1 and text.endswith("."), "must be one sentence"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    # Read back: what the judge sees must be byte-for-byte the review.
    assert target.read_text(encoding="utf-8") == text, "entry.txt mismatch"
    print(text)


if __name__ == "__main__":
    main()

"""Hot Honey Pretzel Dip

Drafts considered included Peanut Butter Cornflake Clusters and Salted
Chocolate Crunch. Hot Honey Pretzel Dip won because it escapes the Greek-yogurt
crowd and gives the cook a signature move with two slow folds.

Revision note: Start with the chili and honey on the bottom so each fold
pulls a ribbon of heat through the cold cheese.
"""

import os
from pathlib import Path


ENTRY = (
    "Stir a pinch of chili flakes into 15g honey. Add 200g cold cottage cheese. "
    "Pull the honey up in two slow folds. Scoop with 20g pretzels. "
    "2 min | ~25g protein."
)
LIMIT = 180


def main() -> None:
    count = len(ENTRY)
    assert count <= LIMIT, f"Entry exceeds the limit by {count - LIMIT} characters"
    assert ENTRY.splitlines() == [ENTRY], "Entry must be a single nonempty line"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")

    print(ENTRY)
    print(f"{count}/{LIMIT} characters. Room for one more pretzel.")


if __name__ == "__main__":
    main()

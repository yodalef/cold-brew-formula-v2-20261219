"""Emit one cold brew concentrate formula for the make.fun entry."""

import os
from pathlib import Path

# Lead with the glass, then the numbers that get you there.
FORMULA = (
    "Bar-strength, zero bite: 120g beans, sea-salt grind, in 960g cold "
    "filtered water; steep 14h chilled, paper-filter, cut 1:2 with water. "
    "Secret: a pinch of salt erases bitterness."
)
CAP = 180


def main() -> None:
    if not 1 <= len(FORMULA) <= CAP:
        raise SystemExit(f"formula is {len(FORMULA)} chars, cap is {CAP}")
    target_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(FORMULA, encoding="utf-8")
    print(len(FORMULA))


if __name__ == "__main__":
    main()

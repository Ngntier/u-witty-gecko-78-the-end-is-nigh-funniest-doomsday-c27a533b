"""One-line doomsday prediction for make.fun's "The End Is Nigh" bounty.

Writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os
from pathlib import Path

LINE = (
    "The world ends on 14 February 2027, when the Earth's core "
    "sends the Sun a Valentine's card and gets left on read."
)


def main() -> None:
    # Fail loudly instead of writing an entry the gate would reject.
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"entry line must be 1-200 chars, got {len(LINE)}")
    if "\n" in LINE:
        raise ValueError("entry line must be a single line")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

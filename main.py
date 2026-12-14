"""We Both Needed It — an alarm clock's one-line excuse."""

import os
from pathlib import Path

LINE = "I rang at seven, you threw me at the wall, and honestly? We both needed the extra hour."


def main() -> None:
    # Gate: one English line, 1-200 characters, no trailing newline added.
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

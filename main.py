"""make.fun entry: One Word From Your Ex.

Writes one word, 11 characters, to entry.txt.
"""

import os
from pathlib import Path

# One word, 11 characters, within the 24 character limit.
# Entry verified locally: entry.txt is exactly 11 bytes, no trailing newline.
# Written with no trailing newline; deterministic, no network.
LINE = "Upgradeable"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

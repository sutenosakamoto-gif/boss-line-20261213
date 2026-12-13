"""Boss one-liner entry: the line you would never send.

Writes the line to /output/entry.txt (program/v1 harness).
Set MAKEFUN_OUTPUT to override the output directory for local runs.
"""

import os
from pathlib import Path

LINE = (
    "You renamed my deck final_v7_REAL, presented it as yours, and told me "
    "to take notes on my own idea — next time, steal the version where I "
    "fixed the typo on slide 3."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

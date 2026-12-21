"""Write one unrepentant cat excuse to the entry file."""

import os
from pathlib import Path


LINE = (
    "Your mug was hogging my sunbeam and acting unbreakable, "
    "so I peer-reviewed it — gravity confirmed it wasn't."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

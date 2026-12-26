"""Emit the one-line ramen recipe; the judge reads entry.txt, not stdout."""

import os
from pathlib import Path


def main() -> None:
    base = Path(__file__).resolve().parent
    text = (base / "line.txt").read_text(encoding="utf-8").strip()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        out = Path(output_dir)
        out.mkdir(parents=True, exist_ok=True)
        (out / "entry.txt").write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()

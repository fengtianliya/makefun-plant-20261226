"""Emit a single UTF-8 contest entry."""
from os import getenv
from pathlib import Path

LINE = 'Your plant sitter watered the plastic fern all week, and when it sprouted I lost the will to live.'

if __name__ == "__main__":
    out = Path(getenv("MAKEFUN_OUTPUT_DIR") or "/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_bytes(LINE.encode("utf-8"))

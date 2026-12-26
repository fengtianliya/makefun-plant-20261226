"""A fern pleads its case after a holiday."""
import os
from pathlib import Path

EXCUSE = "I could've survived your vacation, but then the sitter offered the plastic fern a refill."


def main():
    if len(EXCUSE) > 200 or EXCUSE.count(".") != 1 or len(EXCUSE.splitlines()) != 1:
        raise ValueError("Expected one sentence of at most 200 characters")
    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_bytes(EXCUSE.encode("utf-8"))


if __name__ == "__main__":
    main()

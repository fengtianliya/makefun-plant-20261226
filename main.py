"""A houseplant reports on its vacation care."""
import os
from pathlib import Path

EXCUSE = "You asked four neighbors to water me during your cruise, and by Tuesday my pot had tides."


def main():
    if not EXCUSE.isprintable() or not 1 < len(EXCUSE) <= 200:
        raise ValueError("Expected one printable line of at most 200 characters")
    if not EXCUSE.endswith(".") or sum(EXCUSE.count(c) for c in ".!?") != 1:
        raise ValueError("Expected a single sentence ending in a period")
    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_bytes(EXCUSE.encode("utf-8"))


if __name__ == "__main__":
    main()

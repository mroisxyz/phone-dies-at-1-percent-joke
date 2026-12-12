"""Writes one phone-at-1% joke line (<=140 chars) to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "The last bar at 1% isn't a battery, it's a hostage negotiator: 'Everyone stay calm. "
    "Nobody open the camera.'"
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    joke = ENTRY.strip()
    (out_dir / "entry.txt").write_text(joke, encoding="utf-8")


if __name__ == "__main__":
    main()

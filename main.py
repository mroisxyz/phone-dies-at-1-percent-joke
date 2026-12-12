"""Writes one phone-at-1% joke line (<=140 chars) to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "The last bar at 1% isn't a battery, it's a hostage negotiator: 'Everyone stay calm. "
    "Nobody open the camera.'"
)

MAX_CHARS = 140


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    joke = ENTRY.strip()
    if len(joke) > MAX_CHARS:
        raise SystemExit("entry is %d characters, over the %d gate" % (len(joke), MAX_CHARS))
    (out_dir / "entry.txt").write_text(joke, encoding="utf-8")


if __name__ == "__main__":
    main()

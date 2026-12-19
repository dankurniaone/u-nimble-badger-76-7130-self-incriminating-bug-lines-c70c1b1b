#!/usr/bin/env python3
"""Write one self-incriminating bug-report subject line."""

import os
from pathlib import Path

LINE = (
    "Requesting a 6-minute delay on the 'Make admin' button: "
    "my intern fired me 5 minutes after I clicked it"
)


def candidate_dirs():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        yield Path(env_dir)
    yield Path("/output")
    yield Path("./output")


def main():
    written = []
    for directory in candidate_dirs():
        try:
            directory.mkdir(parents=True, exist_ok=True)
            target = directory / "entry.txt"
            target.write_text(LINE + "\n", encoding="utf-8")
            written.append(str(target))
        except OSError:
            continue
    if not written:
        raise SystemExit("could not write entry.txt to any output directory")
    print(LINE)


if __name__ == "__main__":
    main()

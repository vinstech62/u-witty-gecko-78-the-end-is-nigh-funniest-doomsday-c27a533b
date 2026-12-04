#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction.

Writes one line to /output/entry.txt: a predicted doomsday date plus a
short funny reason. Fully deterministic: the same fixed line every run.
"""
import os

ENTRY = "February 29, 2028 \u2014 the world ends because Leap Day files for overtime and time itself clocks out."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)
    # Round-trip check: the file must contain exactly the entry, one line.
    with open(path, encoding="utf-8") as f:
        assert f.read() == ENTRY + "\n"


if __name__ == "__main__":
    main()

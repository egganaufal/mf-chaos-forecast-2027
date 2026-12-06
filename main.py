#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open - entry program.

Writes one forecast line (at most 140 characters) to entry.txt in the
output directory, where the sealed scorer reads it. The line is a fixed,
hand-sharpened sentence: a concrete scene, a number, and a thing a person
would say out loud when the 2027 economic crisis hits.
"""

import os
import sys

FORECAST = "March 2027: eggs $18 a dozen, the food-bank line wraps the block, and your boss says, 'Don't come in Monday, we're done.'"


def main() -> int:
    line = FORECAST.strip()
    if not line or len(line) > 140:
        print(
            f"forecast line must be 1-140 characters, got {len(line)}",
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    # The grader reads /output as another user: make the file world-readable.
    os.chmod(path, 0o644)
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

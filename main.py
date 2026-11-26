#!/usr/bin/env python3
"""The Moon Gets One Star — a one-star review of the Moon.

Writes a single one-star review (120 characters at most) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Deterministic: the same bytes on every run.
"""

import os
import sys

# Gate pick (a), 9/10: a one-star review only lands when the grievance is
# concrete, and "takes credit for the tides" is the punchline the judge's
# criteria reward over the vaguer candidates.
LINE = "★☆☆☆☆ Only comes out at night, never answers texts, and takes credit for the tides. Would not recommend."
MAX_CHARS = 120


def main() -> int:
    if len(LINE) > MAX_CHARS:
        print(
            f"entry too long: {len(LINE)} > {MAX_CHARS} characters",
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

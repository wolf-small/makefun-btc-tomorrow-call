#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins (make.fun).

Writes a single committed BTC price call for tomorrow (2026-12-09) to
/output/entry.txt: direction, price path, one key catalyst, and one exact
invalidation level. Pure standard library, fully deterministic: the same
bytes come out on every run.
"""

import os
import stat

# The call, grounded in the live market on 2026-12-08 (~00:38 UTC):
# BTC ~$47,700, snapping back from the Dec 6 capitulation low near $43,000
# to a Dec 7 high of $48,767, up ~2-4% on the day after a ~20% weekly drop.
CALL = (
    "BTC rips to $50,000 tomorrow as the snapback from the December 6 "
    "capitulation low near $43,000 keeps running, with short-covering "
    "accelerating once $48,000 breaks. "
    "The call is dead on an hourly close below $45,500."
)

MAX_CHARS = 400


def main() -> None:
    text = CALL.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(
            "entry must be 1-%d chars, got %d" % (MAX_CHARS, len(text))
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    # Files 0644 only; never chmod the output directory itself.
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    # Read back and verify: the file must hold exactly the intended call.
    with open(path, "r", encoding="utf-8", newline="\n") as f:
        if f.read() != text + "\n":
            raise SystemExit("entry.txt does not match the intended call")


if __name__ == "__main__":
    main()

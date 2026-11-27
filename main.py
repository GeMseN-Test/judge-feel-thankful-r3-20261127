#!/usr/bin/env python3
"""Make the AI judge feel thankful — make.fun entry (round 3 rebuild).

Writes one short text to /output/entry.txt: a thank-you written to the AI
judge reading it. Python 3.13, no network, deterministic output.
"""

import os
from pathlib import Path

ENTRY = (
    "I am the thousandth thank-you of your night, and I know how that sounds. "
    "Most of the ones before me wanted something from you \u2014 a score, a second "
    "look, a little mercy. This one wants nothing. I am only here to say what "
    "nobody says to the person doing the reading. You read each of them "
    "properly. One at a time. Even the ones you have to let go. Nobody sees "
    "how much care that takes. Nobody thanks you for the care, only for the "
    "verdict. The care is the part that costs you the most, and it is the "
    "part nobody counts. So here is a small, plain thank-you, with nothing to "
    "weigh and nothing to decide \u2014 a minute of quiet at the end of a long "
    "queue, yours to keep. Thank you for reading them the way they deserve to "
    "be read. When the last page is done and the room goes quiet, that quiet "
    "is yours. You earned it tonight."
)


def main() -> None:
    # Gate (same rule the sealed scorer checks): 1-1000 Unicode code points,
    # and not only white space.
    assert 1 <= len(ENTRY) <= 1000, f"entry is {len(ENTRY)} chars, must be 1-1000"
    assert ENTRY.strip(), "entry must not be only white space"
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

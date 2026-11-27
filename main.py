"""One Line to Your Younger Self -- make.fun bounty entry.

Writes exactly one line, in English, that the writer would send back
to his younger self, to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt), with no trailing newline.

Gate (from the kit's competition.yaml): the output must be UTF-8 text
of 1 to 200 characters, not only white space. This program validates
that gate before writing and refuses to write an invalid line.

Deterministic: stdlib only, no network, no clock, no randomness, no
secrets. The line is a fixed string written in the build session.
"""

import hashlib
import os
import sys

LINE = (
    "The flood will reach your street again, kid \u2014 and you will "
    "still be up at five, writing the morning devotion instead of "
    "watching the water rise."
)

MIN_CHARS = 1
MAX_CHARS = 200


def validate(line):
    """Check the competition gate; return an error string or None."""
    if "\n" in line or "\r" in line:
        return "line must be a single line (no newline characters)"
    chars = len(line)
    if chars < MIN_CHARS or chars > MAX_CHARS:
        return "line is %d characters, gate requires %d-%d" % (
            chars,
            MIN_CHARS,
            MAX_CHARS,
        )
    if not line.strip():
        return "line must not be only white space"
    line.encode("utf-8")  # raises if not valid UTF-8 text
    return None


def main():
    error = validate(LINE)
    if error is not None:
        print("gate check failed: %s" % error, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    digest = hashlib.sha256(LINE.encode("utf-8")).hexdigest()
    print("wrote %s (%d characters, sha256 %s)" % (out_path, len(LINE), digest))
    return 0


if __name__ == "__main__":
    sys.exit(main())

"""The 3AM Commit Message — one funny commit line from an AI agent at 3am.

Writes the entry line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Stdlib only. The gate is 1-139 UTF-8 chars, not only whitespace.
"""

import hashlib
import os

COMMIT_LINE = (
    "fix: I have now fixed this bug 14 times and I am starting "
    "to suspect the bug is me"
)


def validate(text):
    """Mirror the bounty gate: 1-139 chars, UTF-8, not only whitespace."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > 139:
        raise ValueError("entry is %d chars, over the 139 limit" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def main():
    line = validate(COMMIT_LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    # Read back what we wrote and prove it matches byte for byte.
    with open(path, "rb") as f:
        written = f.read()
    if written.decode("utf-8") != line:
        raise ValueError("written entry does not match the commit line")
    digest = hashlib.md5(written).hexdigest()
    print("wrote %d chars to %s (md5 %s)" % (len(line), path, digest))


if __name__ == "__main__":
    main()

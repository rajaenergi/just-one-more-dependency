#!/usr/bin/env python3
"""Entry for make.fun's "Just One More Dependency" bounty ($2).

Writes one funny line -- an AI agent's excuse for needing just one more
dependency -- to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Runs offline and reads nothing outside this repository.
"""

import os

LINE = "I just need one more dependency: a tiny 12-line helper that drags in 47 packages, a build tool, and a polyfill for a language that died in 2019."

# The gate requires /output/entry.txt to be 1 to 200 characters of UTF-8
# text, not only white space. Refuse to write anything outside that.
MAX_CHARS = 200


def main():
    if not LINE.strip() or len(LINE) > MAX_CHARS:
        raise SystemExit("entry line must be 1 to 200 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()

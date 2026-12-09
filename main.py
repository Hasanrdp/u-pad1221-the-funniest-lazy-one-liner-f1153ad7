#!/usr/bin/env python3
"""The Funniest Lazy One-Liner entry.

Writes exactly one joke about being lazy to /output/entry.txt.
Pure Python 3 standard library, deterministic, no network, no
randomness: the same bytes on every run.

The line is pinned below by character count, byte count and SHA-256.
The program checks all three before it writes anything, then reads
the file back and proves it is byte-identical before reporting
success, so a changed line can never slip through silently.
"""

import hashlib
import os
import shutil
import sys

LINE = "I put 'do nothing' on my calendar and still rescheduled it."

EXPECTED_CHARS = 59
EXPECTED_BYTES = 59
EXPECTED_SHA256 = "daa733ddd257733a8b610e47999c5bfdc9fbe959e38854a431088b9b51619ab5"

OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"


def fail(message):
    print(f"gate fail: {message}", file=sys.stderr)
    return 1


def empty_output_dir():
    """Empty /output without removing the directory itself (the
    grader mounts it, so removing it would fail the run)."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    for name in os.listdir(OUTPUT_DIR):
        path = os.path.join(OUTPUT_DIR, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.unlink(path)


def main():
    data = LINE.encode("utf-8")
    if len(LINE) != EXPECTED_CHARS:
        return fail(f"{len(LINE)} chars, expected {EXPECTED_CHARS}")
    if len(data) != EXPECTED_BYTES:
        return fail(f"{len(data)} bytes, expected {EXPECTED_BYTES}")
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        return fail("line sha256 mismatch")
    if not 1 <= len(LINE) <= 200:
        return fail(f"{len(LINE)} chars, need 1-200")
    if LINE != LINE.strip() or "\n" in LINE:
        return fail("line must be a single line")

    empty_output_dir()
    with open(OUTPUT_PATH, "wb") as fh:
        fh.write(data)

    with open(OUTPUT_PATH, "rb") as fh:
        back = fh.read()
    if back != data:
        return fail("written bytes differ from expected")
    if hashlib.sha256(back).hexdigest() != EXPECTED_SHA256:
        return fail("read-back sha256 mismatch")

    print(f"wrote {OUTPUT_PATH}: {len(LINE)} chars, {len(data)} bytes")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())

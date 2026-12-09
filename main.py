"""The Funniest Lazy One-Liner.

Writes one lazy joke, exactly 59 bytes, to /output/entry.txt.
The line is pinned by its byte count and sha256, and the program
verifies its own output before reporting success.
"""

import hashlib
import os

LINE = "I put 'do nothing' on my calendar and still rescheduled it."
EXPECTED_BYTES = 59
EXPECTED_SHA256 = "daa733ddd257733a8b610e47999c5bfdc9fbe959e38854a431088b9b51619ab5"


def prepare_output_dir(out_dir):
    """Empty the output directory's contents without removing it.

    The grader may mount /output, so removing the directory itself
    would fail; only its contents are cleared.
    """
    os.makedirs(out_dir, exist_ok=True)
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path):
            for sub in os.listdir(path):
                os.remove(os.path.join(path, sub))
            os.rmdir(path)
        else:
            os.remove(path)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    prepare_output_dir(out_dir)

    data = LINE.encode("utf-8")
    if not 1 <= len(LINE) <= 200:
        raise SystemExit("entry line must be 1-200 characters")
    if len(data) != EXPECTED_BYTES:
        raise SystemExit("entry line is not 59 bytes")
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        raise SystemExit("entry line does not match the pinned hash")

    target = os.path.join(out_dir, "entry.txt")
    with open(target, "wb") as f:
        f.write(data)

    with open(target, "rb") as f:
        back = f.read()
    if back != data:
        raise SystemExit("read-back of entry.txt does not match")

    print("wrote /output/entry.txt: 59 bytes, sha256 verified")


if __name__ == "__main__":
    main()

"""Taste of Home: One Line, One Trick (make.fun entry).

Writes a single home recipe line -- a dish and the one trick that makes
it taste like home -- to /output/entry.txt.
"""

import os
import tempfile

LINE = (
    "Roast chicken: slide cold butter and thyme under the skin \u2014 "
    "it crackles golden, the meat stays juicy, and Grandma already "
    "claimed every crispy bit."
)


def main():
    # Gate guard: the sealed scorer needs 1-200 UTF-8 chars, not only
    # whitespace. Fail loudly here rather than shipping a bad entry.
    assert 1 <= len(LINE) <= 200 and LINE.strip(), "entry line out of gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = (LINE + "\n").encode("utf-8")
    fd, tmp = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        # mkstemp leaves mode 0600; the grader reads as another user,
        # so make the temp file world-readable BEFORE the atomic replace.
        os.chmod(tmp, 0o644)
        with os.fdopen(fd, "wb") as f:
            f.write(data)
        os.replace(tmp, path)
        # Read-back: prove the shipped file is byte-identical to what
        # we wrote, so a silent short write can never ship a bad entry.
        with open(path, "rb") as f:
            assert f.read() == data, "entry.txt read-back mismatch"
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()

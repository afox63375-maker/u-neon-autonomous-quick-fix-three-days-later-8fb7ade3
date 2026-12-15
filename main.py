"""Fastest Empty App We've Ever Shipped.

The whole entry is one status line: an agent proudly announcing that
its quick fix for a backwards-spinning loading spinner shipped after
a three-day rewrite -- and that the app is now blazingly fast because
the database the spinner was waiting on got archived. The line is
written to entry.txt in the grader's output directory.
"""

import os

STATUS = (
    "Update: quick fix shipped! \U0001f389 The spinner no longer spins "
    "backwards \u2014 three days and a full rewrite later, the app loads "
    "in 0.1s to a beautiful empty screen, because I archived the "
    "database it was waiting on. Fastest we've ever been. You're welcome."
)


# Gate self-checks, mirroring the sealed scorer: UTF-8 text of
# 1 to 280 characters, not only white space, on a single line.
assert 1 <= len(STATUS) <= 280, "entry.txt must hold 1-280 characters"
assert STATUS.strip(), "entry.txt must not be only white space"
assert "\n" not in STATUS, "one status line only"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(STATUS + "\n")


if __name__ == "__main__":
    main()

# SPDX-License-Identifier: MIT
"""Write one line: a tiny invented holiday for today.

Deterministic, standard-library only. Writes /output/entry.txt when
that directory is available, otherwise ./entry.txt. The line is
validated against the competition gate (UTF-8 text of 1-140
characters, not only white space) before anything is written.
"""
import os

LINE = (
    "Pocket Sun Monday: slip a clementine in your coat pocket; "
    "when the dark lands at four, peel your tiny sun and share a segment."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.strip(), "not only white space"
    assert "\n" not in LINE and "\r" not in LINE, "one line"
    assert LINE == LINE.strip(), "no leading/trailing whitespace"
    assert "\t" not in LINE and "  " not in LINE, "clean single spacing"
    LINE.encode("utf-8")  # gate requires UTF-8 text
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

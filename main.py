"""One line of advice for someone starting over.

Writes the entry text to /output/entry.txt (the path the grader reads).
Standard library only; deterministic.
"""

import os

LINE = (
    "You don't have to forgive the past today; eat something warm, "
    "open a window, and let yourself start badly."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, "entry must be 1-120 characters"
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

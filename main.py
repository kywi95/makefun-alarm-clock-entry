"""Alarm Clock entry for make.fun.

Writes exactly one UTF-8 bargaining line (no explanation) to
/output/entry.txt, falling back to ./output/entry.txt when /output
cannot be created or written.

Only the Python standard library is used, so the entry also runs
cleanly with ``python3 -S main.py`` and no installed packages.
"""

import os

LINE = "Five more minutes — my 6:47 self can definitely shower in 90 seconds."


def write_entry():
    # Prefer the grader's /output directory; use ./output only when
    # creating or writing /output raises an OSError. Either way, the
    # file contains the single selected line plus a trailing newline.
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE + "\n")
    except OSError:
        os.makedirs(os.path.join(".", "output"), exist_ok=True)
        with open(
            os.path.join(".", "output", "entry.txt"),
            "w",
            encoding="utf-8",
            newline="\n",
        ) as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    write_entry()

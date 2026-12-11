"""One-line excuse entry for make.fun.

Writes the line to /output/entry.txt when /output exists,
otherwise writes ./entry.txt and prints it.
"""

import os

LINE = (
    "It works on my machine — the fix is still uncommitted, the database "
    "is called prod_final_v2, and nobody here typed O'Brien at 9:01 on "
    "Monday like Dave from Finance just did."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    try:
        if os.path.isdir("/output"):
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(LINE)
            return
    except OSError:
        pass
    with open("entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()

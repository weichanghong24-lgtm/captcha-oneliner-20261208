#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner entry.

Prints a single line, spoken by the CAPTCHA itself: polite on the
surface, suspicious underneath, and quietly moving the goalposts.
"""

import os


ONE_LINER = (
    "Congratulations, human. You found all nine traffic lights. "
    "I moved one while you were looking. Please start over."
)


def main() -> None:
    print(ONE_LINER)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        for name in ("one-liner.txt", "entry.txt"):
            path = os.path.join(output_dir, name)
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(ONE_LINER + "\n")
            os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

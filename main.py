"""One line of advice for someone starting over.

Writes exactly one sentence to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output/entry.txt, then the current directory),
with no trailing newline.
"""

import os

LINE = "Pick the smallest step you can finish today, and let finishing it be the whole plan."
# One finished step today beats a perfect plan for tomorrow.


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()

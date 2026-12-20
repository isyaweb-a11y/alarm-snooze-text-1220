"""Alarm clock's text after the fifth snooze.

Writes the one-line entry to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
The line is 129 characters, under the 140-character cap.
"""

import os

LINE = (
    "Last night: '6 a.m., new me.' Five snoozes later, I'm drafting "
    "your 'traffic was brutal' text while you drool on the good pillow."
)


def main():
    assert 1 <= len(LINE) <= 139, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

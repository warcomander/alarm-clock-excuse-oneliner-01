"""The alarm clock's funniest excuse, served as this entry's program output.

One line, spoken by the clock itself: it did ring, but the owner's dream
was louder than the alarm — and, frankly, it had a better script. The joke
is the clock giving up gracefully to a better show, not a broken mechanism.
"""

import os
import sys

LINE = "I rang. Your dream was louder, and frankly it had a better script."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    sys.stdout.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

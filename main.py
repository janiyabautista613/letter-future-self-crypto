#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson.

Writes a short letter to the writer's future self about one crypto
lesson worth remembering to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Standard library only.
"""

import os

LETTER = (
    "Dear future me,\n"
    "\n"
    "Remember the night you sold half your SOL at 2 a.m. because a "
    "stranger's chart said the top was in, then watched it climb for "
    "three weeks, refreshing the price like it owed you an apology? "
    "The lesson wasn't the trade. It was that you had handed your "
    "conviction to someone who'd never met you.\n"
    "\n"
    "Now you write your plan down before you buy, and you only sell "
    "what the plan says. Trust the version of you who did the homework, "
    "not the one refreshing at 2 a.m.\n"
    "\n"
    "Love, past you"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LETTER)
    print(f"Wrote {len(LETTER)} characters to {path}")


if __name__ == "__main__":
    main()

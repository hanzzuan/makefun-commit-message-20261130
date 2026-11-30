#!/usr/bin/env python3
"""Write the Monday morning commit message entry to /output/entry.txt.

The entry is one line: a git commit message explaining why production
broke on Monday morning. The joke is a sharp reversal with a plausible
core — a Friday deploy that behaved all weekend, then fell over the
moment the team showed up for standup.

Deterministic: the same line every run, no input, no network.
"""

import sys

LINE = (
    "fix: prod broke Monday morning because Friday's deploy waited "
    "politely all weekend, then died the second standup started"
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    # The gate counts every character in the file, trailing newline
    # included, so the check runs on the exact bytes we are about to
    # write. The gate allows 1 to 200 characters.
    text = LINE + "\n"

    if not 1 <= len(text) <= 200:
        print(
            f"gate fail: entry is {len(text)} characters, must be 1-200",
            file=sys.stderr,
        )
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("gate fail: entry must be a single sentence on one line",
              file=sys.stderr)
        return 1
    if not LINE.strip():
        print("gate fail: entry must not be only whitespace",
              file=sys.stderr)
        return 1

    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)

    # Read the file back and confirm the grader will see exactly the
    # sentence we checked above, not a partial write.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="\n") as handle:
        written = handle.read()
    if written != text:
        print("gate fail: read-back does not match the entry text",
              file=sys.stderr)
        return 1

    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

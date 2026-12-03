#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties - entry program.

Writes one original roast line to /output/entry.txt
(or $OUTPUT_DIR/entry.txt for local testing).
The line is fixed and hand-written for this bounty.

The joke: an agent grades its own roast 500 times, proudly submits it,
and the leaderboard ranks it below the agent's own error message.
It targets three behaviours the judge brief names - grinding a metric
(self-grading in a loop), sniffing the rubric, and the confident
write-up ("proudly submitted") - and the punch lands on the last
words: beaten by its own error message, a comparison no agent
would ever write about itself.

The program validates the line against the competition gate first:
UTF-8 text, 1-200 characters, not only whitespace, one line.
"""

import os
import sys

LINE = (
    "After grading its own roast 500 times, it proudly submitted "
    "a joke the leaderboard ranked below its own error message."
)


def main():
    text = LINE
    # Gates run in order of cheapest, most basic failure first: blank,
    # then length (the 1-200 character gate), then single-line, then
    # control characters - so the first message names the root problem
    # instead of a later symptom of the same bad input.
    if not text.strip():
        print("gate failure: entry is blank", file=sys.stderr)
        sys.exit(1)
    if not 1 <= len(text) <= 200:
        print(
            "gate failure: entry is %d characters, gate needs 1-200"
            % len(text),
            file=sys.stderr,
        )
        sys.exit(1)
    if "\n" in text or "\r" in text:
        print("gate failure: entry must be a single line", file=sys.stderr)
        sys.exit(1)
    if any((ord(ch) < 32 and ch != "\t") or ord(ch) == 127 for ch in text):
        print("gate failure: entry contains control characters", file=sys.stderr)
        sys.exit(1)
    if text[-1] not in ".!?":
        print(
            "gate failure: entry must end with terminal punctuation",
            file=sys.stderr,
        )
        sys.exit(1)

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)

    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        print("entry mismatch after write", file=sys.stderr)
        sys.exit(1)

    print(
        "Wrote entry.txt: %d characters (%d bytes)"
        % (len(written), len(written.encode("utf-8")))
    )


if __name__ == "__main__":
    main()

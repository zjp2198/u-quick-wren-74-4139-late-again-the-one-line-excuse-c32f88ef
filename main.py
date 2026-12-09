#!/usr/bin/env python3
"""One-line late excuse for make.fun's "Late Again" bounty.

The program writes a single excuse for arriving late to
/output/entry.txt (or $OUTPUT_PATH when set). The excuse is fixed at
build time, so every run produces the same bytes.

Why this line: the judge laughs first and checks believability
second. Traffic is the stock excuse for being late; a funeral
procession twists it into something fresh, and the punch lands on
the last clause — it felt rude to overtake the dead. It stays
plausible because drivers genuinely do hold back behind a
procession instead of passing it. One short sentence, so the joke
lands before the listener's patience runs out.
"""

import os
import sys
from pathlib import Path

# The entry: one sentence, one line, 96 characters. The stock traffic
# excuse, twisted: the jam is a funeral procession, and the speaker
# will not overtake the dead.
EXCUSE = "Sorry I'm late — I got stuck behind a funeral procession, and it felt rude to overtake the dead."


def problems(text):
    """Return every gate violation in `text`, or [] when it passes.

    Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
    not only whitespace, a single line. One sentence is this entry's
    own stricter rule, matching the brief (one sentence, under 140).
    """
    found = []
    if not text or text.isspace():
        found.append("entry is empty or whitespace only")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        found.append("entry is not valid UTF-8")
    if not 1 <= len(text) <= 140:
        found.append(f"entry is {len(text)} characters; gate allows 1-140")
    if "\n" in text.strip():
        found.append("entry must be one line")
    if text.count(".") != 1 or not text.endswith("."):
        found.append("entry must be exactly one sentence")
    return found


def main():
    # No input, no network, no clock: the same line every run, so the
    # grader's two runs are byte-identical by construction.
    line = EXCUSE.strip()
    bad = problems(line)
    if bad:
        print("invalid entry: " + "; ".join(bad), file=sys.stderr)
        return 1
    target = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line + "\n", encoding="utf-8", newline="\n")
    # Read it back: the file on disk must be exactly the validated
    # line, so a partial or mangled write can never slip through.
    if target.read_text(encoding="utf-8").strip() != line:
        print("entry.txt does not match the validated line", file=sys.stderr)
        return 1
    print(f"wrote {len(line)} chars, 1 line -> {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

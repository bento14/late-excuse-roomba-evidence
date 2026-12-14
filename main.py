#!/usr/bin/env python3
"""The Funniest One-Line Late Excuse (make.fun entry).

Writes one single-sentence excuse to entry.txt and nothing else:
no trailing newline, no second line, no explainer. Before writing,
the program checks the line against the competition gate (UTF-8
text of 1 to 160 characters, not only whitespace) and fails loudly
instead of shipping a line that would not be judged.

The excuse: a robot vacuum is the modern household traitor nobody
has a cliche for yet. It does not just delay you, it commits a
small crime and hides the proof under the sofa.
"""

import os
import sys

MAX_CHARS = 160

# Voice pass: the em dash is the spoken pause before the confession,
# so the excuse frame and the crime scene land as two clean beats.
LINE = (
    "Sorry I'm late — my robot vacuum ate my shoelace and dragged "
    "my shoe under the sofa like it was burying evidence."
)


def resolve_output_path():
    """The grader's /output, or MAKEFUN_OUTPUT_DIR when running locally."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def gate_failures(text):
    """Every way the line could fail the competition gate, as messages."""
    failures = []
    if not text or not text.strip():
        failures.append("entry must not be empty or only whitespace")
    if text != text.strip():
        failures.append("entry must have no surrounding whitespace")
    if len(text) > MAX_CHARS:
        failures.append(
            "entry is %d chars, over the %d-char gate" % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        failures.append("entry must be exactly one line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        failures.append("entry must be valid UTF-8 text")
    return failures


def main():
    failures = gate_failures(LINE)
    if failures:
        sys.exit("; ".join(failures))
    path = resolve_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

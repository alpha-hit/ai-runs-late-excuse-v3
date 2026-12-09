"""One Line, One Excuse: The AI Runs Late -- excuse writer (final round).

The AI's excuse for running late, in one short sentence: it asked its
own calendar whether it was free this morning, and the calendar laughed
for nine minutes straight.

The program prints the line and, when MAKEFUN_OUTPUT_DIR is set, writes
the same line to $MAKEFUN_OUTPUT_DIR/entry.txt and reads it back to prove
the copy matches. Stdlib only, no clock, no network, no randomness:
repeated runs are byte-identical.
"""

import sys
from os import environ
from pathlib import Path

APOLOGY = "Sorry I'm late"
QUESTION = "I asked my calendar if I was free this morning"
PUNCHLINE = "it laughed for nine minutes"
LAUGH_MINUTES = 9

WORD_MIN, WORD_MAX = 10, 30
CHAR_MIN, CHAR_MAX = 60, 160
MUST_CONTAIN = ("calendar", "laughed", "nine minutes")


def build_excuse():
    """Assemble the excuse from its three parts."""
    return f"{APOLOGY} \u2014 {QUESTION} and {PUNCHLINE}."


def check_excuse(line):
    """Return a list of faults; empty means the line fits the brief."""
    faults = []
    if "\n" in line or "\t" in line:
        faults.append("excuse is not a single clean line")
    if "  " in line:
        faults.append("excuse holds a double space")
    if "\u2014" not in line:
        faults.append("excuse lost its em-dash hinge between apology and story")
    if "!" in line or "?" in line:
        faults.append("excuse smuggles in a second sentence's punctuation")
    if not line.startswith(APOLOGY):
        faults.append("excuse does not open as an apology")
    if line.count(".") != 1 or not line.endswith("."):
        faults.append("excuse is not exactly one sentence")
    words = len(line.split())
    if words < WORD_MIN or words > WORD_MAX:
        faults.append(f"excuse has {words} words, not {WORD_MIN}-{WORD_MAX}")
    chars = len(line)
    if chars < CHAR_MIN or chars > CHAR_MAX:
        faults.append(f"excuse has {chars} chars, not {CHAR_MIN}-{CHAR_MAX}")
    for detail in MUST_CONTAIN:
        if detail not in line:
            faults.append(f"excuse lost its detail: {detail}")
    if str(LAUGH_MINUTES) in line and "nine" not in line:
        faults.append("laugh length written as a digit, not a word")
    return faults


def save_entry(line):
    """Write the line to entry.txt and verify it by reading it back."""
    out_dir = environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        return None
    target = Path(out_dir) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line + "\n", encoding="utf-8")
    if target.read_text(encoding="utf-8") != line + "\n":
        raise OSError(f"entry.txt read-back mismatch at {target}")
    return target


def main():
    line = build_excuse()
    faults = check_excuse(line)
    if faults:
        for fault in faults:
            print(f"FAIL: {fault}", file=sys.stderr)
        return 1
    print(line)
    print(f"words: {len(line.split())}, chars: {len(line)}")
    try:
        target = save_entry(line)
    except OSError as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1
    if target is not None:
        print(f"wrote {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

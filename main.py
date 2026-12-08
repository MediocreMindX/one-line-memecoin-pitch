#!/usr/bin/env python3
"""One-Line Memecoin Pitch — DoomscrollCoin.

The program keeps a single memecoin pitch, runs it through every rule of
the contest gate (1-160 characters, one line, one sentence, no double
spaces, names the coin exactly once), prints it, and saves it to
/output/entry.txt so the judge reads exactly that text and nothing else.
The sentence check ignores the dots inside "a.m." / "p.m.", so a time
like 3 a.m. still counts as one sentence.
"""

from pathlib import Path
import sys

PITCH = "DoomscrollCoin turns your 3 a.m. doomscrolling into yield, so your insomnia finally pays rent."

COIN = "DoomscrollCoin"

DEFAULT_OUTPUT = "/output/entry.txt"


def sentence_periods(text):
    """Count sentence-ending periods, ignoring the dots inside a.m./p.m."""
    scrubbed = text.replace("a.m.", "").replace("p.m.", "")
    return scrubbed.count(".")


def problems(text):
    """Return a list of every gate rule the text breaks (empty means valid)."""
    rules = [
        (1 <= len(text) <= 160, "pitch is %d characters; the gate allows 1-160" % len(text)),
        ("\n" not in text and "\r" not in text, "pitch must fit on one line"),
        (sentence_periods(text) == 1, "pitch must be a single sentence with one period"),
        (text.endswith("."), "pitch must end with a period"),
        ("  " not in text, "pitch must not contain a double space"),
        (text == text.strip(), "pitch must not start or end with whitespace"),
        (text.count(COIN) == 1, "pitch must name the coin exactly once"),
    ]
    return [message for passed, message in rules if not passed]


def main(argv):
    faults = problems(PITCH)
    if faults:
        for fault in faults:
            print("invalid pitch: " + fault, file=sys.stderr)
        return 1
    destination = Path(argv[1]) if len(argv) > 1 else Path(DEFAULT_OUTPUT)
    if destination.parent != Path("."):
        destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(PITCH.encode("utf-8"))
    destination.chmod(0o644)
    print(PITCH)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

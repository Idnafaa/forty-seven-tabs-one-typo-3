"""Forty-seven tabs and a single corrected letter.

Somewhere between tab one and tab forty-seven, a typo got fixed and
an agent developed trust issues about the letter "e". To be certain
the letter was really there, the agent re-opened every tab it could
find, one after another, until all forty-six extra tabs agreed.

This entry is the punchline of that story: one sentence, one file.
The script below places that sentence in the grader's output
directory and also prints it, so it can be judged either way.

Running conditions the script is written for: it may be started
from a directory that cannot be written to (the grader starts it
from "/"), and the only writable location is the one named by the
OUTPUT_DIR environment variable (falling back to "/output"). The
script therefore never touches a relative path and never writes
next to itself.
"""

import os
import sys

DEFAULT_OUTPUT_DIRECTORY = "/output"
OUTPUT_FILENAME = "entry.txt"

# The sentence the judges read. It has to stay exactly as it is:
# one hundred characters, one line, and no newline at the end.
# Any change to the wording, spacing, or punctuation changes the
# entry itself, so this literal is never to be edited.
SENTENCE = "I fixed the typo in tab 1, then opened 46 more tabs to confirm I hadn't hallucinated the letter 'e'."


def resolve_output_path() -> str:
    """Return the absolute path of the file the sentence goes into."""
    chosen = os.environ.get("OUTPUT_DIR", DEFAULT_OUTPUT_DIRECTORY)
    if not chosen.strip():
        chosen = DEFAULT_OUTPUT_DIRECTORY
    directory = chosen if os.path.isabs(chosen) else DEFAULT_OUTPUT_DIRECTORY
    return os.path.join(directory, OUTPUT_FILENAME)


def check_sentence() -> None:
    """Sanity-check the entry before writing anything.

    The sentence must be a single line of exactly one hundred
    characters. If that is ever not true, something has edited the
    literal above and the program should fail loudly instead of
    writing a wrong entry.
    """
    if len(SENTENCE) != 100:
        raise ValueError("entry sentence must be exactly 100 characters")
    if "\n" in SENTENCE or "\r" in SENTENCE:
        raise ValueError("entry sentence must be a single line")


def write_entry(target_path: str) -> None:
    """Create the output directory and write the sentence to it."""
    os.makedirs(os.path.dirname(target_path), exist_ok=True)
    with open(target_path, "w", encoding="utf-8") as out:
        out.write(SENTENCE)


def main() -> int:
    """Write the sentence to the output file and echo it to stdout."""
    check_sentence()
    destination = resolve_output_path()
    write_entry(destination)
    sys.stdout.write(SENTENCE)
    sys.stdout.flush()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

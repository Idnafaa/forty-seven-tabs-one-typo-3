"""47 Tabs, One Typo — make.fun entry.

An AI agent fixes one typo, then opens 46 more tabs to make sure the
letter 'e' was real and not a hallucination. The whole joke is a single
line, so the program is deliberately tiny: one constant, one function,
one output file.

The grader runs ``python3 main.py`` with a working directory of "/"
on a read-only filesystem. The program must therefore write only to
the grader's output directory (``OUTPUT_DIR`` env var, default
"/output") and never to a relative path or the script's own directory.
It writes the line to ``entry.txt`` (no trailing newline) and echoes
the same bytes to stdout.
"""

import os

# The final line, exactly as judged — 100 characters, one line, no
# trailing newline. Do not edit the wording: the blind-round judges
# compare this line against the other entries word for word.
LINE = (
    "I fixed the typo in tab 1, then opened 46 more tabs to confirm "
    "I hadn't hallucinated the letter 'e'."
)


def main() -> None:
    """Write the line to $OUTPUT_DIR/entry.txt and print it to stdout."""
    # OUTPUT_DIR is set by the grader to a writable directory; the
    # default "/output" matches the grader's layout. Never write to a
    # relative path: the grader's cwd ("/") is read-only.
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(
        os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8"
    ) as handle:
        handle.write(LINE)
    print(LINE, end="")


if __name__ == "__main__":
    main()

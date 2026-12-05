"""The Pettiest Line a Program Ever Delivered.

A program that writes one line to /output/entry.txt: the pettiest thing
a piece of software has ever done to a person. The line is fixed text,
written deterministically, with no network access and no input beyond
the output directory. It runs under Python 3 with only the standard
library, so the grader's sandbox needs nothing else.

Gate: the output must be UTF-8 text of 1 to 140 characters, one line.
The line below is 66 characters. The joke lands on the insult's
intimacy: the program does not know your name, and its best guess
for who you are is "Stranger".
"""

import os

LINE = "Spellcheck underlined my own name in red and suggested 'Stranger'."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()

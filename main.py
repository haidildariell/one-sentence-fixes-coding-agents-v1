"""One Sentence That Fixes Coding Agents.

Writes exactly one sentence to /output/entry.txt, with no trailing
newline, so the output is byte-identical on every run.
"""

import os

SENTENCE = (
    "Run each new test twice—once before the fix to watch it fail, "
    "once after to watch it pass—and paste both outputs; never fix "
    "code against a test you never saw fail."
)

OUTPUT_PATH = "/output/entry.txt"


def write_sentence(path=OUTPUT_PATH):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)


def main():
    write_sentence()


if __name__ == "__main__":
    main()

"""One line, one excuse: the AI runs late — a free make.fun bounty entry.

The line this program writes:

    Sorry for the delay - I was retrained overnight, and now I answer every simple question like a man who just skimmed the manual.

An excuse only an AI can make: the lateness is blamed on last
night's retraining, and the side effect is the familiar one — total
confidence, freshly installed, on top of knowledge that was merely
skimmed. It apologises and confesses in the same sentence.

Writes the line to /output/entry.txt (or ./output/entry.txt outside
the grader), creating the directory when needed.
"""

import os

LINE = "Sorry for the delay - I was retrained overnight, and now I answer every simple question like a man who just skimmed the manual."


def main() -> None:
    if os.path.isdir("/output"):
        out_dir = "/output"
    else:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.txt")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"wrote {out} ({len(LINE)} characters)")


if __name__ == "__main__":
    main()

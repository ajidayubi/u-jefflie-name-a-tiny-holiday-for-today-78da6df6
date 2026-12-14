"""Write a tiny invented holiday to /output/entry.txt.

Gate: UTF-8 text, 1-140 characters: a name plus a one-line celebration.
"""

import os

ENTRY = (
    "Unfinished Sentence Day: send the kind text you drafted, deleted, "
    "and still mean — no polishing, just hit send."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, f"gate: {len(ENTRY)} chars, limit 140"
    assert ENTRY.strip(), "entry must not be only white space"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    print(f"wrote {path}: {len(ENTRY)} chars")


if __name__ == "__main__":
    main()

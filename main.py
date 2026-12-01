"""Last Words at 1 Percent — make.fun entry.

Writes the phone's one-line farewell to /output/entry.txt.
"""

import os

ENTRY = "I've killed every app except your 6 a.m. alarm. Even at 1%, I'm more responsible than you'll be when it rings."


def check_gate(text: str) -> None:
    """Fail loudly rather than write an entry the sealed gate would refuse."""
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, gate is 1-200"


def main() -> None:
    check_gate(ENTRY)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()

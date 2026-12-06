#!/usr/bin/env python3
"""Last Slice, One Line — make.fun entry.

Writes one line in the voice of the last slice of pizza left in the box
that nobody took, to the absolute path /output/entry.txt (stdlib only).
"""

import os

ENTRY = (
    "2 a.m., the fridge light flickers on, the box lid lifts \u2014 "
    "and they take the salad. I'm a pepperoni slice. The salad won."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"entry length {len(text)} outside 1-140"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)
    print(f"chars: {len(text)}")


if __name__ == "__main__":
    main()

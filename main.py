#!/usr/bin/env python3
"""Indonesia in One Line — entry 1.

Writes one line (<=280 chars) promoting Indonesia to the world to
/output/entry.txt. The line is a single concrete scene: kopi joss at a
midnight street cart in Yogyakarta — the hiss of a glowing coal dropped
into coffee, clove smoke, a stranger sharing his fried banana, and a
two-dollar cup that makes the country feel close and reachable.
"""
import os

MAX_CHARS = 280

LINE = (
    "Midnight in Yogyakarta: a street cart, a glass of coffee, and the "
    "vendor drops a glowing coal straight in \u2014 it hisses, the night "
    "smells of clove smoke, and the man beside you slides over his fried "
    "banana like you're family. Indonesia starts at two dollars a cup."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= MAX_CHARS, (
        f"line is {len(text)} chars, must be 1-{MAX_CHARS}"
    )
    assert text.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # Round-trip check: what the grader reads must be exactly the line.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == text, "round-trip mismatch"
    assert "\n" not in written, "entry must be a single line"
    print(f"Wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()

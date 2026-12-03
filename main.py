"""Sell Sunscreen to a Vampire — one line that gets a vampire to buy sunscreen.

Writes the line to /output/entry.txt (gate: 1-199 chars, UTF-8 text).
"""

import os

LINE = "SPF 50: 'just one sunrise' has been your last words 12 times since 1890. Thirteenth time's the charm, so wear it."


def main():
    text = LINE.strip()
    assert 1 <= len(text) <= 199, f"line is {len(text)} chars, gate is 1-199"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()

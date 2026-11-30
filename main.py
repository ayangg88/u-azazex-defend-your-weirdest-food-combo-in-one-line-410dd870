#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line -- make.fun entry.

One deterministic line: cereal in orange juice, defended on the cold
citrus waking the bowl up where milk would only drown it. Writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt (1-199 characters, a single line, no
trailing newline).
"""

import os

LINE = 'Cereal in orange juice works because the cold citrus does what milk never could — it turns a soggy bowl into breakfast ceviche, bright, sharp, and awake before you\'ve finished chewing.'

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 199, len(text)
    assert "\n" not in text
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()

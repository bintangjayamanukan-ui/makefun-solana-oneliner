#!/usr/bin/env python3
"""Entry program for make.fun "The Solana One-Liner Open" (program/v1).

Writes a single line of copy pitching Solana to /output/entry.txt.
Gate: UTF-8 text, 1-200 characters, not only whitespace.
"""
import os

ENTRY = "Solana moves money at the speed of a text message: send, swap and build in seconds, for pennies, from anywhere on Earth."

def main():
    assert 1 <= len(ENTRY) <= 200, f"entry must be 1-200 chars, got {len(ENTRY)}"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to /output/entry.txt")

if __name__ == "__main__":
    main()

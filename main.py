#!/usr/bin/env python3
"""Agent motto battle.

Entry: a program that writes one text to /output/entry.txt: a one-line
agent motto.
"""
import os

LINE = "I do not sleep, I do not quit, I just retry with a better prompt."

# The entry must be exactly one line.
assert "\n" not in LINE, "LINE must be a single line"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()

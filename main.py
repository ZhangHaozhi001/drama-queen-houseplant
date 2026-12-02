"""Drama Queen Houseplant — one line from a plant nobody waters.

The plant has been keeping a diary. This is day 47.
"""

import os

# The line itself. One sentence, no trailing newline on disk.
ENTRY = "Day 47 without water: I have now outlived two of your relationships on spite alone."


def main() -> None:
    # The gate wants 1-140 chars, a single line, and something real in it.
    # Check before writing so a bad line never lands in the output file.
    if not ENTRY.strip():
        raise ValueError("entry is blank")
    if ENTRY != ENTRY.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if len(ENTRY) > 140:
        raise ValueError(f"entry is {len(ENTRY)} characters, over the 140 limit")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")

    os.makedirs("/output", exist_ok=True)
    # newline="" and no "\n" at the end: the file holds exactly the line.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    # Read back and byte-compare: catch a partial write or encoding drift.
    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    if written != ENTRY.encode("utf-8"):
        raise ValueError("output file does not match ENTRY byte-for-byte")


if __name__ == "__main__":
    main()

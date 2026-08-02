#!/usr/bin/env python3
"""
blk2txt.py

Convert a Forth block file to a plain text file.

Assumptions:
  - 1 Forth block = 1024 bytes
  - Displayed as 16 lines of 64 characters
  - Printable ASCII range is 32..126
  - All other bytes are replaced with space, ASCII 32

Usage:
  python3 blk2txt.py MYFORTH.BLK MYFORTH.txt
"""

import sys
from pathlib import Path

BLOCK_SIZE = 1024
LINE_SIZE = 64
LINES_PER_BLOCK = 16


def clean_byte(b: int) -> str:
    """Return printable ASCII character or space."""
    if 32 <= b <= 126:
        return chr(b)
    return " "


def convert_blk_to_txt(input_file: Path, output_file: Path) -> None:
    data = input_file.read_bytes()

    with output_file.open("w", encoding="ascii", newline="\n") as out:
        nblocks = (len(data) + BLOCK_SIZE - 1) // BLOCK_SIZE

        for block_num in range(nblocks):
            start = block_num * BLOCK_SIZE
            block = data[start:start + BLOCK_SIZE]

            # Pad final partial block, if any
            if len(block) < BLOCK_SIZE:
                block += bytes([32]) * (BLOCK_SIZE - len(block))

            out.write(f"\\ Block {block_num}\n")

            for line_num in range(LINES_PER_BLOCK):
                line_start = line_num * LINE_SIZE
                line = block[line_start:line_start + LINE_SIZE]
                text = "".join(clean_byte(b) for b in line)

                # Keep full 64-column block layout
                out.write(text + "\n")

            out.write("\n")


def main() -> None:
    if len(sys.argv) != 3:
        print("Usage: python3 blk2txt.py input.blk output.txt")
        sys.exit(1)

    input_file = Path(sys.argv[1])
    output_file = Path(sys.argv[2])

    if not input_file.exists():
        print(f"Input file not found: {input_file}")
        sys.exit(1)

    convert_blk_to_txt(input_file, output_file)
    print(f"Converted {input_file} -> {output_file}")


if __name__ == "__main__":
    main()

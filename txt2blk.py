#!/usr/bin/env python3
"""
txt2blk.py

Convert a text representation of Forth screens into a binary .BLK file.

Expected input format:

  \\ Block 119
  first line of block
  second line of block
  ...
  up to 16 lines

  \\ Block 120
  ...

Output:
  Fixed 1024-byte Forth block file.
  Each block = 16 lines x 64 characters.

Usage:
  python3 txt2blk.py forth.txt MYFORTH.BLK

Options:
  --src     write a text .src-style file instead of binary .blk
            still normalized to 16 x 64 layout
"""

import argparse
import re
from pathlib import Path

BLOCK_SIZE = 1024
LINE_SIZE = 64
LINES_PER_BLOCK = 16

BLOCK_RE = re.compile(r"^\s*\\\s*Block\s+(\d+)\s*$", re.IGNORECASE)


def clean_char(ch: str) -> str:
    """Return printable ASCII char or space."""
    o = ord(ch)
    if 32 <= o <= 126:
        return ch
    return " "


def clean_line(line: str) -> str:
    """Convert to printable ASCII, truncate/pad to 64 chars."""
    line = line.rstrip("\r\n")
    line = "".join(clean_char(ch) for ch in line)
    return line[:LINE_SIZE].ljust(LINE_SIZE)


def parse_blocks(text: str) -> dict[int, list[str]]:
    """
    Parse text file into {block_number: [up to 16 normalized lines]}.
    Lines before the first \\ Block N marker are ignored.
    """
    blocks: dict[int, list[str]] = {}
    current_block: int | None = None

    for raw_line in text.splitlines():
        m = BLOCK_RE.match(raw_line)
        if m:
            current_block = int(m.group(1))
            blocks[current_block] = []
            continue

        if current_block is None:
            continue

        # Ignore extra lines beyond 16 so accidental spacing between blocks
        # does not shift the block layout.
        if len(blocks[current_block]) < LINES_PER_BLOCK:
            blocks[current_block].append(clean_line(raw_line))

    return blocks


def make_block(lines: list[str]) -> bytes:
    """Create one 1024-byte block from up to 16 normalized lines."""
    out_lines = lines[:LINES_PER_BLOCK]

    while len(out_lines) < LINES_PER_BLOCK:
        out_lines.append(" " * LINE_SIZE)

    text = "".join(out_lines)
    return text.encode("ascii")


def write_blk(blocks: dict[int, list[str]], output_file: Path) -> None:
    """Write binary .BLK file from parsed blocks."""
    if not blocks:
        raise ValueError("No '\\ Block N' markers found.")

    max_block = max(blocks)

    with output_file.open("wb") as out:
        for block_num in range(max_block + 1):
            out.write(make_block(blocks.get(block_num, [])))


def write_src(blocks: dict[int, list[str]], output_file: Path) -> None:
    """
    Write normalized text source file.
    Useful for inspection before making the binary .BLK.
    """
    if not blocks:
        raise ValueError("No '\\ Block N' markers found.")

    max_block = max(blocks)

    with output_file.open("w", encoding="ascii", newline="\n") as out:
        for block_num in range(max_block + 1):
            out.write(f"\\ Block {block_num}\n")
            block_bytes = make_block(blocks.get(block_num, []))
            block_text = block_bytes.decode("ascii")

            for i in range(LINES_PER_BLOCK):
                start = i * LINE_SIZE
                out.write(block_text[start:start + LINE_SIZE] + "\n")

            out.write("\n")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Convert text Forth screens to a fixed 1024-byte .BLK file."
    )
    parser.add_argument("input", help="input text file")
    parser.add_argument("output", help="output .BLK or .SRC file")
    parser.add_argument(
        "--src",
        action="store_true",
        help="write normalized text output instead of binary .BLK",
    )

    args = parser.parse_args()

    input_file = Path(args.input)
    output_file = Path(args.output)

    if not input_file.exists():
        raise SystemExit(f"Input file not found: {input_file}")

    text = input_file.read_text(encoding="utf-8", errors="replace")
    blocks = parse_blocks(text)

    if args.src:
        write_src(blocks, output_file)
    else:
        write_blk(blocks, output_file)

    print(f"Wrote {output_file}")
    print(f"Blocks: 0..{max(blocks)}")
    print(f"Count : {max(blocks) + 1}")


if __name__ == "__main__":
    main()
    

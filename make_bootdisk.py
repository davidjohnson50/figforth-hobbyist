#!/usr/bin/env python3
"""
make_figforth_boot_general.py

Build a figForth 1.44 MB FAT12 boot floppy image from a freshly
assembled FIGFORTH.COM and a screen/block file.

This version is intended for source changes that move dictionary addresses.
It does NOT apply absolute byte patches to the COM file by default.  The
assembler's output is treated as authoritative.

Default layout logic:
  sector 0                 : supplied boot sector/header
  root file 1              : FORTH2.SYS, starts at cluster 2
  root file 2              : MYFORTH.BLK, starts after the allocated SYS area
  MYFORTH.BLK data in image: one leading 512-byte zero sector + supplied block file

The allocated SYS area is computed from the actual SYS length, then rounded
up to an even number of 512-byte sectors so the first real 1K Forth screen
starts on an even physical sector.  The block-file line containing
"OFFSET !" is then patched automatically to match that physical location.

Typical use:
  python3 make_bootdisk.py --com FIGFORTH.COM --blk MYFORTH.BLK --out bootdsk.img

To reproduce the old fixed layout explicitly:
  python3 make_figforth_boot_general.py --com FIGFORTH.COM --blk MYFORTH.BLK \
      --out bootdsk.img --fixed-forth2-clusters 20 --offset 27
"""

from __future__ import annotations

import argparse
import hashlib
import re
from pathlib import Path
from typing import Iterable

IMG_SIZE = 1440 * 1024
BPS = 512
SECTORS_PER_CLUSTER = 1
RESERVED_SECTORS = 1
NFATS = 2
SECTORS_PER_FAT = 9
ROOT_ENTRIES = 224
ROOT_START = RESERVED_SECTORS * BPS + NFATS * SECTORS_PER_FAT * BPS
ROOT_SIZE = ROOT_ENTRIES * 32
DATA_START = ROOT_START + ROOT_SIZE
DATA_START_SECTOR = DATA_START // BPS
MAX_CLUSTERS = (IMG_SIZE - DATA_START) // BPS

# Historical byte patches kept only for deliberate old-image reproduction.
# Do not use these with a freshly assembled, modified COM file.
LEGACY_COM_PATCHES = {
    12: 0xA4,
    28: 0xF9,
    30: 0xF9,
    3876: 0xA4,
    4648: 0xAC,
    4649: 0x25,
    8525: 0x21,
}


def ceil_div(n: int, d: int) -> int:
    return (n + d - 1) // d


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def prompt_path(label: str, default: str) -> Path:
    s = input(f"{label} [{default}]: ").strip()
    return Path(s or default)


def prompt_text(label: str, default: str) -> str:
    s = input(f"{label} [{default}]: ").strip()
    return s or default


def read_file(path: Path, expected_size: int | None = None) -> bytes:
    if not path.exists():
        raise SystemExit(f"Missing file: {path}")
    data = path.read_bytes()
    if expected_size is not None and len(data) != expected_size:
        raise SystemExit(f"{path} is {len(data)} bytes; expected {expected_size}")
    return data


def set_fat12(fat: bytearray, cluster: int, value: int) -> None:
    off = cluster + cluster // 2
    value &= 0xFFF
    if cluster & 1:
        fat[off] = (fat[off] & 0x0F) | ((value << 4) & 0xF0)
        fat[off + 1] = (value >> 4) & 0xFF
    else:
        fat[off] = value & 0xFF
        fat[off + 1] = (fat[off + 1] & 0xF0) | ((value >> 8) & 0x0F)


def make_fat12(allocations: Iterable[tuple[int, int]]) -> bytes:
    fat = bytearray(SECTORS_PER_FAT * BPS)
    fat[0:3] = bytes([0xF0, 0xFF, 0xFF])
    for start, count in allocations:
        if count <= 0:
            continue
        for c in range(start, start + count):
            set_fat12(fat, c, 0xFFF if c == start + count - 1 else c + 1)
    return bytes(fat)


def dos_name_11(name: str) -> bytes:
    """Convert a simple 8.3 name to the 11-byte FAT directory form."""
    if "." in name:
        base, ext = name.rsplit(".", 1)
    else:
        base, ext = name, ""
    base = base.upper()
    ext = ext.upper()
    if not (1 <= len(base) <= 8 and len(ext) <= 3):
        raise SystemExit(f"Not an 8.3 DOS filename: {name}")
    return base.ljust(8).encode("ascii") + ext.ljust(3).encode("ascii")


def make_dir_entry(name11: bytes, start_cluster: int, size: int) -> bytes:
    e = bytearray(32)
    e[0:11] = name11
    e[11] = 0x00              # normal file, no attributes
    e[26:28] = start_cluster.to_bytes(2, "little")
    e[28:32] = size.to_bytes(4, "little")
    return bytes(e)


def apply_legacy_com_patches(com: bytearray) -> None:
    for off, val in LEGACY_COM_PATCHES.items():
        if off >= len(com):
            raise SystemExit(
                f"COM file is too short for legacy patch at offset {off}. "
                "Do not use --legacy-com-patches with this COM version."
            )
        com[off] = val


def sanity_check_com(com: bytes) -> None:
    if len(com) < 64:
        raise SystemExit(f"COM file is too small: {len(com)} bytes")
    if com[0] != 0x90:
        print("Warning: COM byte 0 is not NOP (90h); continuing anyway")
    if com[1] not in (0xE9, 0xEB):
        print("Warning: COM byte 1 is not a near/short JMP; continuing anyway")


def patch_offset_line(myforth: bytearray, new_offset: int | None) -> bool:
    """Patch the first 64-byte screen line containing '<number> OFFSET !'."""
    if new_offset is None:
        print("OFFSET patch disabled")
        return False

    repl = str(new_offset).encode("ascii")
    pattern = re.compile(rb"(\s*)(\d+)(\s+OFFSET\s+!)")

    for line_start in range(0, len(myforth), 64):
        line = bytes(myforth[line_start:line_start + 64])
        if len(line) < 64:
            break
        m = pattern.search(line)
        if not m:
            continue

        old_number = m.group(2)
        new_line = line[:m.start(2)] + repl + line[m.end(2):]
        delta = len(new_line) - 64
        if delta > 0:
            # Consume trailing blanks from the line to keep the screen format.
            if not new_line.endswith(b" " * delta):
                raise SystemExit(
                    "OFFSET replacement needs more room on the 64-byte screen line"
                )
            new_line = new_line[:-delta]
        elif delta < 0:
            new_line += b" " * (-delta)

        myforth[line_start:line_start + 64] = new_line
        print(
            f"Patched OFFSET line at image byte {line_start}: "
            f"{old_number.decode('ascii')} OFFSET -> {new_offset} OFFSET"
        )
        return True

    print("No '<number> OFFSET !' screen line found; leaving OFFSET unchanged")
    return False


def build_forth2(
    space: bytes,
    com_data: bytes,
    tail: bytes,
    legacy_com_patches: bool,
) -> bytes:
    com = bytearray(com_data)
    sanity_check_com(com)
    if legacy_com_patches:
        print("Applying legacy absolute COM patches -- not for modified COM files")
        apply_legacy_com_patches(com)
    return space + bytes(com) + tail


def compute_layout(
    forth2_len: int,
    myforth_len: int,
    fixed_forth2_clusters: int | None,
    align_1k_blocks: bool,
    leading_sector_count: int,
) -> dict[str, int]:
    forth2_start = 2
    forth2_needed_clusters = ceil_div(forth2_len, BPS)

    if fixed_forth2_clusters is None:
        forth2_alloc_clusters = forth2_needed_clusters
    else:
        if fixed_forth2_clusters < forth2_needed_clusters:
            raise SystemExit(
                f"--fixed-forth2-clusters {fixed_forth2_clusters} is too small; "
                f"FORTH2.SYS needs {forth2_needed_clusters} clusters"
            )
        forth2_alloc_clusters = fixed_forth2_clusters

    # The Forth disk code addresses 1K blocks as two 512-byte sectors.
    # With the traditional one-sector MYFORTH.BLK prefix, the first real
    # screen must start at an even physical sector so OFFSET can represent it.
    first_screen_sector = DATA_START_SECTOR + forth2_alloc_clusters + leading_sector_count
    if align_1k_blocks and (first_screen_sector & 1):
        if fixed_forth2_clusters is not None:
            raise SystemExit(
                f"--fixed-forth2-clusters {fixed_forth2_clusters} puts the first "
                "Forth screen on an odd sector; use an even SYS cluster count "
                "or omit --fixed-forth2-clusters"
            )
        forth2_alloc_clusters += 1
        first_screen_sector += 1

    if first_screen_sector & 1:
        raise SystemExit(
            "First Forth screen would start on an odd sector.  Use the default "
            "alignment, add a leading sector, or choose a different fixed SYS size."
        )

    myforth_start = forth2_start + forth2_alloc_clusters
    myforth_clusters = ceil_div(myforth_len, BPS)
    last_cluster = myforth_start + myforth_clusters - 1
    if last_cluster >= 2 + MAX_CLUSTERS:
        raise SystemExit(
            f"Image too small: MYFORTH.BLK would end at cluster {last_cluster}"
        )

    return {
        "forth2_start": forth2_start,
        "forth2_needed_clusters": forth2_needed_clusters,
        "forth2_alloc_clusters": forth2_alloc_clusters,
        "myforth_start": myforth_start,
        "myforth_clusters": myforth_clusters,
        "myforth_start_sector": DATA_START_SECTOR + (myforth_start - 2),
        "first_screen_sector": first_screen_sector,
        "auto_offset": first_screen_sector // 2,
        "last_cluster": last_cluster,
    }


def build_image(
    boot: bytes,
    forth2: bytes,
    myforth: bytes,
    layout: dict[str, int],
    out_img: Path,
    out_forth2: Path | None,
    out_myforth: Path | None,
    fill_byte: int = 0xF6,
) -> None:
    img = bytearray(IMG_SIZE)
    img[0:BPS] = boot

    fat = make_fat12([
        (layout["forth2_start"], layout["forth2_alloc_clusters"]),
        (layout["myforth_start"], layout["myforth_clusters"]),
    ])
    img[BPS:BPS + len(fat)] = fat
    img[BPS + len(fat):BPS + 2 * len(fat)] = fat

    root = bytearray(ROOT_SIZE)
    root[0:32] = make_dir_entry(dos_name_11("FORTH2.SYS"), layout["forth2_start"], len(forth2))
    root[32:64] = make_dir_entry(dos_name_11("MYFORTH.BLK"), layout["myforth_start"], len(myforth))
    img[ROOT_START:ROOT_START + ROOT_SIZE] = root

    tail_start = DATA_START + (layout["last_cluster"] + 1 - 2) * BPS
    img[tail_start:] = bytes([fill_byte]) * (IMG_SIZE - tail_start)

    forth2_off = DATA_START + (layout["forth2_start"] - 2) * BPS
    img[forth2_off:forth2_off + len(forth2)] = forth2

    myforth_off = DATA_START + (layout["myforth_start"] - 2) * BPS
    img[myforth_off:myforth_off + len(myforth)] = myforth

    if out_forth2:
        out_forth2.write_bytes(forth2)
    if out_myforth:
        out_myforth.write_bytes(myforth)
    out_img.write_bytes(img)

    print()
    print(f"Wrote {out_img}  {len(img)} bytes  sha256={sha256(img)}")
    if out_forth2:
        print(f"Wrote {out_forth2}  {len(forth2)} bytes  sha256={sha256(forth2)}")
    if out_myforth:
        print(f"Wrote {out_myforth}  {len(myforth)} bytes  sha256={sha256(myforth)}")
    print()
    print("Disk layout:")
    print(
        f"  FORTH2.SYS   start cluster {layout['forth2_start']}   "
        f"size {len(forth2)}   needed clusters {layout['forth2_needed_clusters']}   "
        f"allocated clusters {layout['forth2_alloc_clusters']}"
    )
    print(
        f"  MYFORTH.BLK  start cluster {layout['myforth_start']}   "
        f"start sector {layout['myforth_start_sector']}   "
        f"size {len(myforth)}   allocated clusters {layout['myforth_clusters']}"
    )
    print(
        f"  First real Forth screen sector {layout['first_screen_sector']}   "
        f"Recommended OFFSET {layout['auto_offset']}"
    )


def main() -> None:
    ap = argparse.ArgumentParser(description="Build a figForth 1.44 MB boot floppy image")
    ap.add_argument("--com", help="input .COM file, e.g. FIGFORTH.COM")
    ap.add_argument("--blk", help="input block file, e.g. MYFORTH.BLK")
    ap.add_argument("--out", default=None, help="output image name, default bootdsk.img")
    ap.add_argument("--boot", default="boot_header.bin", help="512-byte boot sector/header file")
    ap.add_argument("--space", default="SPACE.TXT", help="256-byte prefix placed before FIGFORTH.COM")
    ap.add_argument("--tail", default="forth2_tail.bin", help="tail bytes appended after COM")
    ap.add_argument("--no-tail", action="store_true", help="do not append a tail file")
    ap.add_argument("--legacy-com-patches", action="store_true", help="apply old absolute COM patches; unsafe for modified COM files")
    ap.add_argument("--offset", type=int, default=None, help="force this OFFSET value instead of the computed value")
    ap.add_argument("--no-offset-patch", action="store_true", help="do not patch the OFFSET line in the block file")
    ap.add_argument("--fixed-forth2-clusters", type=int, default=None, help="reserve this many clusters for FORTH2.SYS")
    ap.add_argument("--no-1k-align", action="store_true", help="do not round SYS allocation so screens start on an even sector")
    ap.add_argument("--no-leading-sector", action="store_true", help="do not add the traditional leading zero sector to MYFORTH.BLK")
    ap.add_argument("--write-pieces", action="store_true", help="also write FORTH2.SYS and MYDSKIMG.BLK")
    args = ap.parse_args()

    com_path = Path(args.com) if args.com else prompt_path("COM file", "FIGFORTH.COM")
    blk_path = Path(args.blk) if args.blk else prompt_path("Block file", "MYFORTH.BLK")
    out_img = Path(args.out) if args.out else Path(prompt_text("Output boot image", "bootdsk.img"))

    boot = read_file(Path(args.boot), 512)
    space = read_file(Path(args.space), 256)
    tail = b"" if args.no_tail else read_file(Path(args.tail))
    com = read_file(com_path)
    blk = read_file(blk_path)

    forth2 = build_forth2(space, com, tail, legacy_com_patches=args.legacy_com_patches)

    leading = 0 if args.no_leading_sector else 1
    myforth = bytearray((bytes(BPS) if leading else b"") + blk)

    layout = compute_layout(
        forth2_len=len(forth2),
        myforth_len=len(myforth),
        fixed_forth2_clusters=args.fixed_forth2_clusters,
        align_1k_blocks=not args.no_1k_align,
        leading_sector_count=leading,
    )

    if not args.no_offset_patch:
        patch_offset_line(myforth, args.offset if args.offset is not None else layout["auto_offset"])

    if len(myforth) % BPS:
        print(
            f"Note: MYFORTH.BLK image length {len(myforth)} is not sector-aligned; "
            "FAT will allocate a partial final cluster"
        )

    out_forth2 = Path("FORTH2.SYS") if args.write_pieces else None
    out_myforth = Path("MYDSKIMG.BLK") if args.write_pieces else None

    build_image(
        boot=boot,
        forth2=forth2,
        myforth=bytes(myforth),
        layout=layout,
        out_img=out_img,
        out_forth2=out_forth2,
        out_myforth=out_myforth,
    )


if __name__ == "__main__":
    main()

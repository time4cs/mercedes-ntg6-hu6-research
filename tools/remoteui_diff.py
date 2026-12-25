#!/usr/bin/env python3
"""Offline byte-level diff of two binaries you are authorized to possess.

Intended use: compare an ORIGINAL and a legitimately MODIFIED copy of the same
component (for example a rendering binary before and after an authorized change,
from the *same* firmware build) to see exactly which bytes a patch alters. This
is an analysis aid for work on your own device. It only reads the two files you
pass; it never modifies anything, never touches a device, and uses no network.

Do not distribute third-party binaries, and run this only on files you have the
right to inspect. Keeping the file hashes and sizes private is recommended.

Usage:
    python3 tools/remoteui_diff.py ORIGINAL MODIFIED [--context 16]
                                   [--max-regions N] [--disasm]

The core works with the Python standard library alone. --disasm additionally
tries to use the optional `capstone` package to disassemble AArch64 around each
changed region; if capstone is not installed, it is skipped with a note.
"""

import argparse
import hashlib
import sys


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def find_regions(a: bytes, b: bytes, gap: int):
    """Return contiguous changed regions over the common length.

    Differing offsets closer together than `gap` are merged into one region so
    the output groups a cluster of edits instead of listing every byte.
    """
    n = min(len(a), len(b))
    regions = []
    start = None
    last = None
    for i in range(n):
        if a[i] != b[i]:
            if start is None:
                start = i
            elif i - last > gap:
                regions.append((start, last + 1))
                start = i
            last = i
    if start is not None:
        regions.append((start, last + 1))
    return regions


def hexdump(data: bytes, base: int, width: int = 16) -> str:
    lines = []
    for off in range(0, len(data), width):
        chunk = data[off:off + width]
        hexpart = " ".join(f"{c:02x}" for c in chunk)
        hexpart = f"{hexpart:<{width * 3 - 1}}"
        text = "".join(chr(c) if 32 <= c < 127 else "." for c in chunk)
        lines.append(f"    {base + off:08x}  {hexpart}  |{text}|")
    return "\n".join(lines)


def try_disasm(old: bytes, new: bytes, base: int):
    try:
        import capstone  # type: ignore
    except ImportError:
        print("    [--disasm] capstone not installed; skipping disassembly "
              "(pip install capstone). Core diff is unaffected.")
        return
    md = capstone.Cs(capstone.CS_ARCH_ARM64, capstone.CS_MODE_LITTLE_ENDIAN)
    for label, blob in (("original", old), ("modified", new)):
        print(f"    AArch64 disassembly ({label}):")
        any_ins = False
        for ins in md.disasm(blob, base):
            any_ins = True
            print(f"      {ins.address:08x}:  {ins.mnemonic:<8} {ins.op_str}")
        if not any_ins:
            print("      (no valid AArch64 instructions decoded here)")


def main(argv=None) -> int:
    p = argparse.ArgumentParser(
        description="Offline byte diff of two binaries you are authorized to "
                    "possess. Analysis aid only; it modifies nothing and uses "
                    "no network.")
    p.add_argument("original", help="path to the original file")
    p.add_argument("modified", help="path to the modified file")
    p.add_argument("--context", type=int, default=16,
                   help="bytes of context around each region, and the gap used "
                        "to merge nearby changes (default 16)")
    p.add_argument("--max-regions", type=int, default=50,
                   help="stop after this many regions (default 50)")
    p.add_argument("--disasm", action="store_true",
                   help="also disassemble AArch64 around each region if the "
                        "optional capstone package is available")
    args = p.parse_args(argv)

    try:
        a = open(args.original, "rb").read()
        b = open(args.modified, "rb").read()
    except OSError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2

    print(f"original : {args.original}")
    print(f"           {len(a)} bytes, sha256 {sha256(a)}")
    print(f"modified : {args.modified}")
    print(f"           {len(b)} bytes, sha256 {sha256(b)}")

    if sha256(a) == sha256(b):
        print("\nFiles are identical. No differences.")
        return 0

    if len(a) != len(b):
        print(f"\nnote: sizes differ by {abs(len(a) - len(b))} bytes. Alignment "
              f"is not guaranteed; comparing the common {min(len(a), len(b))} "
              f"bytes only. A size change may shift everything after an "
              f"insertion, so treat offsets with care.")

    ctx = max(0, args.context)
    regions = find_regions(a, b, ctx)
    total_changed = sum(end - start for start, end in regions)
    print(f"\n{len(regions)} changed region(s), {total_changed} differing byte(s)"
          f" over the common length.\n")

    shown = regions[:args.max_regions]
    for idx, (start, end) in enumerate(shown, 1):
        lo = max(0, start - ctx)
        hi = min(min(len(a), len(b)), end + ctx)
        print(f"region {idx}: offset 0x{start:08x}, length {end - start} byte(s)")
        print("  original:")
        print(hexdump(a[lo:hi], lo))
        print("  modified:")
        print(hexdump(b[lo:hi], lo))
        if args.disasm:
            try_disasm(a[lo:hi], b[lo:hi], lo)
        print()

    if len(regions) > len(shown):
        print(f"... {len(regions) - len(shown)} more region(s) not shown "
              f"(raise --max-regions).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

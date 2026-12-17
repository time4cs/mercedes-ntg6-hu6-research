# SPDX-License-Identifier: MIT
"""Summarize UF2 headers without extracting or running payloads."""
import argparse
import collections
import json
import struct


def inspect(stream):
    groups = collections.Counter()
    index = 0
    while True:
        block = stream.read(512)
        if not block:
            break
        if len(block) != 512:
            raise ValueError(f"Truncated block {index}")
        m1, m2, flags, _, size, number, total, family = struct.unpack_from("<8I", block)
        if (m1, m2, block[508:]) != (0x0A324655, 0x9E5D5157, b"0o\xb1\x0a"):
            raise ValueError(f"Invalid magic in block {index}")
        if size > 476 or (total and number >= total):
            raise ValueError(f"Invalid header in block {index}")
        key = hex(family) if flags & 0x2000 else "unspecified"
        groups[key, hex(flags), size, total] += 1
        index += 1
    if not index:
        raise ValueError("Empty file")
    return [dict(family=f, flags=g, payload_bytes=s, declared_blocks=t,
                 observed_blocks=count) for (f, g, s, t), count in groups.items()]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=argparse.FileType("rb"))
    try:
        print(json.dumps(inspect(parser.parse_args().file), indent=2))
    except (ValueError, OSError) as exc:
        parser.error(str(exc))

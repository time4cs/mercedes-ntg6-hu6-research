# SPDX-License-Identifier: MIT
"""Compute a file fingerprint locally."""
import argparse
import hashlib
import json


def fingerprint(stream):
    digest = hashlib.sha256()
    size = 0
    for chunk in iter(lambda: stream.read(65536), b""):
        digest.update(chunk)
        size += len(chunk)
    return {"bytes": size, "sha256": digest.hexdigest()}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=argparse.FileType("rb"))
    print(json.dumps(fingerprint(parser.parse_args().file)))

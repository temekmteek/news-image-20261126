#!/usr/bin/env python3
"""Publish the day's news image as the competition entry.

Reads the finished picture (news.png, next to this file), checks that it is
really a PNG of the required shape and size, and writes it out as entry.png
in the output directory.  Nothing here needs anything beyond the standard
library, and the script never touches the network.
"""

import os
import sys

# The eight bytes every PNG file starts with.
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"

# The competition caps the picture at one mebibyte.
SIZE_LIMIT = 1024 * 1024

# The picture must be exactly this large.
REQUIRED_WIDTH = 1024
REQUIRED_HEIGHT = 1024

SOURCE_NAME = "news.png"
TARGET_NAME = "entry.png"


def fail(message):
    """Report a problem and stop with a failing exit code."""
    print("error: " + message, file=sys.stderr)
    raise SystemExit(1)


def read_picture_dimensions(blob):
    """Check the PNG framing and return (width, height) from its IHDR chunk.

    The layout right after the magic is: a four-byte big-endian length, the
    four-byte chunk name, then the chunk data.  The first chunk of a PNG is
    always IHDR, and its first eight data bytes are the width and height.
    The file must also end with a proper IEND chunk, so a picture cut off
    halfway through does not slip past these checks.
    """
    header_size = 8
    length_field = 4
    name_field = 4
    ihdr_data = 13
    if len(blob) < header_size + length_field + name_field + ihdr_data:
        fail("picture is too short to hold a PNG header")
    chunk_name = blob[header_size + length_field:header_size + length_field + name_field]
    if chunk_name != b"IHDR":
        fail("first PNG chunk is not IHDR, found %r" % chunk_name)
    declared = int.from_bytes(blob[header_size:header_size + length_field], "big")
    if declared != ihdr_data:
        fail(
            "IHDR chunk declares %d data bytes, expected %d"
            % (declared, ihdr_data)
        )
    if len(blob) < header_size + length_field + name_field + ihdr_data + 4:
        fail("picture ends before the IHDR chunk is complete")
    data_start = header_size + length_field + name_field
    width = int.from_bytes(blob[data_start:data_start + 4], "big")
    height = int.from_bytes(blob[data_start + 4:data_start + 8], "big")
    tail = blob[-12:]
    if len(tail) < 12 or tail[:4] != b"\x00\x00\x00\x00" or tail[4:8] != b"IEND":
        fail("picture has no IEND chunk at the end, it may be truncated")
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source_path = os.path.join(here, SOURCE_NAME)

    try:
        with open(source_path, "rb") as handle:
            blob = handle.read()
    except OSError as exc:
        fail("cannot read %s: %s" % (SOURCE_NAME, exc))

    if len(blob) > SIZE_LIMIT:
        fail(
            "%s is %d bytes, over the %d byte limit"
            % (SOURCE_NAME, len(blob), SIZE_LIMIT)
        )
    if blob[: len(PNG_MAGIC)] != PNG_MAGIC:
        fail("%s does not start with the PNG magic bytes" % SOURCE_NAME)

    width, height = read_picture_dimensions(blob)
    if (width, height) != (REQUIRED_WIDTH, REQUIRED_HEIGHT):
        fail(
            "%s is %dx%d, but the entry must be %dx%d"
            % (SOURCE_NAME, width, height, REQUIRED_WIDTH, REQUIRED_HEIGHT)
        )

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        fail("cannot create output directory %s: %s" % (out_dir, exc))
    target_path = os.path.join(out_dir, TARGET_NAME)
    try:
        with open(target_path, "wb") as handle:
            handle.write(blob)
        os.chmod(target_path, 0o644)
    except OSError as exc:
        fail("cannot write %s: %s" % (target_path, exc))

    print("wrote %s (%d bytes, %dx%d)" % (target_path, len(blob), width, height))


if __name__ == "__main__":
    main()

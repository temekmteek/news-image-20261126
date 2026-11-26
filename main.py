"""Make.fun entry: sum up 26 November 2026 world news in one image.

Reads the pre-built image news.png next to this file and copies it,
byte for byte, to the output directory as entry.png.

Standard library only. No network. Deterministic.
"""

import os
import struct
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
SOURCE_NAME = "news.png"
OUTPUT_NAME = "entry.png"
OUTPUT_MODE = 0o644


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source_path = os.path.join(here, SOURCE_NAME)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_path = os.path.join(output_dir, OUTPUT_NAME)

    with open(source_path, "rb") as source_file:
        data = source_file.read()

    if not data.startswith(PNG_MAGIC):
        print("error: news.png is not a valid PNG file", file=sys.stderr)
        return 1
    if len(data) > MAX_BYTES:
        print("error: news.png is larger than 1 MiB", file=sys.stderr)
        return 1
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        print(
            "error: news.png is %dx%d, expected %dx%d"
            % (width, height, EXPECTED_WIDTH, EXPECTED_HEIGHT),
            file=sys.stderr,
        )
        return 1

    os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "wb") as output_file:
        output_file.write(data)
    os.chmod(output_path, OUTPUT_MODE)

    print(
        "wrote %s (%d bytes, %dx%d PNG)"
        % (OUTPUT_NAME, len(data), width, height)
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())

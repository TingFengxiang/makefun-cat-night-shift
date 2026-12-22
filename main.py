"""Validate the 1024×1024 night shift PNG and copy it unchanged to /output."""

import struct
import zlib
from pathlib import Path

ARTWORK = Path(__file__).resolve().with_name("entry.png")
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def validate_header(header: bytes) -> None:
    if len(header) < 33 or not header.startswith(PNG_SIGNATURE):
        raise ValueError("Missing PNG signature or incomplete header")
    length, kind, width, height = struct.unpack_from(">I4sII", header, 8)
    if length != 13 or kind != b"IHDR":
        raise ValueError("Expected a 13-byte IHDR chunk first")
    # PNG checksums cover the chunk type and data, excluding the length.
    checksum = int.from_bytes(header[29:33], "big")
    if zlib.crc32(header[12:29]) != checksum:
        raise ValueError("Invalid IHDR checksum")
    if (width, height) != (1024, 1024):
        raise ValueError(f"Expected 1024×1024 pixels, got {width}×{height}")


def copy_artwork(folder: Path) -> None:
    payload = ARTWORK.read_bytes()
    validate_header(payload[:33])
    folder.mkdir(parents=True, exist_ok=True)
    (folder / ARTWORK.name).write_bytes(payload)


def main() -> None:
    copy_artwork(Path("/output"))
    print("entry.png written")


if __name__ == "__main__":
    main()
